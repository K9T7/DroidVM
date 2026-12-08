# DroidVM Universal — v0.2 R13

[R13 quick start](R13.md). The v0.2 candidate integrates R13 CrosVM, R3 gfxstream/vnc and R5 renderer at build time; normal setup extracts the host. The v0.1 details below describe the previous release. Full candidate device validation remains pending.

Unofficial fork of [Droid-VM/DroidVM](https://github.com/Droid-VM/DroidVM), based on 5412389651e3077bbac2614c1f8ab269d2d97c4a.
The goal is portable Windows ARM64 graphics acceleration, not a claim of support for every device.

**This is solely an unofficial downstream fork.** See [full credits](CREDITS.md), [English installation and verification](INSTALLATION.md), and [Portuguese installation and verification](INSTALLATION.pt-BR.md). Original authorship belongs to BigfootACA, Droid-VM and its contributors; the decisive UI fixes were submitted by KhanhNguyen9872.

## Windows hardware graphics acceleration — R12 milestone

**Hardware-accelerated Direct3D is enabled in the reference DroidVM Windows 11 ARM64 environment on REDMAGIC 10S Pro / Adreno 830.** After installing R12, the device owner reported that the previous Windows desktop/UI corruption appeared resolved. This is the main reason for this fork: make the existing upstream GPU acceleration path more usable, rather than simply enable a GPU label.

The December 8, 2026 DxDiag report recorded the loaded VirtIO hardware GPU (PCI 1AF4:1050), driver 20.15.1.9, WDDM 2.0 and enabled DirectDraw/Direct3D/AGP. The earlier hardware pixel diagnostic had already passed basic D3D11 drawing, but failed Direct2D blending before R12. R12 integrates the upstream-proposed shader and capability fixes that target those failures. The full post-R12 pixel test and physical GPU counters are still pending; DxDiag alone does not prove actual rendering, Direct3D 12 feature completeness or video decode acceleration. The modified APK and other GPU models still need device testing.

## Active repositories
- [Application: universal](https://github.com/K9T7/DroidVM/tree/universal): Android UI, versioned driver packaging and CI.
- [Guest driver: stable/r12](https://github.com/K9T7/droidvm-gpu-build/tree/stable/r12): exact R12 code, source commit 63df36a26dd114ee37f5b210edb3edc2a3e2cd5f.
- [Guest release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/wingpu-a830-48029114197): original successful build.
- [Host integration history](https://github.com/K9T7/droidvm-meta-repo/tree/windows-gpu-fix): archived work, including R5 VA slice experiment; not automatically installed by this preview.
- [CrosVM fork](https://github.com/K9T7/crosvm): retained for host research.

Older R1–R11 experimental branches and artifacts are deliberately excluded from the app pipeline. They remain in Git history for attribution, reproducibility and rollback. R12 includes earlier changes required to reproduce the successful build; do not remove them without regression tests. No force-push or deletion was performed.

## Implemented in this preview
* New app identity cn.classfun.droidvu; Settings > Graphics Center.
* Local GLES renderer, SoC, ABI, memory, Vulkan feature and visible device-node report. No privileged writes.
* Bundles a QCOW2 created from the exact signed R12 Windows installer. CI checks the source tag and the publisher checksum, then validates the disk with qemu-img check/compare. APK and embedded disk have SHA256 checks.
* Export using Android Storage Access Framework. No Termux required to prepare the installer disk.
* Original app updater disabled to prevent replacement by upstream builds.
* Upstream native runtime and pinned submodules retained. No custom kernel module or host R5 library is installed automatically.
* Debug-signed development APK, not production-signed. Package identity differs from upstream but daemon isolation is not yet device-tested: never run both apps/daemons together. Back up VM configuration and disks first.

## Compatibility matrix
| Device | Current status |
|---|---|
| Redmagic 10S Pro / Adreno 830 | R12 guest visual improvement reported; this APK has not been tested on device |
| Other Adreno 7xx / 8xx | Experimental; upstream related fixes tested on 750 and 829, our complete package not validated |
| Mali / Xclipse / non-Adreno | R12 Turnip driver not supported |
| Gunyah / KVM / GenieZone | Existing upstream capabilities; device visibility is not successful VM startup |

R12 caps D3D11 FL at 11_0, does not advertise unsupported ROV/min-precision caps, normalizes min10float, fixes integer IA and layout lifetime, clears caches. D3D12 implementation preserved; D3D12 and video decode are not certified by this preview. Driver is test-signed, not WHQL.

Upstream credit: [Triton PR #1](https://github.com/Droid-VM/virtio-d3d11/pull/1), [DXBC-SPIRV PR #109](https://github.com/doitsujin/dxbc-spirv/pull/109), [guest packaging PR #1](https://github.com/Gl1ch5/droidvm-win11-gpu-driver/pull/1). Preserve all upstream licenses and notices. Exact source and build scripts linked above.

## Build and validate
Run `bash scripts/universal/prepare-r12.sh`, then `./gradlew :app:assembleDebug` with upstream toolchain. CI performs those steps and uploads the APK and checksum.
1. Test on a spare device or backed-up VM, stop original DroidVM daemon.
2. Settings > Graphics Center, verify renderer; export auxiliary disk.
3. Import disk with existing disk controls, shut down guest before changes, disable VirtIO GPU temporarily, install using SimpleFB, reboot with VirtIO GPU.
4. Run A830-GPU-Test (CLEAR, D3D11_DRAW, D2D_BLEND, shared tests), check actual adapter/logs, compare UI. Verify cold boot/reboot and rollback.
5. Only after runtime tests: promote to stable release with persistent signing credentials.

## Roadmap
- P0: Verify APK build, launch, host detection and safe VM import on A830; benchmark and baseline.
- P1: Use upstream daemon VM config API for transactional opt-in profiles and disk attachment with stopped-VM guard; backup/rollback. Integrate matching host patch only after ABI/build provenance checks and runtime regression tests.
- P2: Compile separate guest GPU profiles from actual Mesa chip table, report real capabilities, validate on Adreno 750/825/829/840; do not spoof names or capabilities.
- P3: Signed update manifest, persistent signing, Windows guest agent opt-in setup and automated diagnostics; separate Mali/Xclipse backend feasibility.
- P4: Publish tested device matrix, performance data, known issues and full corresponding source.

## Package identity correction
The first development build compiled but 3 of 567 JVM tests failed on Unix socket path length and exact path expectations. The package identifier is shortened to `cn.classfun.droidvu` (same length as upstream, distinct identity) to preserve the original socket budget; the exact-path assertions are updated without relaxing the original length limits. The new build must pass the tests before being considered ready for device validation. If the earlier `cn.classfun.droidvm.universal` build was installed, stop its daemon and back up its data; the new APK is a distinct package and will not update it in place. The distributed filename is `DroidVM-Universal-v0.1.apk`.
