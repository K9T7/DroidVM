# R566 Reference — R13 host + R12 guest

> **R12 installation warning:** the original Setup.exe can stop with Import-Certificate E_ACCESSDENIED before staging the driver on a clean guest. Do not use the old installer (including the APK's bundled QCOW2) for new installations. The R12.1 hotfix is [building and being checked](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48379459210); use the [R12.1 release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1) once published. No APK reinstall needed. Actual ARM64 installation and GPU rendering remain unverified.


Download **DroidVM-R566-R13-reference.apk** and verify it with **SHA256SUMS.txt**. It is the exact artifact from [CI run 48192759768](https://github.com/K9T7/DroidVM/actions/runs/48192759768), not a rebuild.

- Reference REDMAGIC 10S Pro: VM start and internet via gVisor confirmed by the owner.
- GPU diagnostics on this APK remain pending.
- **[Windows-GPU-R12.qcow2](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/Windows-GPU-R12.qcow2)**: ready-to-attach offline auxiliary installer disk, extracted from the verified APK. [SHA-256](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/Windows-GPU-R12.sha256). Attach as a secondary disk while the VM is off; in Windows open WINGPU_R12 and run DroidVM-GPU-Setup.exe as administrator. See the installation guide before enabling VirtIO GPU.
- The runtime tar.gz is a build input and must be preserved. It is not an installer.
- Stop the official daemon before starting the fork. No Windows image is included.
- [Installation and network workaround](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.md)
- [R12 Windows driver](https://github.com/K9T7/droidvm-gpu-build/releases/tag/wingpu-a830-48029114197)
- [Upstream credits](https://github.com/K9T7/DroidVM/blob/universal/docs/CREDITS.md)
