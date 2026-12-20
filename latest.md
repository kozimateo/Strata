# Run 2: Deepcore release on deepcore-release (a3eadd07b100)

Started 2026-12-20T20:40:40Z, event push.

| Job | Result | Started | Finished |
|---|---|---|---|
| prepare | success | 2026-12-20T20:40:42Z | 2026-12-20T20:40:53Z |
| app linux-x86_64 | success | 2026-12-20T20:41:00Z | 2026-12-20T20:54:36Z |
| engine linux-x86_64 cuda13 | failure | 2026-12-20T20:41:00Z | 2026-12-20T21:24:01Z |
| engine windows-x86_64 cuda13 | failure | 2026-12-20T20:40:55Z | 2026-12-20T20:43:13Z |
| app windows-x86_64 | success | 2026-12-20T20:40:55Z | 2026-12-20T21:00:34Z |
| report | in_progress | 2026-12-20T21:24:04Z |  |
| publish | skipped | 2026-12-20T21:24:02Z | 2026-12-20T21:24:01Z |

## engine linux-x86_64 cuda13: failure

Failed step: Build the engine package

Lines that look like errors:

```
head: cannot open '/etc/ssl/certs/java/cacerts' for reading: No such file or directory
Cache not found for input keys: ccache-deepcore-linux-cuda13-001a5814dad753512a464bec143d8a82824c6b482d1c6b394b567ab99865548b, ccache-deepcore-linux-cuda13-
##[error]Process completed with exit code 1.
```

Last 120 lines:

