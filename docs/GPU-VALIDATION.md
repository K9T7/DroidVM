# GPU validation — REDMAGIC 10S Pro

Test records dated 2026-12-09 and 2026-12-11 (reference device only). User-reported execution results, not independent laboratory certification. Functional validation and preliminary browser FPS observations; not a standardized performance benchmark.

## Latest milestone — R15.3 Unified (2026-12-11)

Driver 20.15.5.0, all 15 workloads PASS EXIT_CODE=0 on reference device. R15.1 clean VM installation followed by R15.3 diagnostics on identical signed driver. Vulkan and OpenCL system loader identity, GPU work and readback 256/256 each architecture; system WGL hardware Zink/Turnip RGBA readback; private installed EGL/GLES1/2 draw and swap. ES 3.2 reported, not conformance. [Full evidence](https://github.com/K9T7/droidvm-gpu-build/blob/e9c7ff44e96f1df8cd005ae6750a4aa8e45bc7c1/docs/VALIDATION-R15.3.md) · [Release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r15.3-unified-validation). A second clean R15.3 installation on a separate VM passed all 15 tests on 2026-12-11. Rollback, sustained stability and current D3D pending.

| API | ARM64 | x64 | x86 |
|---|---|---|---|
| Vulkan | PASS | PASS | PASS |
| OpenCL | PASS | PASS | PASS |
| WGL | PASS | PASS | PASS |
| GLES1 | PASS | PASS | PASS |
| GLES2 | PASS | PASS | PASS |

## Historical milestone — R13 Unified (2026-12-11)

Driver 20.15.3.0, Qualcomm Adreno 830 (DroidVM, unofficial build), Status OK. Unified installation and boot confirmed on the reference device. Native ARM64 probes used the active DriverStore package, not the isolated test disk. [Release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r13-unified-native-candidate) · [Exact source](https://github.com/K9T7/droidvm-gpu-build/tree/50c0c1a98937b3b7277038cc73a3a118656b00d1) · [CI](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48685383341) · [Detailed log excerpts](https://github.com/K9T7/droidvm-gpu-build/blob/gpu-3d-build/docs/VALIDATION-R13.md).

| Probe | Result | Evidence |
|---|---|---|
| OpenCL | PASS | Automatic system loader discovery, Adreno 830, 256/256 correct results, SYSTEM_OPENCL_REGISTERED_PASS |
| Desktop OpenGL | PASS | System32 OpenGL32.dll, WGL, Zink/Turnip, RGBA 255,0,0,255, GL_ERROR=0, SYSTEM_OPENGL_WGL_PASS |
| GLES1 | PASS | ES-CM 1.1, fixed-function triangle, readback, swap |
| GLES2 | PASS | Shader compile/link, triangle, readback, swap; ES 3.2 reported |
| EGL | PASS in GLES probes | EGL 1.4, EGL_SUCCESS 0x3000 |

All four probe logs reported EXIT_CODE=0. Vulkan PnP manifest discovered and Adreno 830 selected during these tests; standalone Vulkan/D3D retests on R13 pending. Original R12.2 graphics core and manifest preserved; new INF/catalog and native Zink/clvk runtimes. Not WHQL; no full conformance or x64/x86 application claim.

## Configuration (historical R12.1/R12.2)

- Android host: REDMAGIC 10S Pro, Adreno 830; R566 reference APK, R13 Crosvm host.
- Guest: Windows 11 Pro ARM64, build 26300, approximately 8 GB guest RAM (R12.2 DxDiag).
- R12.2 DxDiag: Qualcomm Adreno 830 (DroidVM, unofficial build), PCI vendor/device 1AF4:1050, driver 20.15.2.0, WDDM 2.0, DDI 12, maximum advertised feature level 11_1, 2688 x 1216 at 60 Hz. Device Problem Code: No Problem; Direct3D enabled; not WHQL certified.
- Reported dedicated display memory is a virtual adapter value, not physical dedicated VRAM.

## Direct3D 11 / Direct2D — R12.1

Native ARM64 [A830-GPU-Test.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/a830-gpu-test-v1/A830-GPU-Test.exe), version 1.0. Hardware adapter reported as Qualcomm Adreno 830 (DroidVM, unofficial build), vendor 1af4, device 1050, feature b000. Pixel readback at three positions per test; reported results:

| Test | Result | Hash |
|---|---|---|
| CLEAR | PASS | 1c9a7324d5942325 |
| D3D11_DRAW | PASS | c99e7487b76ca325 |
| D2D_BLEND | PASS | c660ed5e01c46b25 |
| SHARED_OPEN | PASS | 1c9a7324d5942325 |
| SHARED_RETURN | PASS | 2dc799b13582a325 |

WARP comparison also passed clear, draw and blend; hardware results were reported separately. These are correctness checks, not frame rate measurements. Retest on R13 pending.

## Vulkan — R12.2

[Historical R12.2 experimental driver](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-vulkan-fix2-retry); binary driver unchanged from R12.1, manifest path corrected and package re-signed for testing. The Windows system loader (1.3.301) discovered the ICD via PnP without explicit driver overrides.

```text
Found ICD manifest file ...\freedreno_icd.aarch64.json, version 1.0.1
Searching for ICD drivers named .\vulkan_freedreno.dll
LOADER: C:\Windows\System32\vulkan-1.dll
RESULT: 0
```

Earlier direct ICD test on R12.1 reported Adreno (TM) 830 (raytracing disabled), Vulkan 1.4.358, one GPU. R12.2 instance creation now passes using the system loader. A screenshot supplied on 2026-12-09 at 21:35 shows Vulkan Cube rendering and VulkanInfo enumerating GPU0 as Adreno (TM) 830 (raytracing disabled), integrated GPU, vendor 0x5143, device 0x44050000, API 1.4.358, Mesa Turnip 26.3.0-devel (git-1d9ddc7649), conformanceVersion reported 1.4.0.0. This field is not independent certification of this custom package. An approximately eight-second user recording at 21:38 shows the command `vkcube.exe --width 1280 --height 720 --c 10000` and the cube visibly changing orientation. This establishes basic rendering and animation, not completion of 10,000 frames or sustained stability.

## Direct3D 12 — R12.2

D3D12CreateDevice with a null adapter (default adapter), requesting ID3D12Device:

```text
Level 0xB000: PASS (0x00000000)
Level 0xB100: PASS (0x00000000)
Level 0xC000: FAIL (0x887A0004)
Level 0xC100: FAIL (0x887A0004)
```

Feature levels 11_0 and 11_1 pass creation; 12_0 and 12_1 fail with DXGI_ERROR_UNSUPPORTED. The adapter was not explicitly selected in this probe. DxDiag corroborates the hardware adapter's advertised maximum of 11_1; actual D3D12 hardware rendering and compute remain unverified.

## OpenGL / OpenCL — R12.2

Windows opengl32.dll and opencl.dll present, but accelerated OpenGL is not established. Khronos OpenCL Vendors registry key not found; clGetPlatformIDs returned -1001 (CL_PLATFORM_NOT_FOUND_KHR). No OpenCL platform validated. Historical R12.2 result; R13 integration passes the native probes above.

## WebGL Aquarium — preliminary 720p measurements

User screenshots from 19:35–19:37 on 2026-12-09, before the R12.2 Vulkan validation; consistent with the R12.1 test session (DxDiag screenshot shows driver 20.15.1.9). Each value is the displayed FPS at capture, not an average over a controlled interval.

| Fish | Canvas | Observed FPS |
|---:|---|---:|
| 100 | 1280 × 720 | 59 |
| 1,000 | 1280 × 720 | 59 |
| 5,000 | 1280 × 720 | 43 |
| 10,000 | 1280 × 720 | 22 |

[WebGL Aquarium test](https://webglsamples.org/aquarium/aquarium.html). Edge 158.0.4370.61 reports hardware-accelerated Canvas, Compositing, WebGL, WebGPU, Video Decode and Video Encode, with OpenGL enabled. Rasterization and Skia Graphite are unavailable. The browser status alone does not prove native OpenGL ICD support, hardware video codec execution, or the exact graphics backend; GL_RENDERER was not captured. No CPU scores, average FPS, frame-time distribution, thermals or sustained tests yet.

## Media evidence

<!-- MEDIA-GALLERY -->
![Vulkan Cube on Adreno 830 — R12.2](media/2026-12-09/vulkan-cube-adreno830.webp)

**[Demo video — Vulkan Cube (8 s)](media/2026-12-09/vulkan-cube-demo.mp4)** · [MP4 download](https://raw.githubusercontent.com/K9T7/DroidVM/universal/docs/media/2026-12-09/vulkan-cube-demo.mp4)

### Test gallery

**Windows 11 ARM64**

![Windows 11 ARM64](media/2026-12-09/windows-desktop.webp)

**DxDiag R12.1 / WDDM 2.0**

![DxDiag R12.1 / WDDM 2.0](media/2026-12-09/dxdiag-r12.1.webp)

**Edge GPU status**

![Edge GPU status](media/2026-12-09/edge-gpu-status.webp)

**100 fish / 59 FPS**

![100 fish / 59 FPS](media/2026-12-09/webgl-100-fish-59fps.webp)

**1,000 fish / 59 FPS**

![1,000 fish / 59 FPS](media/2026-12-09/webgl-1000-fish-59fps.webp)

**5,000 fish / 43 FPS**

![5,000 fish / 43 FPS](media/2026-12-09/webgl-5000-fish-43fps.webp)

**10,000 fish / 22 FPS**

![10,000 fish / 22 FPS](media/2026-12-09/webgl-10000-fish-22fps.webp)
<!-- MEDIA-GALLERY-END -->

### Next validation steps

Repeat D3D11 tests on R15.3; explicitly select the Adreno adapter for D3D12 rendering tests, measure desktop GL maximum version, test x64/x86 applications, rollback, sustained frame times and thermals, and repeat WebGL with controlled settings.

## Scope

The R566 APK and original runtime archive are unchanged. R15.3 Unified is the stable reference package for the tested device; earlier packages are superseded and retained for reproducibility/recovery. Functional probe results are not certification. Personal identifiers from the original DxDiag are omitted.
