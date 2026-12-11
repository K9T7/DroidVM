## 2026-12-11 — R15.3 GPU stable reference

- R566 APK/host unchanged; external GPU R15.3 is the sole recommended package for the tested device.
- 15/15 functional workloads passed on ARM64, x64 and x86; corrected diagnostic process capture on Windows PowerShell 5.1.
- Older GPU packages superseded, retained for reproducible builds and recovery. Fresh R15.3 installation subsequently passed 15/15 on a separate VM on the same device. Rollback pending.

# Changelog

## 2026-12-11 — R13 Unified Windows driver (recommended reference-device package)

- Unified installer 20.15.3.0 installed and booted on REDMAGIC 10S Pro.
- System OpenCL 256/256; desktop WGL, GLES1.1 and GLES2 pixel readback/presentation passed. ES 3.2 reported.
- Preserved R12.2 graphics core, new INF/test-signed catalog. No separate OpenCL install required.
- Updated downloads, guides, test records and release notes. APK R566 unchanged; R12.2 retained for recovery.
- x64/x86 graphics, full conformance, D3D12 rendering and sustained stability pending.

[Release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r13-unified-native-candidate) | [Evidence](https://github.com/K9T7/droidvm-gpu-build/blob/gpu-3d-build/docs/VALIDATION-R13.md) | [Build](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48685383341)

## 2026-12-09 — R12.2 external driver (historical / recovery)

- Corrected Windows-relative Vulkan ICD manifest; driver version 20.15.2.0; SYS/DLL unchanged, catalog regenerated/test-signed.
- Installation, automatic Vulkan discovery, Adreno enumeration and Vulkan Cube rendering demonstrated on REDMAGIC 10S Pro.
- D3D12 default adapter device creation at FL 11_0/11_1; higher levels unsupported. OpenGL native unverified, OpenCL unavailable.
- R12.1 retained for recovery; APK R566 unchanged. Updated bilingual installation walkthrough, downloads, checksums and test documentation.

[Release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-vulkan-fix2-retry) | [GPU validation](docs/GPU-VALIDATION.md)

## 2026-12-09 — R12.1 installer hotfix

- Certificate import fallback, exact Driver Store verification and explicit installer failure handling; no automatic restart.
- Original signed graphics binaries unchanged; reference owner reported successful installation.
- Corrected external QCOW2 supersedes the old embedded R12 disk. APK R566 unchanged; subsequently superseded by R12.2.

[Download R12.1](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1) | [Build](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48379459210)

## 2026-12-08 — R566 Reference (recommended development build)

- Exact upstream app and daemon revision from the reference phone.
- R13 host binaries verified against installed hashes and original wrapper restored.
- R12 auxiliary disk preserved; separate Android package cn.classfun.droidvr.
- Reference device: app, VM start, gVisor network and internet confirmed.
- Workaround: replace failing network interface with a new gVisor bridge and unique name.
- At initial publication, graphics tests were pending; see the later entries and validation report.

[Verified build](https://github.com/K9T7/DroidVM/actions/runs/48192759768) | [Source](https://github.com/K9T7/DroidVM/commit/d0b12cba904d3e20d708e8f028c8dd4159e450ed)

## Archived experiments (not recommended)

- v0.2/v0.2.1/v0.2.2: R13 direct integration, stylus compatibility and admission diagnostics; superseded by R566.
- v0.1: original R12 packaging and Graphics Center.

[Previous source, guides and experimental workflows](https://github.com/K9T7/DroidVM/tree/archive/universal-v0.2.2) | [v0.2 release](https://github.com/K9T7/DroidVM/releases/tag/v0.2) | [v0.1 release](https://github.com/K9T7/DroidVM/releases/tag/v0.1)
