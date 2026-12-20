#!/usr/bin/env python3
"""Write a short report of one workflow run to the `ci-reports` branch, so the run can be read without opening Actions.

    GH_TOKEN=... python3 -I tools/deepcore/ci_report.py --repo owner/name --run-id 123 --out report.md

It asks the GitHub API for the run's jobs (with `gh api`, which the hosted runners have) and, for every job that did not
succeed, keeps the last lines of its log and the lines that look like errors. Logs are GitHub's own, with secrets
already masked; nothing else is read. The workflow step after this one commits report.md to the ci-reports branch.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys

TAIL = 120
ERROR_RE = re.compile(r"(error|fatal|failed|exception|traceback|not found|no such file|exit code [1-9])", re.I)
ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")
STAMP_RE = re.compile(r"^\d{4}-\d\d-\d\dT[\d:.]+Z ")


def gh(*args: str) -> str:
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    run = json.loads(gh("api", f"repos/{a.repo}/actions/runs/{a.run_id}"))
    jobs = json.loads(gh("api", "--paginate", f"repos/{a.repo}/actions/runs/{a.run_id}/jobs?per_page=100", "--jq", ".jobs"))
    lines = [f"# Run {run['run_number']}: {run['name']} on {run['head_branch']} ({run['head_sha'][:12]})", "",
             f"Started {run['run_started_at']}, event {run['event']}.", "", "| Job | Result | Started | Finished |", "|---|---|---|---|"]
    for j in jobs:
        lines.append(f"| {j['name']} | {j.get('conclusion') or j['status']} | {j.get('started_at') or ''} | {j.get('completed_at') or ''} |")
    for j in jobs:
        if j.get("conclusion") in ("success", "skipped") or j["name"].startswith("report"):
            continue
        failed_steps = [s["name"] for s in j.get("steps") or [] if s.get("conclusion") == "failure"]
        lines += ["", f"## {j['name']}: {j.get('conclusion') or j['status']}", "", f"Failed step: {', '.join(failed_steps) or 'none recorded'}", ""]
        try:
            log = gh("api", "--allow-escape-sequences", f"repos/{a.repo}/actions/jobs/{j['id']}/logs").splitlines()
        except subprocess.CalledProcessError as e:
            lines.append(f"(no log: {e.stderr.strip()[:200]})")
            continue
        log = [ANSI_RE.sub("", STAMP_RE.sub("", l)) for l in log]
        errors = [l for l in log if ERROR_RE.search(l)][-40:]
        if errors:
            lines += ["Lines that look like errors:", "", "```", *errors, "```", ""]
        lines += [f"Last {TAIL} lines:", "", "```", *log[-TAIL:], "```"]
    with open(a.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
