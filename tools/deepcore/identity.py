#!/usr/bin/env python3
"""Give a build tree Deepcore's release identity: our repository and our update keys.

    python -I tools/deepcore/identity.py --repo kozimateo/deepcore --keys tools/deepcore/keys.json
    python -I tools/deepcore/identity.py --repo kozimateo/deepcore --keys tools/deepcore/keys.json --check

Until Deepcore publishes its own first release, the committed tree keeps Strata's links and keys, so the app that people
build from main keeps working against Strata's live feed. The release workflow runs this script on its own checkout
before it builds anything; it writes nothing that is committed.

What it changes, and only in the code that ships (tests, docs and history keep naming upstream):
  * every link to the upstream repository's releases and issues (the update feed, engine downloads, "please report it")
  * the feed public key Control trusts (terminal/strata_control/update_keys.json)
  * the app updater's minisign public key and endpoint (update_keys.json and app/desktop/src-tauri/tauri.conf.json)

The drafter files (terminal/strata_control/drafting.py) stay at their upstream address: they are third-party
files that upstream hosts, and the signed feed names each one with its hash, so where they come from does not
change what is trusted.

--check exits 1 if any shipped file still names the upstream repository or still trusts an upstream key.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UPSTREAM = "Niko1221/Strata"
# The shipped code: Control, the CLI, the server Control runs, the setup script, the App Host and the desktop shell's config.
SHIPPED = [
    "terminal/strata_control", "terminal/strata_cli", "terminal/serve/server.py", "terminal/serve/server_parts",
    "terminal/setup.py", "app/host/server", "app/desktop/src-tauri/tauri.conf.json",
]
KEEP = {"terminal/strata_control/drafting.py"}
UPDATE_KEYS = ROOT / "terminal/strata_control/update_keys.json"
TAURI_CONF = ROOT / "app/desktop/src-tauri/tauri.conf.json"
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def shipped_files() -> list[Path]:
    files: list[Path] = []
    for entry in SHIPPED:
        path = ROOT / entry
        if path.is_file():
            files.append(path)
            continue
        for f in sorted(path.rglob("*")):
            if f.suffix not in {".py", ".mjs", ".js", ".json"} or not f.is_file():
                continue
            rel = f.relative_to(ROOT).as_posix()
            if rel in KEEP or "/test" in rel or rel.split("/")[-1].startswith("test_") or "node_modules" in rel:
                continue
            files.append(f)
    return files


def load_keys(path: Path) -> dict:
    keys = json.loads(path.read_text(encoding="utf-8"))
    feed = keys.get("feed") or {}
    if feed.get("alg") != "ed25519" or not re.fullmatch(r"[0-9a-f]{16}", feed.get("key_id", "")) or not feed.get("public"):
        raise SystemExit(f"{path}: 'feed' must be the public part feed_tool.py keygen wrote (alg ed25519, a 16-hex key_id, public)")
    if not keys.get("app_minisign_public"):
        raise SystemExit(f"{path}: 'app_minisign_public' (the base64 .pub file `tauri signer generate` wrote) is missing")
    return keys


def apply(repo: str, keys: dict) -> list[str]:
    changed = []
    for f in shipped_files():
        text = f.read_text(encoding="utf-8")
        new = text.replace(UPSTREAM, repo)
        if new != text:
            f.write_text(new, encoding="utf-8")
            changed.append(f.relative_to(ROOT).as_posix())
    trusted = json.loads(UPDATE_KEYS.read_text(encoding="utf-8"))
    trusted["keys"] = [keys["feed"]]                       # ours only: an upstream-signed feed must not update a Deepcore install
    trusted["app_minisign_public"] = keys["app_minisign_public"]
    UPDATE_KEYS.write_text(json.dumps(trusted, indent=2) + "\n", encoding="utf-8")
    conf = json.loads(TAURI_CONF.read_text(encoding="utf-8"))
    updater = conf["plugins"]["updater"]
    updater["pubkey"] = keys["app_minisign_public"]
    updater["endpoints"] = [f"https://github.com/{repo}/releases/latest/download/latest.json"]
    TAURI_CONF.write_text(json.dumps(conf, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return changed + [UPDATE_KEYS.relative_to(ROOT).as_posix()]


def check(keys: dict) -> list[str]:
    problems = [f"{f.relative_to(ROOT).as_posix()} still names {UPSTREAM}" for f in shipped_files()
                if UPSTREAM in f.read_text(encoding="utf-8")]
    trusted = json.loads(UPDATE_KEYS.read_text(encoding="utf-8"))
    if trusted.get("keys") != [keys["feed"]]:
        problems.append("update_keys.json does not trust exactly our feed key")
    if trusted.get("app_minisign_public") != keys["app_minisign_public"]:
        problems.append("update_keys.json has another app key")
    conf = json.loads(TAURI_CONF.read_text(encoding="utf-8"))
    if conf["plugins"]["updater"].get("pubkey") != keys["app_minisign_public"]:
        problems.append("tauri.conf.json has another updater key")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True, help="owner/name of the repository that publishes Deepcore's releases")
    ap.add_argument("--keys", type=Path, required=True, help="tools/deepcore/keys.json (public keys only)")
    ap.add_argument("--check", action="store_true", help="verify a tree this script already changed; change nothing")
    a = ap.parse_args()
    if not REPO_RE.match(a.repo) or a.repo == UPSTREAM:
        raise SystemExit(f"--repo must be owner/name and not {UPSTREAM}")
    keys = load_keys(a.keys)
    if a.check:
        problems = check(keys)
        for p in problems:
            print(f"identity: {p}", file=sys.stderr)
        return 1 if problems else 0
    for rel in apply(a.repo, keys):
        print(f"identity: {rel}")
    problems = check(keys)
    for p in problems:
        print(f"identity: {p}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
