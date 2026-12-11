# Installation — R566 + R13 host + R13 Unified GPU

The only validated reference device is REDMAGIC 10S Pro (Adreno 830). Android ARM64 13+, root, supported Gunyah/kernel, and a legitimate Windows ARM64 guest are required. No Windows image is included.

1. Shut down the VM; back up its boot disk, UEFI and configuration. Stop the official DroidVM daemon before starting this fork. Do not uninstall the official app or run two daemons together.
2. Install the [tested R566 APK](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk) on Android. The package is cn.classfun.droidvr; development-signed.
3. Import an existing Windows ARM64 boot disk and compatible UEFI/configuration. For a new Windows installation, obtain [official ARM64 media](https://www.microsoft.com/software-download/windows11arm64) and follow the [upstream wiki](https://github.com/Droid-VM/DroidVM/wiki). A clean OS installation on this APK has not been revalidated. Never attach the same writable disk to two live VMs.
4. Create a gVisor bridge in Networks (unique name such as dvbr13, NAT and DHCP), start it and attach it while the VM is off.
5. For a fresh GPU install or upgrade from R12/R12.1/R12.2, shut down the VM, temporarily select SimpleFB and disable VirtIO GPU. If 20.15.3.0 is already working, skip the upgrade.
6. Choose one method. No separate R13.1 needed; roll back any permanently installed R13.1 sidecar first:
   - Online: download [R13 Unified Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/DroidVM-GPU-Setup.exe) **inside Windows**, run as administrator.
   - Offline: download the [external R13 Unified QCOW2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/Windows-GPU-R13-Unified.qcow2) on Android; import it in Disks and attach as a **secondary disk** while the VM is off. Boot SimpleFB, open This PC > WINGPU_R13, run DroidVM-GPU-Setup.exe as administrator.
7. Confirm installer success. Shut Windows down completely (do not restart). Enable VirtIO GPU and the compatible Native Context DRM/KGSL backend, then boot.
8. Run the PowerShell check below. Expected: Qualcomm Adreno 830, version 20.15.3.0, Status OK. Earlier R12.2 DxDiag: WDDM 2.0, highest FL 11_1, DDI 12; recheck on R13.

```powershell
Get-CimInstance Win32_VideoController |
  Format-Table Name, DriverVersion, Status -AutoSize
```

**Important:** the unchanged APK contains an obsolete embedded R12 installer. Use the external R13 Unified disk, not Graphics Center export. The runtime archive is a build input. Driver is test-signed, not WHQL.

Verify downloads: [APK checksum](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt), [R13 Unified checksums](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/SHA256SUMS.txt). APK SHA-256: `62666974f5eb94cf0b2ff23d4bc140bc2e174f2c3b61e0fba700986bcb89cceb`; disk SHA-256: `3343ea663507e209944be0faab36af48a186720ed2a4eceaf30d8da9a314df3f`.

## Validate installed APIs

In normal native ARM64 PowerShell 7, with VirtIO GPU active:

~~~powershell
cd "$env:ProgramFiles\DroidVM-GPU-R13\probes"
foreach ($t in 'OpenCL','OpenGL','GLES1','GLES2') {
    pwsh -NoProfile -File .\Test-Unified.ps1 -Test $t
}
~~~

Expect `SYSTEM_OPENCL_REGISTERED_PASS`, `OPENCL_GPU_COMPUTE_PASS 256/256 values`, `SYSTEM_OPENGL_WGL_PASS`, GLES1/GLES2 PASS and `EXIT_CODE=0` per test. ES 3.2 reported, not full conformance. No auxiliary test disk needed. [Evidence](https://github.com/K9T7/droidvm-gpu-build/blob/gpu-3d-build/docs/VALIDATION-R13.md).

Copy a concise summary:

~~~powershell
& {
    Get-CimInstance Win32_VideoController |
        Format-List Name,DriverVersion,Status | Out-String
    foreach ($t in 'OpenCL','OpenGL','GLES1','GLES2') {
        "========== $t =========="
        Get-Content "$env:TEMP\DroidVM-R13-$t.txt" |
            Select-String 'PASS|FAIL|EXIT_CODE|GL_RENDERER|GL_VERSION|GPU=|RGBA='
    }
} | Out-String -Width 300 | Set-Clipboard
~~~

## Recovery

If GPU fails, return to SimpleFB and inspect C:\ProgramData\DroidVM-GPU\install.log; restore your backup if needed. Uninstall only R13 Unified from Apps while in SimpleFB (rollback path not yet device-tested). [R12.2 rollback package](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-vulkan-fix2-retry) remains available; the older installer alone may not downgrade the active driver. If VM admission fails, remove the NIC temporarily and recreate the gVisor bridge. Do not restart Android to fix the guest driver, particularly with temporary root.

[Detailed Portuguese guide](INSTALLATION.md) · [GPU test evidence and limitations](GPU-VALIDATION.md).
