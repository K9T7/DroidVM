# Installation — R566 + host R13 + GPU R15.3 Unified

**Recommended version:** R15.3, driver 20.15.5.0. REDMAGIC 10S Pro (Adreno 830) is the reference device. Requires ARM64 Android 13+, root, compatible Gunyah/kernel and Windows 11 ARM64 with existing system Vulkan/OpenCL loaders. No Windows image is distributed.

1. Shut down the VM and back up the boot disk, UEFI and configuration. Stop the official daemon before running the fork. Do not reboot Android if root is temporary.
2. Install the [R566 APK](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk) (cn.classfun.droidvr, development-signed). Existing users need not reinstall.
3. Import an existing Windows ARM64 boot disk and compatible UEFI/configuration. For a new OS use [official ARM64 media](https://www.microsoft.com/software-download/windows11arm64) and the [upstream wiki](https://github.com/Droid-VM/DroidVM/wiki). Never share a writable disk between running VMs.
4. For internet create a unique gVisor bridge with NAT/DHCP, start it and attach while the VM is off.
5. For a fresh GPU install, shut down, select **SimpleFB**, attach the [R15.3 QCOW2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/Windows-GPU-R15.3-Unified.qcow2) as secondary disk. Boot Windows, open **WINGPU_R153**, run **DroidVM-GPU-Setup.exe** as administrator. Alternatively download the [EXE](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/DroidVM-GPU-Setup.exe). Offline installer; no earlier versions required.
6. After success fully shut down Windows, enable **VirtIO GPU / Native Context DRM-KGSL**, boot. Expected: Adreno 830, driver 20.15.5.0, Status OK.

**If 20.15.5.0 already works, do not reinstall:** R15.3 contains the same signed driver. Extract the [diagnostic ZIP](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/DroidVM-R15.3-Probes.zip) only. Preserve backups for upgrades from R13/R14.2; R15.3 upgrade and rollback remain untested. Do not use the obsolete APK-embedded R12 Graphics Center installer.

## Validate

With VirtIO GPU active, open the installed probes folder (Program Files\DroidVM-GPU-R151\probes) or extracted ZIP and run **Test-GPU.cmd** non-elevated. Native Windows PowerShell 5.1 or 7. Expect 15 PASS results and EXIT_CODE=0. Log at %TEMP%\DroidVM-R153.txt. [Evidence](https://github.com/K9T7/droidvm-gpu-build/blob/184e0c3ef6d6327d57a7b82df17b6123aea21026/docs/VALIDATION-R15.3.md).

## Recovery and limits

On failure, return to SimpleFB, inspect C:\ProgramData\DroidVM-GPU\install.log and restore backup if needed. Uninstall only in SimpleFB; rollback untested. If admission fails after network changes, remove the NIC temporarily and recreate the bridge. Test-signed, not WHQL; games, current D3D, full conformance and prolonged stability pending. R15.1 was installed in a clean VM; R15.3 probes validated its identical driver. Fresh installation of the R15.3 EXE still needs verification.

[GPU checksums](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/SHA256SUMS.txt) · [APK checksums](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt) · [Português](INSTALLATION.md) · [Validation](GPU-VALIDATION.md).
