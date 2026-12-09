# DroidVM Universal | R566 + R13

> **R12 installation warning:** the original Setup.exe can stop with Import-Certificate E_ACCESSDENIED before staging the driver on a clean guest. Do not use the old installer (including the APK's bundled QCOW2) for new installations. The R12.1 hotfix is [building and being checked](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48379459210); use the [R12.1 release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1) once published. No APK reinstall needed. Actual ARM64 installation and GPU rendering remain unverified.


Unofficial Android VM manager fork with experimental Windows ARM64 Adreno 830 graphics integration.

[Português (Brasil)](README.md) | [Upstream DroidVM](https://github.com/Droid-VM/DroidVM) | [Credits](docs/CREDITS.md)

## Recommended build

- [Direct APK download](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk)
- [Verified R566/R13 APK artifact (ZIP)](https://github.com/K9T7/DroidVM/actions/runs/48192759768/artifacts/16233021216)
- [Release files](https://github.com/K9T7/DroidVM/releases/tag/r566-reference-runtime): select only `DroidVM-R566-R13-reference.apk` with `SHA256SUMS.txt`; the runtime archive is a build input.
- [R12 offline auxiliary disk (QCOW2)](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1) · [SHA-256](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1)
- [Latest R12 Windows guest driver](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1)
- [ARM64 pixel test](https://github.com/K9T7/droidvm-gpu-build/actions/runs/47952464366/artifacts/16119358718)

Based on official 0.0.6.r566.g54005d71 with the reference device's R13 host binaries and wrapper, and the R12 guest disk. Package `cn.classfun.droidvr`. The owner of a REDMAGIC 10S Pro confirmed VM boot and internet via a newly created gVisor bridge. Full GPU diagnostic results for this APK remain pending. No other devices are validated.

## Quick start

Back up the VM and shut it down. Stop the official daemon before running the fork. Install the R566 APK, complete setup, and create a gVisor bridge using a unique bridge name (e.g. dvbr13), NAT and DHCP. Start the network before attaching it to the VM. If start admission fails, test without a NIC and recreate the network separately. Never attach the same writable boot disk to two live VMs.

An existing R12 guest does not require reinstalling its driver. For a new driver installation, temporarily disable VirtIO GPU and boot SimpleFB. If the guest has internet, open its Windows browser and download [Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1); run it as administrator. Otherwise, download [Windows-GPU-R12.qcow2](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1) on Android, from the hotfix release once published. Import the exported Windows-GPU-R12.qcow2 into Disks and attach it as a secondary disk while the VM is off. In Windows open This PC > WINGPU_R12, then run Setup.exe as administrator. Shut down Windows, re-enable VirtIO GPU and the compatible Native Context DRM/KGSL backend. See [installation and recovery](docs/INSTALLATION.md#windows-r12).

Android 13+ ARM64, root and supported hardware virtualization required. Windows is not included. Development signing is not compatible with official app updates.

[Technical reference](docs/REFERENCE-R566.md) | [Changelog](CHANGELOG.md) | [Build workflow](.github/workflows/build.yml) | [Issues](https://github.com/K9T7/DroidVM/issues)

Original copyright and licenses preserved. [GPL license](LICENSE.txt), [licensing details](LICENSING.md), [upstream credits](docs/CREDITS.md).
