# Installation and verification (English)

**New v0.2 users:** [R13 quick start](R13.md) — integrated APK candidate, no Termux. This detailed v0.1/R12 guide remains valid for guest installation.

> Experimental downstream fork. Read [credits](CREDITS.md) and [technical limitations](UNIVERSAL.md) first. Do not replace a working VM merely to test the preview.

## Windows hardware graphics acceleration — R12 milestone

**Hardware-accelerated Direct3D is enabled in the reference DroidVM Windows 11 ARM64 environment on REDMAGIC 10S Pro / Adreno 830.** After installing R12, the device owner reported that the previous Windows desktop/UI corruption appeared resolved. This is the main reason for this fork: make the existing upstream GPU acceleration path more usable, rather than simply enable a GPU label.

The December 8, 2026 DxDiag report recorded the loaded VirtIO hardware GPU (PCI 1AF4:1050), driver 20.15.1.9, WDDM 2.0 and enabled DirectDraw/Direct3D/AGP. The earlier hardware pixel diagnostic had already passed basic D3D11 drawing, but failed Direct2D blending before R12. R12 integrates the upstream-proposed shader and capability fixes that target those failures. The full post-R12 pixel test and physical GPU counters are still pending; DxDiag alone does not prove actual rendering, Direct3D 12 feature completeness or video decode acceleration. The modified APK and other GPU models still need device testing.

## 1. Requirements