```
/home/runner/work/Strata/Strata/engine/src/kernels/cuda/iq_kernels.cu(4820): warning #128-D: loop is not reachable
          for (int q = 0; q < RPW; ++q)
          ^
          detected during:
            instantiation of "void strata::kernels::<unnamed>::s27_down_kernel<TD,LX,RPW,TS>(const unsigned long long *, const int32_t *, const int32_t *, const int32_t *, const block_q8_1 *, strata::kernels::NativeExpertLayout, float *) [with TD=8, LX=true, RPW=4, TS=true]" at line 4840
            instantiation of "void strata::kernels::<unnamed>::s27_launch<TG,TD,LX,RG,RD,TS>(const strata::kernels::NativeExpertLayout &, int64_t, cudaStream_t, const unsigned long long *, const int32_t *, const int32_t *, const int32_t *, const int32_t *, const block_q8_1 *, float *, float *, float *, block_q8_1 *, float *, long long) [with TG=12, TD=8, LX=true, RG=4, RD=4, TS=true]" at line 4847
            instantiation of "void strata::kernels::<unnamed>::s27_launch_ts<TG,TD>(__nv_bool, const strata::kernels::NativeExpertLayout &, int64_t, cudaStream_t, const unsigned long long *, const int32_t *, const int32_t *, const int32_t *, const int32_t *, const block_q8_1 *, float *, float *, float *, block_q8_1 *, float *, long long) [with TG=12, TD=8]" at line 9213

/home/runner/work/Strata/Strata/engine/src/kernels/cuda/iq_kernels.cu(4739): warning #128-D: loop is not reachable
          for (int q = 0; q < RPW; ++q)
          ^
          detected during:
            instantiation of "void strata::kernels::<unnamed>::s27_gu_kernel<TG,LX,RPW,TS>(const unsigned long long *, const int32_t *, const int32_t *, const int32_t *, const block_q8_1 *, strata::kernels::NativeExpertLayout, float *, float *) [with TG=13, LX=true, RPW=4, TS=true]" at line 4837
            instantiation of "void strata::kernels::<unnamed>::s27_launch<TG,TD,LX,RG,RD,TS>(const strata::kernels::NativeExpertLayout &, int64_t, cudaStream_t, const unsigned long long *, const int32_t *, const int32_t *, const int32_t *, const int32_t *, const block_q8_1 *, float *, float *, float *, block_q8_1 *, float *, long long) [with TG=13, TD=7, LX=true, RG=4, RD=4, TS=true]" at line 4847
            instantiation of "void strata::kernels::<unnamed>::s27_launch_ts<TG,TD>(__nv_bool, const strata::kernels::NativeExpertLayout &, int64_t, cudaStream_t, const unsigned long long *, const int32_t *, const int32_t *, const int32_t *, const int32_t *, const block_q8_1 *, float *, float *, float *, block_q8_1 *, float *, long long) [with TG=13, TD=7]" at line 9214

/home/runner/work/Strata/Strata/engine/src/kernels/cuda/iq_kernels.cu(6955): warning #128-D: loop is not reachable
              for (int j = 0; j < cn; ++j) {
              ^
          detected during instantiation of "void strata::kernels::native_gu_lds_kernel<TG,SG,TI>(const unsigned long long *, const int32_t *, const int32_t *, const int32_t *, const block_q8_1 *, strata::kernels::NativeExpertLayout, float *, float *) [with TG=16, SG=1, TI=true]" at line 9543

/home/runner/work/Strata/Strata/engine/src/kernels/cuda/iq_kernels.cu(6955): warning #128-D: loop is not reachable
              for (int j = 0; j < cn; ++j) {
              ^
          detected during instantiation of "void strata::kernels::native_gu_lds_kernel<TG,SG,TI>(const unsigned long long *, const int32_t *, const int32_t *, const int32_t *, const block_q8_1 *, strata::kernels::NativeExpertLayout, float *, float *) [with TG=18, SG=1, TI=true]" at line 9544

/home/runner/work/Strata/Strata/engine/src/kernels/cuda/iq_kernels.cu(6955): warning #128-D: loop is not reachable
              for (int j = 0; j < cn; ++j) {
              ^
          detected during instantiation of "void strata::kernels::native_gu_lds_kernel<TG,SG,TI>(const unsigned long long *, const int32_t *, const int32_t *, const int32_t *, const block_q8_1 *, strata::kernels::NativeExpertLayout, float *, float *) [with TG=21, SG=1, TI=true]" at line 9545

/home/runner/work/Strata/Strata/engine/src/kernels/cuda/iq_kernels.cu(6955): warning #128-D: loop is not reachable
              for (int j = 0; j < cn; ++j) {
              ^
          detected during instantiation of "void strata::kernels::native_gu_lds_kernel<TG,SG,TI>(const unsigned long long *, const int32_t *, const int32_t *, const int32_t *, const block_q8_1 *, strata::kernels::NativeExpertLayout, float *, float *) [with TG=23, SG=1, TI=true]" at line 9546

/home/runner/work/Strata/Strata/engine/src/kernels/cuda/iq_kernels.cu(6955): warning #128-D: loop is not reachable
              for (int j = 0; j < cn; ++j) {
              ^
          detected during instantiation of "void strata::kernels::native_gu_lds_kernel<TG,SG,TI>(const unsigned long long *, const int32_t *, const int32_t *, const int32_t *, const block_q8_1 *, strata::kernels::NativeExpertLayout, float *, float *) [with TG=22, SG=1, TI=true]" at line 9547

/home/runner/work/Strata/Strata/engine/src/kernels/cuda/iq_kernels.cu(10212): warning #177-D: function "strata::kernels::<unnamed>::w2_h2" was declared but never referenced
                            half2 w2_h2(uint32_t v) { half2 h; memcpy(&h, &v, 4); return h; }
                                  ^

[187/192] Linking CXX static library libstrata_kernels.a
[188/192] Linking CXX static library libstrata_engine.a
[189/192] Linking CXX static library libstrata_prefill.a
[190/192] Linking CXX static library libstrata_qwen35.a
[191/192] Linking CXX static library libstrata_hy4_flash.a
[192/192] Linking CXX executable strata
-- The C compiler identification is GNU 11.4.0
-- The CXX compiler identification is GNU 11.4.0
-- Detecting C compiler ABI info
-- Detecting C compiler ABI info - done
-- Check for working C compiler: /usr/bin/cc - skipped
-- Detecting C compile features
-- Detecting C compile features - done
-- Detecting CXX compiler ABI info
-- Detecting CXX compiler ABI info - done
-- Check for working CXX compiler: /usr/bin/c++ - skipped
-- Detecting CXX compile features
-- Detecting CXX compile features - done
-- STRATA_KEEP_SYMBOLS: host debug information on (the code does not change)
-- strata-vision: portable build (AVX2 baseline, runs on other PCs)
-- The CUDA compiler identification is NVIDIA 13.0.88 with host compiler GNU 11.4.0
-- Detecting CUDA compiler ABI info
-- Detecting CUDA compiler ABI info - done
-- Check for working CUDA compiler: /usr/local/cuda/bin/nvcc - skipped
-- Detecting CUDA compile features
-- Detecting CUDA compile features - done
-- Found CUDAToolkit: /usr/local/cuda/targets/x86_64-linux/include;/usr/local/cuda/targets/x86_64-linux/include/cccl (found version "13.0.88")
-- Performing Test CMAKE_HAVE_LIBC_PTHREAD
-- Performing Test CMAKE_HAVE_LIBC_PTHREAD - Success
-- Found Threads: TRUE
-- Configuring done (2.7s)
-- Generating done (0.0s)
-- Build files have been written to: /home/runner/work/Strata/Strata/build-vision-cuda13
[1/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/image_resize.cpp.o
[2/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/vit_geometry.cpp.o
[3/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/gguf_lite.cpp.o
[4/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/own_reader.cpp.o
[5/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/cpu_ops.cpp.o
[6/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/cpu_kernels_scalar.cpp.o
[7/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/vit_ref.cpp.o
[8/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/image_prep.cpp.o
[9/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/vit_cpu.cpp.o
[10/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/cpu_kernels_sse41.cpp.o
[11/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/cpu_kernels_neon.cpp.o
[12/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/cpu_kernels_avx.cpp.o
[13/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/cpu_kernels_avx2.cpp.o
[14/18] Building CXX object CMakeFiles/strata-vision.dir/strata_vision.cpp.o
[15/18] Building CXX object own/CMakeFiles/strata_vit_own.dir/cpu_kernels_avx512.cpp.o
[16/18] Building CUDA object own/CMakeFiles/strata_vit_own.dir/vit_gpu.cu.o
[17/18] Linking CXX static library own/libstrata_vit_own.a
[18/18] Linking CXX executable bin/strata-vision
kept strata -> /home/runner/work/Strata/Strata/symbols/strata-engine-0.1.85-linux-x86_64-cuda-cuda13/strata.debug (161.2 MiB, build-id 08e6081388ead81b4292f4e7db5368a4ed06a87b); shipped binary 262.6 MiB
kept strata-vision -> /home/runner/work/Strata/Strata/symbols/strata-engine-0.1.85-linux-x86_64-cuda-cuda13/strata-vision.debug (6.1 MiB, build-id 93864e5566a72978ff97e9422e404f650d3aca02); shipped binary 1.2 MiB
copied 3 libraries (832.6 MiB incl. data) to /tmp/strata-engine-stage.Cq5s1N; 7 system libraries left to the OS
  libcublas.so.13 <- /usr/local/cuda-13.0/targets/x86_64-linux/lib/libcublas.so.13.1.1.3
  libcublasLt.so.13 <- /usr/local/cuda-13.0/targets/x86_64-linux/lib/libcublasLt.so.13.1.1.3
  libcudart.so.13 <- /usr/local/cuda-13.0/targets/x86_64-linux/lib/libcudart.so.13.0.96
refusing to package: a program or library looks for libraries in a folder of the build machine (RUNPATH / RPATH), so a PC without them would not start it:
  strata: /usr/local/cuda-13.0/targets/x86_64-linux/lib
Build with -DCMAKE_BUILD_WITH_INSTALL_RPATH=ON -DCMAKE_INSTALL_RPATH='$ORIGIN' (see tools/packaging/elf_check.py).
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/usr/bin/git version
git version 2.56.1
Temporarily overriding HOME='/home/runner/work/_temp/16781b60-539f-43ee-a498-a80988715cbb' before making global git config changes
Adding repository directory to the temporary git global config as a safe directory
[command]/usr/bin/git config --global --add safe.directory /home/runner/work/Strata/Strata
[command]/usr/bin/git config --local --name-only --get-regexp core\.sshCommand
[command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :"
[command]/usr/bin/git config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
[command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :"
[command]/usr/bin/git config --local --name-only --get-regexp ^includeIf\.gitdir:
[command]/usr/bin/git submodule foreach --recursive git config --local --show-origin --name-only --get-regexp remote.origin.url
Cleaning up orphan processes
##[warning]Node.js 20 is deprecated. The following actions target Node.js 20 but are being forced to run on Node.js 24: actions/cache@v4, actions/checkout@v4, actions/setup-python@v5. For more information see: https://github.blog/changelog/2025-09-19-deprecation-of-node-20-on-github-actions-runners/
```

