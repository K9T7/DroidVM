# DroidVM Universal | R566 + R13 host + R13 Unified GPU

> **Recommended reference-device setup: R566 APK + R13 host + external R13 Unified Windows driver (20.15.3.0).** Installation and all four installed native probes passed on REDMAGIC 10S Pro on 2026-12-11: system OpenCL 256/256, desktop WGL, GLES1.1 and GLES2 via Zink/Turnip. Experimental prerelease, not WHQL. Use the external R13 Unified download instead of the old embedded R12.

Unofficial Android VM manager fork with experimental Windows ARM64 Adreno 830 graphics integration.

[Português (Brasil)](README.md) | [Upstream DroidVM](https://github.com/Droid-VM/DroidVM) | [Credits](docs/CREDITS.md)

## Recommended build

- [Direct APK download](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk)
- [Build provenance](https://github.com/K9T7/DroidVM/actions/runs/48192759768) (use the permanent release APK above)
- [R12.2 rollback package](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-vulkan-fix2-retry) · [R12.1 historical package](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1)
- [Release files](https://github.com/K9T7/DroidVM/releases/tag/r566-reference-runtime): select only `DroidVM-R566-R13-reference.apk` with `SHA256SUMS.txt`; the runtime archive is a build input.
- [R13 Unified offline auxiliary disk (QCOW2)](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/Windows-GPU-R13-Unified.qcow2) · [SHA-256](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/SHA256SUMS.txt)
- [R13 Unified Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/DroidVM-GPU-Setup.exe)
- [ARM64 pixel test executable](https://github.com/K9T7/droidvm-gpu-build/releases/download/a830-gpu-test-v1/A830-GPU-Test.exe)

Based on official 0.0.6.r566.g54005d71 with the reference device's R13 host binaries and wrapper, and the original R12 guest disk (superseded by the external R13 Unified download). Package `cn.classfun.droidvr`. The owner of a REDMAGIC 10S Pro confirmed VM boot and internet via a newly created gVisor bridge. Native GL/GLES/CL integration is now validated; rendering coverage and performance measurements remain incomplete. No other devices are validated.

## Demonstration and performance

**Windows 11 ARM64 on REDMAGIC 10S Pro · Adreno 830 · Gunyah · Crosvm R13**

Vulkan 1.4.358 via Mesa Turnip: automatic instance creation, Adreno enumeration and Vulkan Cube rendering demonstrated on R12.2. The supplied clip shows animation, not completion of 10,000 frames.

| WebGL Aquarium — 720p | Observed FPS |
|---|---:|
| 100 fish | 59 |
| 1,000 fish | 59 |
| 5,000 fish | 43 |
| 10,000 fish | 22 |

Screenshots taken before R12.2 on 2026-12-09. Values are displayed FPS at capture, not controlled averages. Edge reports hardware-accelerated WebGL, WebGPU and compositing; the exact backend was not captured.

<!-- MEDIA-GALLERY -->
![Vulkan Cube on Adreno 830 — R12.2](docs/media/2026-12-09/vulkan-cube-adreno830.webp)

**[Demo video — Vulkan Cube (8 s)](docs/media/2026-12-09/vulkan-cube-demo.mp4)** · [MP4 download](https://raw.githubusercontent.com/K9T7/DroidVM/universal/docs/media/2026-12-09/vulkan-cube-demo.mp4)

### Test gallery

| Windows 11 | DxDiag R12.1 |
|---|---|
| ![Desktop](docs/media/2026-12-09/windows-desktop.webp) | ![DxDiag](docs/media/2026-12-09/dxdiag-r12.1.webp) |

| 100 fish · 59 FPS | 1,000 fish · 59 FPS |
|---|---|
| ![100 fish](docs/media/2026-12-09/webgl-100-fish-59fps.webp) | ![1,000 fish](docs/media/2026-12-09/webgl-1000-fish-59fps.webp) |

| 5,000 fish · 43 FPS | 10,000 fish · 22 FPS |
|---|---|
| ![5,000 fish](docs/media/2026-12-09/webgl-5000-fish-43fps.webp) | ![10,000 fish](docs/media/2026-12-09/webgl-10000-fish-22fps.webp) |

[Edge GPU status](docs/media/2026-12-09/edge-gpu-status.webp) · [SHA-256](docs/media/2026-12-09/SHA256SUMS.txt)
<!-- MEDIA-GALLERY-END -->

## GPU validation

| Test | Result |
|---|---|
| Direct3D 11 / Direct2D (R12.1) | Pixel correctness tests passed |
| Vulkan (R12.2) | Automatic ICD discovery, GPU enumeration and Vulkan Cube rendering demonstrated |
| Direct3D 12 (R12.2) | Default adapter device creation passed at 11_0 and 11_1; rendering pending |
| R13 Unified | Installed and booted, 20.15.3.0, Status OK |
| Desktop OpenGL (R13) | System WGL / Zink, correct pixel and no GL error |
| GLES1.1 and GLES2 (R13) | Hardware rendering, readback and swap passed; ES 3.2 reported |
| OpenCL (R13) | Automatic system loader discovery, 256/256 compute values |
| x64/x86 graphics / full conformance | Pending |

[Detailed GPU validation, methodology and limitations](docs/GPU-VALIDATION.md). Preliminary FPS observations are recorded above; standardized scores, averages and sustained stability remain pending.

## Quick start

Back up the VM and shut it down. Stop the official daemon before running the fork. Install the R566 APK, complete setup, and create a gVisor bridge using a unique bridge name (e.g. dvbr13), NAT and DHCP. Start the network before attaching it to the VM. If start admission fails, test without a NIC and recreate the network separately. Never attach the same writable boot disk to two live VMs.

If the guest already runs 20.15.3.0 successfully, do not reinstall. Upgrade R12/R12.1/R12.2 to R13 Unified using the following steps; back up first and keep the previous package for rollback. No separate R13.1 installation required; roll back any permanently installed R13.1 sidecar first. For installation or upgrade, temporarily disable VirtIO GPU and boot SimpleFB. If the guest has internet, open its Windows browser and download [Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/DroidVM-GPU-Setup.exe); run it as administrator. Otherwise, download [Windows-GPU-R13-Unified.qcow2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/Windows-GPU-R13-Unified.qcow2) on Android. Import the downloaded Windows-GPU-R13-Unified.qcow2 into Disks and attach it as a secondary disk while the VM is off. In Windows open This PC > WINGPU_R13, then run Setup.exe as administrator. Shut down Windows, re-enable VirtIO GPU and the compatible Native Context DRM/KGSL backend. See [installation and recovery (Portuguese)](docs/INSTALLATION.md) and the [English walkthrough](docs/INSTALLATION.en.md).

Android 13+ ARM64, root and supported hardware virtualization required. Windows is not included. Development signing is not compatible with official app updates.

[Exact R13 source](https://github.com/K9T7/droidvm-gpu-build/tree/50c0c1a98937b3b7277038cc73a3a118656b00d1) | [R13 CI](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48685383341) | [R13 test record](https://github.com/K9T7/droidvm-gpu-build/blob/gpu-3d-build/docs/VALIDATION-R13.md) | [Technical reference](docs/REFERENCE-R566.md) | [Changelog](CHANGELOG.md) | [Build workflow](.github/workflows/build.yml) | [Issues](https://github.com/K9T7/DroidVM/issues)

Original copyright and licenses preserved. [GPL license](LICENSE.txt), [licensing details](LICENSING.md), [upstream credits](docs/CREDITS.md).
