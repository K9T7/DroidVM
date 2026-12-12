# Installation — R566 + host R13 + GPU R16.2 Unified

**Recommended version:** R16.2, driver 20.16.2.0. REDMAGIC 10S Pro (Adreno 830) is the reference device. Requires ARM64 Android 13+, root, compatible Gunyah/kernel and Windows 11 ARM64 with existing system Vulkan/OpenCL loaders. No Windows image is distributed.

1. Shut down the VM and back up the boot disk, UEFI and configuration. Stop the official daemon before running the fork. Do not reboot Android if root is temporary.
2. Install the [R566 APK](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk) (cn.classfun.droidvr, development-signed). Existing users need not reinstall.
3. Import an existing Windows ARM64 boot disk and compatible UEFI/configuration. For a new OS use [official ARM64 media](https://www.microsoft.com/software-download/windows11arm64) and the [upstream wiki](https://github.com/Droid-VM/DroidVM/wiki). Never share a writable disk between running VMs.
4. For internet create a unique gVisor bridge with NAT/DHCP, start it and attach while the VM is off.
5. For a fresh GPU install, shut down, select **SimpleFB**, attach the [R16.2 QCOW2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r16.2-d3d-experimental/Windows-GPU-R16.2-Experimental.qcow2) as secondary disk. Boot Windows, open **WINGPU_R162**, run **DroidVM-GPU-Setup.exe** as administrator. Alternatively download the [EXE](https://github.com/K9T7/droidvm-gpu-build/releases/download/r16.2-d3d-experimental/DroidVM-GPU-Setup.exe). Offline installer; no earlier versions required.
6. After success fully shut down Windows, enable **VirtIO GPU / Native Context DRM-KGSL**, boot. Expected: Adreno 830, driver 20.16.2.0, Status OK.

**If 20.16.2.0 already works, do not reinstall.** Use the installed probes. R16.2 requires a guest without a prior VirtIO GPU package; direct upgrades are blocked. Preserve the old VM and backup. Do not use the obsolete APK-embedded R12 Graphics Center installer.

## Validate

With VirtIO GPU active, open the installed probes folder (Program Files\DroidVM-GPU-R162\probes) and run **Test-Direct3D.ps1** and **Test-Unified.ps1** in native ARM64 PowerShell, non-elevated, with an appropriate session execution policy. Expect 27 PASS results, EXIT_CODE=0. Logs: %TEMP%\DroidVM-R162-Direct3D.txt and %TEMP%\DroidVM-R162-Regression.txt. [Evidence](https://github.com/K9T7/droidvm-gpu-build/blob/gpu-3d-build/docs/VALIDATION-R16.2.md).

## Recovery and limits

On failure, return to SimpleFB, inspect C:\ProgramData\DroidVM-GPU\install.log and restore backup if needed. Uninstall only in SimpleFB; rollback untested. If admission fails after network changes, remove the NIC temporarily and recreate the bridge. Test-signed, not WHQL; games, full conformance and prolonged stability pending. The reported fresh R16.2 installation passed all 27 tests.

[GPU checksums](https://github.com/K9T7/droidvm-gpu-build/releases/download/r16.2-d3d-experimental/SHA256SUMS.txt) · [APK checksums](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt) · [Português](INSTALLATION.md) · [Validation](GPU-VALIDATION.md).
