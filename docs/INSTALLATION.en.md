# Installation — R566 + R13 + R12.2

The only validated reference device is REDMAGIC 10S Pro (Adreno 830). Android ARM64 13+, root, supported Gunyah/kernel, and a legitimate Windows ARM64 guest are required. No Windows image is included.

1. Shut down the VM; back up its boot disk, UEFI and configuration. Stop the official DroidVM daemon before starting this fork. Do not uninstall the official app or run two daemons together.
2. Install the [tested R566 APK](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk) on Android. The package is cn.classfun.droidvr; development-signed.
3. Import an existing Windows ARM64 boot disk and compatible UEFI/configuration. For a new Windows installation, obtain [official ARM64 media](https://www.microsoft.com/software-download/windows11arm64) and follow the [upstream wiki](https://github.com/Droid-VM/DroidVM/wiki). A clean OS installation on this APK has not been revalidated. Never attach the same writable disk to two live VMs.
4. Create a gVisor bridge in Networks (unique name such as dvbr13, NAT and DHCP), start it and attach it while the VM is off.
5. For a fresh GPU install or upgrade from R12/R12.1, shut down the VM, temporarily select SimpleFB and disable VirtIO GPU. If 20.15.2.0 is already working, skip the upgrade.
6. Choose one method:
   - Online: download [R12.2 Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-vulkan-fix2-retry/DroidVM-GPU-Setup.exe) **inside Windows**, run as administrator.
   - Offline: download the [external R12.2 QCOW2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-vulkan-fix2-retry/Windows-GPU-R12.qcow2) on Android; import it in Disks and attach as a **secondary disk** while the VM is off. Boot SimpleFB, open This PC > WINGPU_R12, run DroidVM-GPU-Setup.exe as administrator.
7. Confirm installer success. Shut Windows down completely (do not restart). Enable VirtIO GPU and the compatible Native Context DRM/KGSL backend, then boot.
8. Run the PowerShell check below. Expected: Qualcomm Adreno 830, version 20.15.2.0, Status OK. DxDiag: WDDM 2.0, highest advertised FL 11_1, DDI 12.

```powershell
Get-CimInstance Win32_VideoController |
  Format-Table Name, DriverVersion, Status -AutoSize
```

**Important:** the unchanged APK contains an obsolete embedded R12 installer. Use the external R12.2 disk, not Graphics Center export. The runtime archive is a build input. Driver is test-signed, not WHQL.

Verify downloads: [APK checksum](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt), [R12.2 checksums](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-vulkan-fix2-retry/SHA256SUMS.txt). APK SHA-256: `62666974f5eb94cf0b2ff23d4bc140bc2e174f2c3b61e0fba700986bcb89cceb`; disk SHA-256: `0cd62be8d33d9cf3a918113dacd45fbc3bea15bae99e87d7927ccea1ab396552`.

If GPU fails, return to SimpleFB and inspect C:\ProgramData\DroidVM-GPU\install.log; restore your backup if needed. [R12.1 rollback package](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1) remains available, but running the older installer alone may not downgrade the active driver. If VM admission fails, remove the NIC temporarily and recreate the gVisor bridge. Do not restart Android to fix the guest driver, particularly with temporary root.

[Detailed Portuguese guide](INSTALLATION.md) · [GPU test evidence and limitations](GPU-VALIDATION.md).
