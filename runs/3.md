# Run 3: Deepcore release on deepcore-release (614a72f69a92)

Started 2026-12-20T22:23:22Z, event push.

| Job | Result | Started | Finished |
|---|---|---|---|
| prepare | success | 2026-12-20T22:23:24Z | 2026-12-20T22:23:32Z |
| engine linux-x86_64 cuda13 | success | 2026-12-20T22:23:38Z | 2026-12-20T23:00:07Z |
| app windows-x86_64 | success | 2026-12-20T22:23:34Z | 2026-12-20T22:38:24Z |
| engine windows-x86_64 cuda13 | failure | 2026-12-20T22:23:34Z | 2026-12-20T22:23:55Z |
| app linux-x86_64 | success | 2026-12-20T22:23:38Z | 2026-12-20T22:33:53Z |
| report | in_progress | 2026-12-20T23:00:09Z |  |
| publish | skipped | 2026-12-20T23:00:08Z | 2026-12-20T23:00:07Z |

## engine windows-x86_64 cuda13: failure

Failed step: CUDA toolkit

Lines that look like errors:

```
Exception: D:\a\_temp\e2d688b2-2c90-4b6d-9bc4-b59ebdf4611a.ps1:7
##[error]Process completed with exit code 1.
```

Last 120 lines:

