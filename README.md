# DroidVM Universal

**Windows 11 ARM64 on Android with improved hardware graphics acceleration (R12).**

[Português (Brasil)](https://github.com/K9T7/DroidVM/blob/universal/README.pt-BR.md) | [Installation guide](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.md) | [Credits](https://github.com/K9T7/DroidVM/blob/universal/docs/CREDITS.md) | [Technical details](https://github.com/K9T7/DroidVM/blob/universal/docs/UNIVERSAL.md)

> **Unofficial fork of [DroidVM](https://github.com/Droid-VM/DroidVM), originally created by [BigfootACA](https://github.com/BigfootACA) and developed by the Droid-VM community.** This project integrates and packages existing work; it is not a new virtualization engine or an official release.

## 1. What this fork solves

Windows graphics acceleration was already developed by the original DroidVM project. On our REDMAGIC 10S Pro (Adreno 830), earlier driver builds could render basic Direct3D 11 scenes but showed corrupted Windows UI elements. R12 integrates shader and capability fixes to address those artifacts.

**Result on the reference device:** Direct3D hardware acceleration is enabled, and after R12 the owner reported that the visible desktop/UI corruption appeared resolved. DxDiag on December 8, 2026 reported a loaded hardware GPU adapter (VirtIO PCI 1AF4:1050), driver 20.15.1.9, WDDM 2.0 and enabled Direct3D, DirectDraw and AGP.

This is the main achievement of R12. The full post-R12 rendering test, physical GPU counters, D3D12 and video decode are not yet independently verified. The modified Android APK is a separate development build that still requires device testing. Universal GPU compatibility is a goal, not an existing guarantee.

## 2. Download — choose one option

| Option | File | Download |
|---|---|---|
| A — Modified Android app with R12 bundled | DroidVM-Universal-v0.1.apk | [Releases — APK](https://github.com/K9T7/DroidVM/releases) |
| B — Keep your current DroidVM | DroidVM-GPU-Setup.exe | [R12 driver release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/wingpu-a830-48029114197) |
| C — Manual Windows driver installation | DroidVM-GPU-driver.zip | [R12 driver release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/wingpu-a830-48029114197) |

**You do not need our modified APK to use R12.** The Windows driver is separate from the Android app.

For option A, use the [Releases page](https://github.com/K9T7/DroidVM/releases) and look for v0.1 and its APK asset. If the release has not appeared yet, use the [verified build artifact](https://github.com/K9T7/DroidVM/actions/runs/48076157750/artifacts/16175411045) (ZIP, login may be required). The release publication workflow also packages the standalone R12 installer and auxiliary QCOW2. Check SHA256SUMS.txt before installation. The APK is debug-signed, not production-signed. The driver also remains available in the [original R12 release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/wingpu-a830-48029114197).

## 3. Requirements and compatibility

| Requirement | Details |
|---|---|
| Android | 13 or newer, ARM64, root access |
| Virtualization | Firmware/kernel with usable Gunyah, GenieZone or KVM; GPU path requires compatible native context |
| Windows | Bootable Windows 11 ARM64 guest; Windows is not included |
| Graphics for R12 | Qualcomm Adreno, working Native Context DRM to KGSL |
| Storage and RAM | Enough for Android, guest and a full offline VM backup |

| GPU | R12 status |
|---|---|
| Adreno 830 (REDMAGIC 10S Pro) | Reference device: acceleration enabled, apparent UI fix reported |
| Other Adreno 7xx / 8xx | Experimental, not validated with this package |
| Mali / Xclipse / other GPU families | Not supported by R12 |

A device node or GPU name alone does not prove a functioning hypervisor or native graphics backend.

## 4. Install R12 safely

1. **Power off the VM and back up its Windows disk, UEFI files and configuration.** Do not overwrite the boot disk.
2. **Option A:** stop the original DroidVM daemon, install the modified APK, finish its setup and open Settings > Graphics Center. Export a new `Windows-GPU-R12.qcow2`. **Option B:** transfer the standalone installer to Windows using a supported auxiliary disk or file transfer.
3. Attach the auxiliary disk to the existing Windows VM. Keep SimpleFB enabled and temporarily disable VirtIO GPU.
4. Boot Windows and run `DroidVM-GPU-Setup.exe` as administrator. The installer uses a test certificate and enables TESTSIGNING if required. It is not WHQL-certified.
5. Shut down Windows fully. Re-enable VirtIO GPU and the compatible Native Context DRM-to-KGSL backend, then boot again.
6. Verify hardware rendering. If the screen becomes unusable, stop the VM, disable VirtIO GPU, boot SimpleFB and restore the previous driver or backup.

**Full instructions, including preparing an auxiliary disk, exact reference settings, integrity checks and rollback: [English](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.md) | [Português](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.pt-BR.md).**

Do not run the original and modified root daemons simultaneously. No unfamiliar kernel module or custom host library is installed automatically by the new APK.

## 5. How to check acceleration

- Run `dxdiag`: confirm hardware GPU attributes and Direct3D enabled.
- Open `edge://gpu`: check hardware compositing and WebGL rather than a software renderer.
- Run the [ARM64 pixel diagnostic](https://github.com/K9T7/droidvm-gpu-build/actions/runs/47952464366): HARDWARE tests CLEAR, D3D11_DRAW, D2D_BLEND and shared-texture tests should pass. A WARP-only pass is not success.

A GPU label and enabled flags are evidence of driver setup, not proof that all GPU features work. R12 deliberately restricts unsupported D3D11 capabilities to avoid incorrect rendering.

## 6. What we changed

| Component | Downstream changes |
|---|---|
| Windows driver R12 | Adreno 830 adaptations, backported Direct2D/WinUI/DWM shader fixes, integer vertex signature handling, min10float normalization, conservative capabilities and cache cleanup |
| Android app | Graphics Center with local GPU/SoC/RAM/device-node detection, embedded verified R12 installer disk and export to storage |
| Build and distribution | Pinned source, checksums, reproducible CI and documentation |

The original native host runtime remains in the APK; earlier experimental R5 Android libraries are not automatically included. Automatic Windows driver installation, device-specific GPU profiles and production signing are future work.

## 7. Source code, credits and license

- [Original DroidVM](https://github.com/Droid-VM/DroidVM) — BigfootACA and upstream contributors.
- [Original Windows GPU stack](https://github.com/Droid-VM/virtio-d3d11) — Droid-VM team, anonymix007 (credited in inherited packaging) and contributors.
- [KhanhNguyen9872](https://github.com/KhanhNguyen9872) — decisive R12 UI fixes: [Triton PR #1](https://github.com/Droid-VM/virtio-d3d11/pull/1), [DXBC-SPIRV PR #109](https://github.com/doitsujin/dxbc-spirv/pull/109) and [guest-driver PR #1](https://github.com/Gl1ch5/droidvm-win11-gpu-driver/pull/1).
- [K9T7](https://github.com/K9T7) — downstream integration, tests, packaging and documentation only.

[Full credits](https://github.com/K9T7/DroidVM/blob/universal/docs/CREDITS.md) | [Original README](https://github.com/K9T7/DroidVM/blob/universal/docs/UPSTREAM-README.md) | [APK source](https://github.com/K9T7/DroidVM/tree/universal) | [R12 source](https://github.com/K9T7/droidvm-gpu-build/tree/63df36a26dd114ee37f5b210edb3edc2a3e2cd5f)

The original licenses and copyright notices are preserved. See [LICENSE.txt](https://github.com/K9T7/DroidVM/blob/universal/LICENSE.txt), [LICENSING.md](https://github.com/K9T7/DroidVM/blob/universal/LICENSING.md) and the licenses of dependencies. No ownership of upstream work is claimed. Windows is proprietary and not distributed here.

## 8. Build or report a problem

For a source build, follow the toolchain instructions in the [installation guide](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.md), clone the `universal` branch recursively, run `bash scripts/universal/prepare-r12.sh`, then `./gradlew :app:assembleDebug`.

For fork-specific problems use [our issues](https://github.com/K9T7/DroidVM/issues), including device/GPU, Android/kernel, VM settings, build commit, DxDiag and diagnostic logs. For defects reproduced on original DroidVM, use [upstream issues](https://github.com/Droid-VM/DroidVM/issues). Do not include private data.
