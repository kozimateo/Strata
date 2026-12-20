# Deepcore releases

How Deepcore builds and publishes its own releases, signed with its own keys, from this repository.

## The parts

| File | What it does |
| --- | --- |
| `.github/workflows/deepcore-release.yml` | Builds the engine (NVIDIA, cuda13), Control, the Harness and the desktop app for Windows x64 and Linux x86_64. A push to `deepcore-release` is a test build. "Run workflow" with **publish** signs everything and makes a GitHub release. |
| `setup-keys.sh` | Makes Deepcore's two update keys, run once in a Codespace. The private halves become repository secrets; the public halves go to `keys.json`. |
| `identity.py` | Points a build at this repository and these keys. The workflow runs it on its own checkout; the committed tree keeps upstream's links until Deepcore's first release exists. |
| `ci_report.py` | Writes each run's result (and the end of every failed job's log) to the `ci-reports` branch. |

## Making the first release

1. Turn on Actions for this repository (Actions tab).
2. Rename the repository to `deepcore` (Settings > General), so the links built into the app are final.
3. Open a Codespace on `deepcore-release` and run `bash tools/deepcore/setup-keys.sh`. Run it once only: every install
   trusts these exact keys.
4. Push to `deepcore-release` (or wait for the test build that the push of this file started) and read `latest.md` on the
   `ci-reports` branch until every job passes.
5. Actions > Deepcore release > Run workflow, branch `deepcore-release`, publish on.

## What it does not do yet

- **Mac.** A Mac build people can open needs an Apple Developer ID (paid) to sign and notarise it.
- **Older and other GPUs.** Only the cuda13 engine (RTX 20 series and newer) is built. cuda12 (GTX 10, P100, V100), AMD
  (HIP) and Intel (SYCL) engines are not.
- **Windows code signing.** The installer is unsigned, so Windows SmartScreen warns before it runs.
- **Internal names.** The install folder, the data folders and the `strata` command keep their upstream names, so the
  engine, Control and the app keep finding each other. Renaming them is a later, separate change.
- **Drafter files.** `terminal/strata_control/drafting.py` still fetches the third-party drafter files from upstream's
  release, where they are hosted.
