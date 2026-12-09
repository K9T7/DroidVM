# DroidVM R566 reference | R13 host + R12.2 external GPU driver

Latest device-tested combination for REDMAGIC 10S Pro: R566 APK (unchanged), R13 host and external Windows ARM64 R12.2 (20.15.2.0). Installation, automatic Vulkan ICD discovery, Adreno 830 enumeration and Vulkan Cube rendering confirmed. Experimental prerelease, not WHQL.

## Downloads / arquivos

- [APK R566](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk) · [APK SHA-256](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt)
- **[QCOW2 R12.2 — offline driver disk](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-vulkan-fix2-retry/Windows-GPU-R12.qcow2)** (7,602,176 bytes; external source of truth)
- [Setup.exe R12.2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-vulkan-fix2-retry/DroidVM-GPU-Setup.exe) · [Driver checksums](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-vulkan-fix2-retry/SHA256SUMS.txt)
- [Previous R12.1 / rollback](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1)

R12.2 QCOW2 SHA-256: `0cd62be8d33d9cf3a918113dacd45fbc3bea15bae99e87d7927ccea1ab396552`.

Do not export the original R12 disk embedded in the unchanged APK. The runtime tar.gz is a build input. Windows is not included. Back up and shut down the VM; use SimpleFB temporarily, attach the new external QCOW2 as secondary disk or download Setup.exe inside Windows, run as administrator, shut down completely, then enable compatible VirtIO GPU / Native Context DRM-KGSL. See the full guides.

- [Tutorial PT-BR](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.md) · [English](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.en.md)
- [GPU validation and preliminary WebGL FPS](https://github.com/K9T7/DroidVM/blob/universal/docs/GPU-VALIDATION.md)
- [APK CI](https://github.com/K9T7/DroidVM/actions/runs/48192759768) · [R12.2 CI](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48405469961) · [Credits](https://github.com/K9T7/DroidVM/blob/universal/docs/CREDITS.md)

R12.1 Direct3D 11/Direct2D pixel tests passed; R12.2 D3D12 creation passed at FL 11_0/11_1 only. Native OpenGL unverified and OpenCL unavailable. No claims of complete gaming compatibility or sustained benchmark performance.
