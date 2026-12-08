# Validation and reproducible evidence

This page records the reference environment, not a universal compatibility claim. The modified Android APK has passed CI, but device testing remains pending. No screenshots or benchmark numbers are fabricated.

## Reference Windows guest — 8 December 2026

Device: REDMAGIC 10S Pro / Adreno 830; existing DroidVM environment, Gunyah VM, approximately 4 GiB guest RAM. The owner reported apparent resolution of Windows UI artifacts after installing R12. The following is an anonymized selection of the actual DxDiag report; machine names, UUIDs, driver-store paths and unique identifiers are deliberately omitted.

```text
Card name: Qualcomm Adreno 830 (DroidVM, unofficial build)
Manufacturer: anonymix007 / DroidVM (unofficial build)
Device Problem Code: No Problem
Current Mode: 2688 x 1216 (32 bit) (60Hz)
Driver Version: 20.15.1.9
DDI Version: 12
Adapter Attributes: HARDWARE_TYPE_GPU,D3D11_GRAPHICS,D3D12_GRAPHICS,D3D12_CORE_COMPUTE,D3D12_GENERIC_ML
Feature Levels: 11_1,11_0,10_1,10_0,9_3,9_2,9_1,1_0_CORE
Driver Model: WDDM 2.0
WHQL Logo'd: No
Vendor ID: 0x1AF4
Device ID: 0x1050
Video Accel: Unknown
DDraw Status: Enabled
D3D Status: Enabled
AGP Status: Enabled
```

DxDiag reports a virtual adapter and advertised capabilities, not physical GPU utilization. The aggregate feature-level list is not a direct measurement of D3D11 caps. Hardware video decode is unknown. The earlier basic D3D11 pixel test passed before R12, while Direct2D blending failed; the full post-R12 pixel test is pending. No performance improvement in FPS has been measured here.

## Build verification

- [R12 driver build](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48029114197): success.
- [Android v0.1 build](https://github.com/K9T7/DroidVM/actions/runs/48076157750): APK compilation, signature/identity verification, bundled disk checksum and JVM unit tests passed.
- [Publication](https://github.com/K9T7/DroidVM/actions/runs/48093699334): success; [release assets](https://github.com/K9T7/DroidVM/releases/tag/v0.1).
- APK signing is development-only; Windows driver is test-signed and not WHQL certified.

## How to contribute actual evidence

Use the [installation guide](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.md). Record the app/driver revision, GPU, Android/kernel, hypervisor, guest RAM and display/backend settings. Run DxDiag and the hardware pixel test, then test the desktop UI and cold reboot. Record hardware and WARP separately, and collect the original logs. For performance comparisons keep the same VM resolution, power mode, workload and duration. Screenshots should show only the relevant window; remove device identifiers, accounts, paths, notifications and unrelated personal data. Do not upload complete private logs.

For a reproducible report include results in the compatibility or bug report template. Until Issues are enabled, use a local copy of the template rather than filing fork-specific bugs upstream.
