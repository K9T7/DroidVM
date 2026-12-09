# GPU validation — REDMAGIC 10S Pro

Test record dated 2026-12-09 (reference device only). User-reported execution results, not independent laboratory certification. This is a functional validation report, not a performance benchmark.

## Configuration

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

WARP comparison also passed clear, draw and blend; hardware results were reported separately. These are correctness checks, not frame rate measurements. Retest on R12.2 pending.

## Vulkan — R12.2

[Experimental driver candidate](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-vulkan-fix2-retry); binary driver unchanged from R12.1, manifest path corrected and package re-signed for testing. The Windows system loader (1.3.301) discovered the ICD via PnP without explicit driver overrides.

```text
Found ICD manifest file ...\freedreno_icd.aarch64.json, version 1.0.1
Searching for ICD drivers named .\vulkan_freedreno.dll
LOADER: C:\Windows\System32\vulkan-1.dll
RESULT: 0
```

Earlier direct ICD test on R12.1 reported Adreno (TM) 830 (raytracing disabled), Vulkan 1.4.358, one GPU. R12.2 instance creation now passes using the system loader. Actual rendering, device enumeration on R12.2 and sustained stability require separate evidence; no vkcube result or screenshot has been supplied for publication.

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

Windows opengl32.dll and opencl.dll present, but accelerated OpenGL is not established. Khronos OpenCL Vendors registry key not found; clGetPlatformIDs returned -1001 (CL_PLATFORM_NOT_FOUND_KHR). No OpenCL platform validated. Zink and clvk integration is not part of this validation.

## Performance and media evidence

No verified FPS, frame times, CPU/GPU benchmark scores, thermal measurements, screenshots or videos are available for publication at this point. Do not infer performance from the functional checks. Future performance results should include test version, graphics API, adapter, resolution, settings, duration and measured scores. Screenshots and video must show actual execution on the reference device.

## Scope

The R566 APK and existing recommended R12.1 release downloads are unchanged. R12.2 is documented as a separate experimental candidate. No new driver features are claimed by this report. Personal identifiers from the original DxDiag are omitted.
