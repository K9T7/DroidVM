# R566 Reference — R13 host + R12.1 installer

> **R12.1 available — corrected installation reported working by the REDMAGIC 10S Pro owner.** Use the [corrected QCOW2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/Windows-GPU-R12.qcow2) for new installations. The certificate import error has been addressed without changing the signed driver. The unchanged R566 APK still embeds the old installer: do not export it for fresh installations. Full GPU tests remain pending.

## Downloads

- [APK R566 original](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk) · [APK checksum](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt)
- **[QCOW2 R12.1 corrigido / corrected offline disk](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/Windows-GPU-R12.qcow2)** — 7.6 MB. A copy is also attached to this release as Windows-GPU-R12.qcow2.
- [Setup.exe R12.1](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/DroidVM-GPU-Setup.exe) · [SHA-256 / full R12.1 files](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1)

Corrected QCOW2 SHA-256: 0bb941e6e8e900494a0448a287bb171e17009a426f9ea16b1d3f7e9ac28f1903.

The APK remains the exact original verified build. Its embedded old R12 disk is superseded. Use the external R12.1 disk instead; no APK reinstall required. The runtime tar.gz is a build input.

With VM off, attach corrected QCOW2 as secondary disk. Boot SimpleFB with VirtIO GPU disabled, open WINGPU_R12 in Windows and execute Setup.exe as administrator. Shut down Windows completely, enable compatible VirtIO GPU / Native Context DRM-KGSL, boot and verify. No Windows image included.

- [Installation guide / guia](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.md)
- [APK CI](https://github.com/K9T7/DroidVM/actions/runs/48192759768) · [R12.1 CI](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48379459210)
- [Credits](https://github.com/K9T7/DroidVM/blob/universal/docs/CREDITS.md)
