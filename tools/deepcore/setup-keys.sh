#!/usr/bin/env bash
# Make Deepcore's two update keys and store them where only the release workflow can use them.
#
# Run it ONCE, in a GitHub Codespace of this repository (Code > Codespaces > Create codespace on deepcore-release),
# so no key ever touches your own computer or a chat:
#
#     bash tools/deepcore/setup-keys.sh
#
# What it does:
#   1. makes the feed key (Ed25519, signs the update feed and every engine package) with tools/packaging/feed_tool.py
#   2. makes the app updater key (minisign, signs the installers) with the Tauri CLI, protected by a random password
#   3. stores the three private values as repository secrets with `gh secret set`:
#        DEEPCORE_FEED_KEY, TAURI_SIGNING_PRIVATE_KEY, TAURI_SIGNING_PRIVATE_KEY_PASSWORD
#   4. writes the PUBLIC halves to tools/deepcore/keys.json, commits and pushes it
#   5. deletes the private files from the Codespace
#
# The private keys then exist only as GitHub secrets, which nobody can read back, not even you. Every Deepcore install
# trusts these exact keys, so do not run this a second time: new keys would mean that installed copies refuse every
# later update. The script refuses when tools/deepcore/keys.json already exists.
set -euo pipefail

repo_root=$(git rev-parse --show-toplevel)
cd "$repo_root"
public_out=tools/deepcore/keys.json
tauri_cli_version=2.12.3     # the version app/desktop/package.json pins

if [ -e "$public_out" ]; then
  echo "setup-keys: $public_out already exists, so Deepcore already has its keys. Refusing to make new ones." >&2
  exit 1
fi
for tool in gh python3 npx openssl; do
  command -v "$tool" >/dev/null || { echo "setup-keys: $tool is missing (a GitHub Codespace has all of them)" >&2; exit 2; }
done

repo=$(gh repo view --json nameWithOwner -q .nameWithOwner)
# A Codespace's built-in token cannot write secrets. Log in as yourself once (a browser code), then go on.
if ! gh secret list --repo "$repo" >/dev/null 2>&1; then
  echo "setup-keys: GitHub needs you to log in once so this script may store secrets in $repo."
  unset GITHUB_TOKEN GH_TOKEN
  gh auth login --hostname github.com --git-protocol https --web --scopes repo
  gh secret list --repo "$repo" >/dev/null
fi

work=$(mktemp -d "$HOME/.deepcore-keys.XXXXXX")     # outside the checkout: feed_tool refuses a key folder git could commit
chmod 700 "$work"
trap 'rm -rf "$work"' EXIT

echo "setup-keys: making the feed key"
PYTHONPATH=terminal python3 -I tools/packaging/feed_tool.py keygen --out "$work/feed" >/dev/null

echo "setup-keys: making the app updater key"
openssl rand -base64 33 | tr -d '\n' > "$work/app.password"
npx --yes "@tauri-apps/cli@$tauri_cli_version" signer generate --ci --write-keys "$work/app.key" \
    --password "$(cat "$work/app.password")" >/dev/null

echo "setup-keys: storing the private keys as secrets of $repo"
gh secret set DEEPCORE_FEED_KEY --repo "$repo" < "$work/feed/feed-key.json"
gh secret set TAURI_SIGNING_PRIVATE_KEY --repo "$repo" < "$work/app.key"
gh secret set TAURI_SIGNING_PRIVATE_KEY_PASSWORD --repo "$repo" < "$work/app.password"

python3 -I - "$work/feed/feed-key.pub.json" "$work/app.key.pub" "$public_out" <<'PY'
import json, sys
feed_pub, app_pub, out = sys.argv[1:]
feed = json.load(open(feed_pub, encoding="utf-8"))["keys"][0]
app = open(app_pub, encoding="utf-8").read().strip()
json.dump({"feed": feed, "app_minisign_public": app}, open(out, "w", encoding="utf-8"), indent=2)
open(out, "a", encoding="utf-8").write("\n")
print(f"setup-keys: feed key id {feed['key_id']}")
PY

git add "$public_out"
git -c commit.gpgsign=false commit -q -m "chore: Deepcore's public update keys" -- "$public_out"
git push -q
echo "setup-keys: done. The private keys are GitHub secrets now and were deleted here; $public_out is pushed."