- Android 13 or later, an ARM64 phone, root access, and a firmware/kernel that exposes a usable virtualization backend. The original app supports Gunyah, GenieZone and KVM; a visible device node does not establish that the backend is usable. Consult [upstream installation instructions](https://droid-vm.github.io/en/guide/installation).
- For this guest graphics package, a Qualcomm Adreno GPU and a working DroidVM DRM-to-KGSL native context are required. The R12 package is A830-oriented: other Adreno devices are experimental, and Mali/Xclipse are not supported by this driver. The original app may support other virtualization configurations independently.
- An existing bootable Windows 11 ARM64 VM or legitimate Windows ARM64 installation media. Obtain Windows from Microsoft; the APK does not contain Windows.
- Enough free storage for a copy of your VM disk, the APK and the auxiliary disk; RAM must accommodate both Android and the guest. The A830 reference test used 4 GiB guest RAM, not a universal recommended value.

## 2. Protect the working setup

1. Shut down Windows fully (not suspend or saved state). Stop all VMs and the original DroidVM daemon via its Settings page.
2. Export the original configuration, and copy the Windows QCOW2 and any UEFI variable files to safe storage with the VM stopped. Make sure the backup is independently readable. Record the current driver and GPU settings.
3. Keep the original app installed. The new package ID is cn.classfun.droidvu; if the earlier development build was installed, stop its daemon and back up its data before switching. The preview uses a different package ID but root daemon isolation is unverified; never run the original and the fork at the same time. Do not load unfamiliar kernel modules or copy host libraries across versions. A backup is essential, not optional for a valuable VM.

## 3. Install the preview

1. Download the [APK](https://github.com/K9T7/DroidVM/releases/download/v0.1/DroidVM-Universal-v0.1.apk) and [SHA256SUMS.txt](https://github.com/K9T7/DroidVM/releases/download/v0.1/SHA256SUMS.txt) from the [published v0.1 release](https://github.com/K9T7/DroidVM/releases/tag/v0.1). If keeping the original app, skip APK installation and use the [R12 auxiliary QCOW2](https://github.com/K9T7/DroidVM/releases/download/v0.1/Windows-GPU-R12.qcow2) instead.
2. Extract the ZIP if using the CI artifact, and verify the APK SHA-256 against SHA256SUMS.txt (for example, use `sha256sum DroidVM-Universal-v0.1.apk` in Termux). Install only the verified APK. This preview is debug-signed; updates between builds may have different signing keys. Do not uninstall a working app to bypass a signature mismatch.
3. Launch DroidVM Universal, complete the normal upstream setup, and grant root only if you trust the build. If setup fails, stop here and use the upstream app.
4. Open Settings > Graphics Center. Review GLES renderer, SoC, ARM64, Vulkan support, RAM and device-node visibility. Export is enabled only when an ARM64/Adreno renderer and the bundled disk are detected. This is a preliminary check, not a guarantee that the Windows driver will work.

## 4. Prepare and attach the R12 disk

1. In Graphics Center tap Export Windows GPU R12 disk. Choose a **new** filename in Downloads (Windows-GPU-R12.qcow2). The app checks the bundled image hash before copying. Wait for the completion message; do not use a partial file.
2. In DroidVM's disk manager, import this file. In the Windows VM configuration attach it as an additional writable disk, not as the boot disk. Preserve the existing Windows disk and firmware configuration.
3. With the VM off, keep SimpleFB enabled, temporarily disable VirtIO GPU, and use the upstream display method that already boots your VM.
4. Boot Windows. In elevated PowerShell check the auxiliary drive:
   ```powershell
   $v = Get-Volume -FileSystemLabel WINGPU_R12
   Get-ChildItem "$($v.DriveLetter):\"
   Start-Process "$($v.DriveLetter):\DroidVM-GPU-Setup.exe" -Verb RunAs
   ```
   Review the installer and log. The package uses test signing, not WHQL certification. If Windows rejects the signature, stop and review the error; do not disable unrelated security settings.
5. Complete installation and shut down Windows fully. With the VM off re-enable VirtIO GPU. For the A830 reference environment, use VirGL with Native Context DRM to KGSL, VNC CPU Copy, GPU Blit Provider off, SimpleFB on, 4 GiB guest RAM and a 64 MiB DRM2KGSL pool. Labels vary by upstream version and these settings are not a guarantee on other devices. Remove only the auxiliary disk if desired. Boot again.

## 5. Confirm actual acceleration

- Run `dxdiag` in Windows, check Display: VirtIO adapter, hardware GPU attributes and enabled Direct3D. A name or enabled flag is not sufficient to prove physical GPU rendering. The reported dedicated memory is virtual. R12 caps the D3D11 capability path to FL 11_0; DxDiag can report an aggregate 11_1 because other APIs also expose features. Do not infer D3D11 feature level from that list alone.
- Open `edge://gpu` in Edge and check the renderer and hardware accelerated compositing/WebGL. Software renderer/WARP is not a successful GPU test. Video decode and D3D12 require separate tests.
- Use the [ARM64 pixel test build](https://github.com/K9T7/droidvm-gpu-build/actions/runs/47952464366) (artifact A830-GPU-Test) if available. Copy the executable into the guest via an existing supported disk/share method. Run from PowerShell:
   ```powershell
   .\A830-GPU-Test.exe
   ```
   Verify the HARDWARE section uses the VirtIO adapter (vendor 1af4, device 1050), and CLEAR, D3D11_DRAW, D2D_BLEND, SHARED_OPEN and SHARED_RETURN pass. A WARP-only pass does not count. Test Start, taskbar, Settings, Notepad, cold boot and restart.
- Existing A830 test result: R12 UI corruption reportedly disappeared and DxDiag reported enabled Direct3D and a loaded hardware adapter. Full R12 pixel-test result and physical GPU counters are not yet independently validated. No claim of universal compatibility or measured performance.

## 6. Recovery and reporting

If Windows shows a black screen, shut down the guest, disable VirtIO GPU and boot SimpleFB. Restore the known-good driver or the offline backup of the Windows disk/configuration. Avoid forcing deletion of a live driver. Do not boot two VMs on the same writable image. If the fork daemon fails, stop it before launching the original app.

For a reproducible report include phone model, SoC/GPU, Android/kernel version, virtualization backend, app commit and driver run, VM RAM/settings, DxDiag, pixel-test results, and logs (if enabled, C:\ProgramData\DroidVM-GPU\dxvk\umd.log and mesa.log; install.log under C:\ProgramData\DroidVM-GPU). Remove personal paths, identifiers and secrets. Use the [fork issue tracker](https://github.com/K9T7/DroidVM/issues) for fork-specific changes and the [upstream issue tracker](https://github.com/Droid-VM/DroidVM/issues) for reproducible upstream defects.

## 7. Build from source

See [the original requirements](https://github.com/Droid-VM/DroidVM#building). On a Linux build host with Android SDK 37, build-tools 34.0.0 and 36.0.0, JDK 21, NDK, CMake 3.22.1, Node 24, Python 3, qemu-utils, dosfstools, mtools, curl and git:
```bash
git clone -b universal --recurse-submodules https://github.com/K9T7/DroidVM.git
cd DroidVM
bash scripts/universal/prepare-r12.sh
./gradlew :app:assembleDebug
```
APK: app/build/outputs/apk/debug/app-debug.apk. The preparation script verifies the R12 source tag, checks the installer against its published checksum, constructs an MBR/FAT32 disk and verifies QCOW2 integrity. CI additionally checks APK signature, package ID and embedded disk hash. The initial preview retains the upstream native host runtime; no custom Android R5 host library is installed by the APK.
