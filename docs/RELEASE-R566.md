# DroidVM R566 reference | R13 host + R13 Unified GPU

Latest tested combination on REDMAGIC 10S Pro, 2026-12-11: unchanged R566 APK, Crosvm R13 host and external Windows ARM64 R13 Unified driver (20.15.3.0). Installation and four native API probes passed: system OpenCL 256/256, desktop WGL, GLES1.1 and GLES2 via Zink/Turnip. ES 3.2 reported. Experimental prerelease, not WHQL.

## Downloads / arquivos

- [APK R566](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk) · [APK SHA-256](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt)
- **[QCOW2 R13 Unified](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/Windows-GPU-R13-Unified.qcow2)** (36,438,016 bytes; canonical driver release)
- [Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/DroidVM-GPU-Setup.exe) · [Driver checksums](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/SHA256SUMS.txt)
- [R12.2 recovery](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-vulkan-fix2-retry)

R13 QCOW2 SHA-256: `3343ea663507e209944be0faab36af48a186720ed2a4eceaf30d8da9a314df3f`. Windows-GPU-R12.qcow2 on this release is historical recovery only. Runtime archive is a build input. APK and embedded old R12 unchanged. Do not export embedded R12 from Graphics Center for new installs.

Back up the stopped VM. Boot SimpleFB, attach external QCOW2 as secondary disk or download Setup.exe inside Windows; run as administrator, shut down fully, enable VirtIO GPU Native Context DRM/KGSL. No separate R13.1 needed; roll back permanent R13.1 sidecar first.

- [Tutorial PT-BR](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.md) · [English](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.en.md)
- [GPU validation and historical FPS](https://github.com/K9T7/DroidVM/blob/universal/docs/GPU-VALIDATION.md) · [R13 evidence](https://github.com/K9T7/droidvm-gpu-build/blob/gpu-3d-build/docs/VALIDATION-R13.md)
- [R13 GPU CI](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48685383341) · [Exact GPU source](https://github.com/K9T7/droidvm-gpu-build/tree/50c0c1a98937b3b7277038cc73a3a118656b00d1)

Standalone Vulkan cube (R12.2) and D3D11/D2D pixel tests (R12.1) are historical. D3D12 FL11_0/11_1 creation only, rendering pending. x64/x86 graphics, full conformance, other devices and sustained performance unverified. Windows image not included.