## engine windows-x86_64 cuda13: failure

Failed step: Build the engine package

Lines that look like errors:

```
CMake Error at C:/hostedtoolcache/windows/Python/3.12.10/x64/Lib/site-packages/cmake/data/share/cmake-4.4/Modules/CMakeDetermineCompilerId.cmake:966 (message):
  "CMakeCUDACompilerId.cu" failed.
  --sdk_dir "C:/Program Files (x86)/Windows Kits/10/" --display_error_number
  --sdk_dir "C:/Program Files (x86)/Windows Kits/10/" --display_error_number
  # --error 0x1 --
-- Configuring incomplete, errors occurred!
build_cuda_windows.py: failed: C:\hostedtoolcache\windows\Python\3.12.10\x64\Scripts\cmake.EXE -G Ninja
##[error]Process completed with exit code 1.
```

Last 120 lines:

```
  Files (x86)\Microsoft Visual Studio\Installer;C:\Program Files\Microsoft
  Visual
  Studio\2022\Enterprise\Common7\IDE\CommonExtensions\Microsoft\CMake\CMake\bin;C:\Program
  Files\Microsoft Visual
  Studio\2022\Enterprise\Common7\IDE\CommonExtensions\Microsoft\CMake\Ninja;C:\Program
  Files\Microsoft Visual
  Studio\2022\Enterprise\Common7\IDE\VC\Linux\bin\ConnectionManagerExe;C:\Program
  Files\Microsoft Visual Studio\2022\Enterprise\VC\vcpkg

  #$ INCLUDES="-IC:/Program Files/NVIDIA GPU Computing
  Toolkit/CUDA/v13.0/bin/../include" "-IC:/Program Files/NVIDIA GPU Computing
  Toolkit/CUDA/v13.0/bin/../include/cccl"

  #$ SYSTEM_INCLUDES=

  #$ LIBRARIES= "/LIBPATH:C:/Program Files/NVIDIA GPU Computing
  Toolkit/CUDA/v13.0/bin/../lib/x64"

  #$ CUDAFE_FLAGS=

  #$ PTXAS_FLAGS=

  #$ erase tmp/a_dlink.reg.c

  CMakeCUDACompilerId.cu

  #$ resource file tmp/CMakeCUDACompilerId.cpp4.ii.res:
  [-D__CUDA_ARCH_LIST__=750 -nologo -E -TP -EHsc -D__CUDACC__ -D__NVCC__
  "-IC:/Program Files/NVIDIA GPU Computing Toolkit/CUDA/v13.0/bin/../include"
  "-IC:/Program Files/NVIDIA GPU Computing
  Toolkit/CUDA/v13.0/bin/../include/cccl" -D__CUDACC_VER_MAJOR__=13
  -D__CUDACC_VER_MINOR__=0 -D__CUDACC_VER_BUILD__=88
  -D__CUDA_API_VER_MAJOR__=13 -D__CUDA_API_VER_MINOR__=0
  -D__NVCC_DIAG_PRAGMA_SUPPORT__=1 -D__CUDACC_DEVICE_ATOMIC_BUILTINS__=1 -FI
  "cuda_runtime.h" "CMakeCUDACompilerId.cu" ]

  #$ cl.exe @"tmp/CMakeCUDACompilerId.cpp4.ii.res" >
  "tmp/CMakeCUDACompilerId.cpp4.ii"

  CMakeCUDACompilerId.cu

  #$ cudafe++ --ms_c++14 --static-host-stub --device-hidden-visibility
  --microsoft_version=1944 --msvc_target_version=1944 --compiler_bindir
  "C:/Program Files/Microsoft Visual
  Studio/2022/Enterprise/VC/Tools/MSVC/14.44.35207/bin/HostX64/x64/../../../../../../.."
  --sdk_dir "C:/Program Files (x86)/Windows Kits/10/" --display_error_number
  --orig_src_file_name "CMakeCUDACompilerId.cu" --orig_src_path_name
  "D:\a\Strata\Strata\build-win-cuda13\CMakeFiles\4.4.3\CompilerIdCUDA\CMakeCUDACompilerId.cu"
  --allow_managed --m64 --parse_templates --gen_c_file_name
  "tmp/CMakeCUDACompilerId.cudafe1.cpp" --stub_file_name
  "CMakeCUDACompilerId.cudafe1.stub.c" --gen_module_id_file
  --module_id_file_name "tmp/CMakeCUDACompilerId.module_id"
  "tmp/CMakeCUDACompilerId.cpp4.ii"

  #$ resource file tmp/CMakeCUDACompilerId.cpp1.ii.res: [-D__CUDA_ARCH__=750
  -D__CUDA_ARCH_LIST__=750 -nologo -E -TP -DCUDA_DOUBLE_MATH_FUNCTIONS -EHsc
  -D__CUDACC__ -D__NVCC__ "-IC:/Program Files/NVIDIA GPU Computing
  Toolkit/CUDA/v13.0/bin/../include" "-IC:/Program Files/NVIDIA GPU Computing
  Toolkit/CUDA/v13.0/bin/../include/cccl" -D__CUDACC_VER_MAJOR__=13
  -D__CUDACC_VER_MINOR__=0 -D__CUDACC_VER_BUILD__=88
  -D__CUDA_API_VER_MAJOR__=13 -D__CUDA_API_VER_MINOR__=0
  -D__NVCC_DIAG_PRAGMA_SUPPORT__=1 -D__CUDACC_DEVICE_ATOMIC_BUILTINS__=1 -FI
  "cuda_runtime.h" "CMakeCUDACompilerId.cu" ]

  #$ cl.exe @"tmp/CMakeCUDACompilerId.cpp1.ii.res" >
  "tmp/CMakeCUDACompilerId.cpp1.ii"

  CMakeCUDACompilerId.cu

  #$ ""%CICC_PATH%\cicc" --ms_c++14 --static-host-stub
  --device-hidden-visibility --microsoft_version=1944
  --msvc_target_version=1944 --compiler_bindir "C:/Program Files/Microsoft
  Visual
  Studio/2022/Enterprise/VC/Tools/MSVC/14.44.35207/bin/HostX64/x64/../../../../../../.."
  --sdk_dir "C:/Program Files (x86)/Windows Kits/10/" --display_error_number
  --orig_src_file_name "CMakeCUDACompilerId.cu" --orig_src_path_name
  "D:\a\Strata\Strata\build-win-cuda13\CMakeFiles\4.4.3\CompilerIdCUDA\CMakeCUDACompilerId.cu"
  --allow_managed -arch compute_75 -m64 --no-version-ident -ftz=0 -prec_div=1
  -prec_sqrt=1 -fmad=1 --include_file_name "CMakeCUDACompilerId.fatbin.c"
  -tused --module_id_file_name "tmp/CMakeCUDACompilerId.module_id"
  --gen_c_file_name "tmp/CMakeCUDACompilerId.cudafe1.c" --stub_file_name
  "tmp/CMakeCUDACompilerId.cudafe1.stub.c" --gen_device_file_name
  "tmp/CMakeCUDACompilerId.cudafe1.gpu" "tmp/CMakeCUDACompilerId.cpp1.ii" -o
  "tmp/CMakeCUDACompilerId.ptx""

  The system cannot find the path specified.

  # --error 0x1 --





Call Stack (most recent call first):
  C:/hostedtoolcache/windows/Python/3.12.10/x64/Lib/site-packages/cmake/data/share/cmake-4.4/Modules/CMakeDetermineCompilerId.cmake:8 (CMAKE_DETERMINE_COMPILER_ID_BUILD)
  C:/hostedtoolcache/windows/Python/3.12.10/x64/Lib/site-packages/cmake/data/share/cmake-4.4/Modules/CMakeDetermineCompilerId.cmake:53 (__determine_compiler_id_test)
  C:/hostedtoolcache/windows/Python/3.12.10/x64/Lib/site-packages/cmake/data/share/cmake-4.4/Modules/CMakeDetermineCUDACompiler.cmake:163 (CMAKE_DETERMINE_COMPILER_ID)
  cmake/backends/cuda.cmake:26 (enable_language)
  CMakeLists.txt:267 (strata_cuda_toolchain)


-- Configuring incomplete, errors occurred!
build_cuda_windows.py: failed: C:\hostedtoolcache\windows\Python\3.12.10\x64\Scripts\cmake.EXE -G Ninja
##[error]Process completed with exit code 1.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
git version 2.56.1.windows.2
Temporarily overriding HOME='D:\a\_temp\1cc8a8eb-f8d0-4d22-a2f0-2e2d50ab5c69' before making global git config changes
Adding repository directory to the temporary git global config as a safe directory
[command]"C:\Program Files\Git\bin\git.exe" config --global --add safe.directory D:\a\Strata\Strata
[command]"C:\Program Files\Git\bin\git.exe" config --local --name-only --get-regexp core\.sshCommand
[command]"C:\Program Files\Git\bin\git.exe" submodule foreach --recursive "sh -c \"git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :\""
[command]"C:\Program Files\Git\bin\git.exe" config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
[command]"C:\Program Files\Git\bin\git.exe" submodule foreach --recursive "sh -c \"git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :\""
[command]"C:\Program Files\Git\bin\git.exe" config --local --name-only --get-regexp ^includeIf\.gitdir:
[command]"C:\Program Files\Git\bin\git.exe" submodule foreach --recursive "git config --local --show-origin --name-only --get-regexp remote.origin.url"
Cleaning up orphan processes
Terminate orphan process: pid (4664) (vctip)
Terminate orphan process: pid (7436) (mspdbsrv)
##[warning]Node.js 20 is deprecated. The following actions target Node.js 20 but are being forced to run on Node.js 24: actions/checkout@v4, actions/setup-python@v5, ilammy/msvc-dev-cmd@v1. For more information see: https://github.blog/changelog/2025-09-19-deprecation-of-node-20-on-github-actions-runners/
```
