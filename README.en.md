<h1 align="center">DroidVM Universal</h1>
<p align="center"><strong>Windows ARM64 on Android, with hardware graphics acceleration</strong></p>
<p align="center"><a href="README.md">Português</a> · English · <a href="README.zh.md">简体中文</a></p>
<p align="center"><img alt="Android 13+" src="https://img.shields.io/badge/Android-13%2B-3DDC84?style=flat-square"> <img alt="Windows ARM64" src="https://img.shields.io/badge/Windows-ARM64-0078D4?style=flat-square"> <img alt="Adreno 830" src="https://img.shields.io/badge/GPU-Adreno%20830-CC3333?style=flat-square"> <img alt="Validated reference" src="https://img.shields.io/badge/Status-15%2F15%20Validated-2E8B57?style=flat-square"></p>

An unofficial [DroidVM](https://github.com/Droid-VM/DroidVM) fork focused on graphics integration for Windows ARM64 virtual machines. The reference build was tested on **REDMAGIC 10S Pro**, with Adreno 830, Gunyah and Crosvm.

<p align="center"><img src="docs/media/2026-12-09/vulkan-cube-adreno830.webp" alt="Vulkan Cube rendered on Adreno 830 inside Windows 11 ARM64 on REDMAGIC 10S Pro" width="760"></p>
<p align="center"><sub>Real R12.2 Vulkan demonstration · <a href="docs/media/2026-12-09/vulkan-cube-demo.mp4">Watch video</a> · <a href="docs/GPU-VALIDATION.md#media-evidence">Full gallery</a></sub></p>

## Download

**Stable reference build for the tested device — R566 + GPU R15.3 Unified**  
Windows driver **20.15.5.0** · Validated 2026-12-11

| Step | File |
| :--- | :--- |
| 1. Install the Android app | **[Download APK R566](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk)** |
| 2. Install the driver inside Windows | **[Download GPU R15.3 Unified (.qcow2)](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/Windows-GPU-R15.3-Unified.qcow2)** |

If Windows has internet access, use [Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/DroidVM-GPU-Setup.exe) instead of the QCOW2. Both install the same offline driver without previous versions or repair scripts. If 20.15.5.0 already works, do not reinstall.

[GPU release files](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r15.3-unified-validation) · [APK](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt) and [QCOW2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/SHA256SUMS.txt) checksums

> The APK still embeds the old R12 installer. **Use the external driver above**, not the Graphics Center export. Existing R566 users do not need to reinstall the APK.

## Installation

**Requirements:** ARM64 Android 13+, root, supported hardware virtualization/kernel, and Windows 11 ARM64. No Windows image is included.

1. Shut down the VM and back up its boot disk, UEFI and configuration. Stop the official daemon before running the fork.
2. Install the APK, import your Windows disk and configure the VM. For internet, create a uniquely named gVisor bridge with NAT and DHCP.
3. With the VM off, select **SimpleFB** and attach the GPU QCOW2 as a secondary disk.
4. Boot Windows, open **WINGPU_R153** and run **DroidVM-GPU-Setup.exe** as administrator.
5. Fully shut down Windows. Enable **VirtIO GPU / Native Context DRM-KGSL**, then boot again.

**[Full installation guide →](docs/INSTALLATION.en.md)** — Windows setup, upgrade, tests and recovery. Earlier versions are archived; use R15.3 for fresh installs.

## What works

| Feature | Evidence |
| :--- | :--- |
| Windows 11 ARM64 and internet | Confirmed on the reference device |
| Vulkan 1.4.358 | ✅ ARM64, x64, x86 — system discovery, 256/256 |
| OpenCL | ✅ ARM64, x64, x86 — compute 256/256 |
| Desktop OpenGL (WGL) | ✅ ARM64, x64, x86 — Zink/Turnip |
| OpenGL ES 1.1 and 2 / EGL 1.4 | ✅ ARM64, x64, x86 — draw, readback, swap; ES 3.2 reported |
| Direct3D 11 / Direct2D | ✅ R12.1 pixel tests; current retest pending |
| Direct3D 12 | ⚠️ R12.2 FL 11_0/11_1 device creation; rendering pending |
| Games, sustained performance and other GPUs | Under investigation |

R15.3 passed **15/15 tests**, all exit code zero, on two separate VMs on the same device: first on the identical R15.1 driver, then after a fresh R15.3 installation. Test-signed, not WHQL; rollback, prolonged stability and full API conformance remain unverified. Older versions are superseded for normal use, retained for history and reproducibility.

[GPU validation and performance](docs/GPU-VALIDATION.md) · [R15.3 validation](https://github.com/K9T7/droidvm-gpu-build/blob/e9c7ff44e96f1df8cd005ae6750a4aa8e45bc7c1/docs/VALIDATION-R15.3.md)

## Documentation and development

| | |
| :--- | :--- |
| 📖 [Documentation hub](docs/README.md) | Guides, diagnostics, gallery and roadmap |
| 🧩 [Graphics driver](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r15.3-unified-validation) | R15.3 Unified package and source |
| 🔧 [Technical reference](docs/REFERENCE-R566.md) | Builds, hashes and exact revisions |
| 📝 [Changelog](CHANGELOG.md) | Development history |
| 🐞 [Issues](https://github.com/K9T7/DroidVM/issues) | Report a problem |

---

Independent fork building on the work of the [original DroidVM](https://github.com/Droid-VM/DroidVM) developers and crosvm, Mesa, VirtIO and clvk communities. [Full credits](docs/CREDITS.md) · [GPL-3.0-or-later](LICENSE.txt) · [Licensing](LICENSING.md).
