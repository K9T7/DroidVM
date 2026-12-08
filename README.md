# DroidVM Universal — unofficial fork / fork não oficial

[English installation guide](docs/INSTALLATION.md) · [Guia de instalação em português](docs/INSTALLATION.pt-BR.md) · [Credits / Créditos](docs/CREDITS.md) · [Technical overview](docs/UNIVERSAL.md) · [APK builds](https://github.com/K9T7/DroidVM/actions?query=branch%3Auniversal)

**All credit for the original DroidVM belongs to [BigfootACA](https://github.com/BigfootACA), [Droid-VM](https://github.com/Droid-VM) and its contributors.** This is a downstream fork, not an official release or a new virtualization engine. The R12 UI fixes build on the work of [KhanhNguyen9872](https://github.com/KhanhNguyen9872), especially [Triton PR #1](https://github.com/Droid-VM/virtio-d3d11/pull/1) and [dxbc-spirv PR #109](https://github.com/doitsujin/dxbc-spirv/pull/109).

**O mérito pela criação do DroidVM é de BigfootACA e dos colaboradores originais.** Nosso trabalho se limita à integração, adaptação, diagnóstico, empacotamento e documentação.

## What this fork adds

- Graphics Center: local host detection and compatibility report.
- Verified R12 Windows ARM64 installer disk, exportable from the app.
- Separate APK identity, source-pinned builds and documentation.

## Quick start

1. Check Android/root/virtualization and GPU requirements; back up the Windows disk and VM configuration.
2. Download a successful Universal preview build. Stop the original app's VMs and daemon before using the fork.
3. Open Settings > Graphics Center and export a **new** auxiliary QCOW2.
4. Attach the auxiliary disk, temporarily disable VirtIO GPU, install R12 in Windows using SimpleFB, shut down and re-enable GPU.
5. Verify actual hardware rendering using the installation guide. Restore the backup if necessary.

**Preview status:** A830 R12 UI improvement was reported on one device; the modified APK and other GPUs are not yet validated. This APK does not automate guest installation or modify the Android kernel. Windows is not included. Non-Adreno GPUs are not supported by the R12 package.

Original project: [source](https://github.com/Droid-VM/DroidVM) · [official documentation](https://droid-vm.github.io/en/) · [official releases](https://github.com/Droid-VM/DroidVM/releases).

## Original DroidVM README (retained below for attribution)

---

# DroidVM

![DroidVM Logo](app/src/main/res/mipmap-xxxhdpi/ic_launcher.webp)

[简体中文](README.zh.md) | [English](README.md)

An Android virtual machine manager with support for multiple hypervisors, including Qualcomm Gunyah, MediaTek GenieZone, and Linux KVM.

Supported hypervisors:

- Qualcomm Gunyah (`/dev/gunyah`)
- MediaTek GenieZone (`/dev/gzvm`)
- Linux KVM (`/dev/kvm`)

Create and manage lightweight VMs directly on your device with near-native performance.

## Resources

- [Repository](https://github.com/Droid-VM/DroidVM)
- [Wiki](https://github.com/Droid-VM/DroidVM/wiki)
- [Releases](https://github.com/Droid-VM/DroidVM/releases)

## Features

- **Multiple VM backend support**: [crosvm](https://crosvm.dev/) and [QEMU](https://www.qemu.org/)
- **UEFI boot** for Linux or Windows
- **GPU acceleration**: VirGL, GfxStream, and 2D software rendering
- Built-in **VNC client** for graphical display access
- **External display casting**: cast VM display to an external screen (USB Type-C, Miracast, etc.) via Android Presentation API, with the phone acting as a touchpad controller
- **Terminal console** with full ANSI/xterm emulation (via [Termux terminal libraries](https://github.com/termux/termux-app))
- Create and edit disk images in multiple formats: **raw**, **qcow2**, and more
- Disk operations: **resize**, **convert**, **clone**, **optimize**, and **delete**
- **Disk/CD-ROM download** and **LXC image import** support
- **Virtual bridge networks** with NAT, DHCP, STP, and IPv4/IPv6 support
- **Shared directories** between host and guest via VirtFS (9p)
- **Windows support** with modified VirtIO drivers
- **Linux agent operations**: change password, etc.

## Requirements

- **Android 13** (API 33) or newer
- **Root access** (Magisk, KernelSU, APatch, or similar)
- A supported ARM64 device with hardware virtualization enabled by firmware and kernel:
  - Qualcomm: **Snapdragon 8 Gen 3** (SM8650) or newer SoC, **Snapdragon 8 Elite** (SM8750) recommended, with Gunyah enabled
  - MediaTek: **Dimensity 9000** or newer SoC with GenieZone enabled
  - Other ARM64 devices: booted with EL2 and Linux KVM enabled
- An available virtualization device node: `/dev/gunyah`, `/dev/gzvm`, or `/dev/kvm`

## Building

### Prerequisites

- [Android Studio](https://developer.android.com/studio), or the Android SDK command-line tools, with:
  - SDK Platform 37
  - SDK Build-Tools 34.0.0: its `aidl` generates droidvmd's Binder and audio services, and no other version can stand in. The Android Gradle Plugin installs only its own default Build-Tools, so install this one with the SDK Manager (`sdkmanager "build-tools;34.0.0"`).
  - NDK and CMake 3.22.1 (the Android Gradle Plugin can install both on demand)
- JDK 17 or newer (CI uses JDK 21)
- [Node.js](https://nodejs.org/) 24 with npm 10 or newer, to build the WebUI that the APK embeds. The build runs `npm ci --engine-strict`, which rejects every other Node major version; `webui/.node-version` names the expected one.
- Python 3.9 or newer, to download and verify the pinned libwebsockets source

Gradle runs `node`, `npm` and `python3` (`npm.cmd` and `python` on Windows) from `PATH`. To use others, set the Gradle properties `webuiNode`, `webuiNpm` and `webuiPython`, for example `-PwebuiNode=/opt/node-24/bin/node`. The first build needs network access for the npm packages and the libwebsockets source.

The JVM unit tests need none of the native or WebUI tools:

```bash
./gradlew :app:testDebugUnitTest
```

### Steps

```bash
git clone https://github.com/Droid-VM/DroidVM.git
cd DroidVM
git submodule update --init --recursive
./gradlew assembleRelease
```

The built APK will be located at `app/build/outputs/apk/release/`.

## License

This project is licensed under the **GNU General Public License v3.0**. See [LICENSE.txt](LICENSE.txt) for details.