```
 * [new ref]         614a72f69a92596d7895ef3dbac54b80d9738cff -> origin/deepcore-release
##[endgroup]
##[group]Determining the checkout info
##[endgroup]
[command]"C:\Program Files\Git\bin\git.exe" sparse-checkout disable
[command]"C:\Program Files\Git\bin\git.exe" config --local --unset-all extensions.worktreeConfig
##[group]Checking out the ref
[command]"C:\Program Files\Git\bin\git.exe" checkout --progress --force -B deepcore-release refs/remotes/origin/deepcore-release
Updating files:  44% (4352/9870)
Updating files:  45% (4442/9870)
Updating files:  46% (4541/9870)
Updating files:  47% (4639/9870)
Updating files:  48% (4738/9870)
Updating files:  49% (4837/9870)
Updating files:  50% (4935/9870)
Updating files:  51% (5034/9870)
Updating files:  52% (5133/9870)
Updating files:  53% (5232/9870)
Updating files:  54% (5330/9870)
Updating files:  55% (5429/9870)
Updating files:  56% (5528/9870)
Updating files:  57% (5626/9870)
Updating files:  58% (5725/9870)
Updating files:  59% (5824/9870)
Updating files:  60% (5922/9870)
Updating files:  61% (6021/9870)
Updating files:  62% (6120/9870)
Updating files:  63% (6219/9870)
Updating files:  64% (6317/9870)
Updating files:  65% (6416/9870)
Updating files:  66% (6515/9870)
Updating files:  67% (6613/9870)
Updating files:  68% (6712/9870)
Updating files:  69% (6811/9870)
Updating files:  70% (6909/9870)
Updating files:  71% (7008/9870)
Updating files:  72% (7107/9870)
Updating files:  73% (7206/9870)
Updating files:  74% (7304/9870)
Updating files:  75% (7403/9870)
Updating files:  75% (7437/9870)
Updating files:  76% (7502/9870)
Updating files:  77% (7600/9870)
Updating files:  78% (7699/9870)
Updating files:  79% (7798/9870)
Updating files:  80% (7896/9870)
Updating files:  81% (7995/9870)
Updating files:  82% (8094/9870)
Updating files:  83% (8193/9870)
Updating files:  84% (8291/9870)
Updating files:  85% (8390/9870)
Updating files:  86% (8489/9870)
Updating files:  87% (8587/9870)
Updating files:  88% (8686/9870)
Updating files:  89% (8785/9870)
Updating files:  90% (8883/9870)
Updating files:  91% (8982/9870)
Updating files:  92% (9081/9870)
Updating files:  93% (9180/9870)
Updating files:  94% (9278/9870)
Updating files:  95% (9377/9870)
Updating files:  96% (9476/9870)
Updating files:  97% (9574/9870)
Updating files:  98% (9673/9870)
Updating files:  99% (9772/9870)
Updating files: 100% (9870/9870)
Updating files: 100% (9870/9870), done.
Switched to a new branch 'deepcore-release'
branch 'deepcore-release' set up to track 'origin/deepcore-release'.
##[endgroup]
[command]"C:\Program Files\Git\bin\git.exe" log -1 --format=%H
614a72f69a92596d7895ef3dbac54b80d9738cff
##[group]Removing auth
[command]"C:\Program Files\Git\bin\git.exe" config --local --name-only --get-regexp core\.sshCommand
[command]"C:\Program Files\Git\bin\git.exe" submodule foreach --recursive "sh -c \"git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :\""
[command]"C:\Program Files\Git\bin\git.exe" config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
http.https://github.com/.extraheader
[command]"C:\Program Files\Git\bin\git.exe" config --local --unset-all http.https://github.com/.extraheader
[command]"C:\Program Files\Git\bin\git.exe" submodule foreach --recursive "sh -c \"git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :\""
[command]"C:\Program Files\Git\bin\git.exe" config --local --name-only --get-regexp ^includeIf\.gitdir:
[command]"C:\Program Files\Git\bin\git.exe" submodule foreach --recursive "git config --local --show-origin --name-only --get-regexp remote.origin.url"
##[endgroup]
##[group]Run $v = $env:CUDA_WINDOWS; $mm = ($v -split '\.')[0..1] -join '.'
$v = $env:CUDA_WINDOWS; $mm = ($v -split '\.')[0..1] -join '.'
$url = "https://developer.download.nvidia.com/compute/cuda/$v/network_installers/cuda_${v}_windows_network.exe"
Invoke-WebRequest $url -OutFile cuda.exe
$parts = 'nvcc','nvvm','crt','cccl','cudart','cublas','cublas_dev','nvrtc','nvrtc_dev','nvml_dev','nvptxcompiler','nvjitlink','nvfatbin','cuda_profiler_api' | ForEach-Object { "${_}_$mm" }
$p = Start-Process .\cuda.exe -ArgumentList (@('-s') + $parts) -Wait -PassThru
if ($p.ExitCode -ne 0) { throw "CUDA installer exit $($p.ExitCode)" }
$root = "C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v$mm"
if (-not (Test-Path "$root\bin\nvcc.exe")) { throw "nvcc.exe is not in $root" }
"CUDA_PATH=$root" >> $env:GITHUB_ENV
"CUDA_PATH_V$($mm -replace '\.','_')=$root" >> $env:GITHUB_ENV
"$root\bin" >> $env:GITHUB_PATH
shell: C:\Program Files\PowerShell\7\pwsh.EXE -command ". '{0}'"
env:
  CUDA_SERIES: 13-0
  CUDA_WINDOWS: 13.0.2
  NODE_VERSION: 24.12.0
##[endgroup]
Exception: D:\a\_temp\e2d688b2-2c90-4b6d-9bc4-b59ebdf4611a.ps1:7
Line |
   7 |  if ($p.ExitCode -ne 0) { throw "CUDA installer exit $($p.ExitCode)" }
     |                           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
     | CUDA installer exit -522190823
##[error]Process completed with exit code 1.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
git version 2.56.1.windows.2
Temporarily overriding HOME='D:\a\_temp\5493f8da-2d5f-438f-998a-19da11175ccb' before making global git config changes
Adding repository directory to the temporary git global config as a safe directory
[command]"C:\Program Files\Git\bin\git.exe" config --global --add safe.directory D:\a\Strata\Strata
[command]"C:\Program Files\Git\bin\git.exe" config --local --name-only --get-regexp core\.sshCommand
[command]"C:\Program Files\Git\bin\git.exe" submodule foreach --recursive "sh -c \"git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :\""
[command]"C:\Program Files\Git\bin\git.exe" config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
[command]"C:\Program Files\Git\bin\git.exe" submodule foreach --recursive "sh -c \"git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :\""
[command]"C:\Program Files\Git\bin\git.exe" config --local --name-only --get-regexp ^includeIf\.gitdir:
[command]"C:\Program Files\Git\bin\git.exe" submodule foreach --recursive "git config --local --show-origin --name-only --get-regexp remote.origin.url"
Cleaning up orphan processes
##[warning]Node.js 20 is deprecated. The following actions target Node.js 20 but are being forced to run on Node.js 24: actions/checkout@v4. For more information see: https://github.blog/changelog/2025-09-19-deprecation-of-node-20-on-github-actions-runners/
```
