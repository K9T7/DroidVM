# R566 + R13 — referência técnica

Base upstream: [54005d71200d5432f67a0b1fa50c904df27251bc](https://github.com/Droid-VM/DroidVM/commit/54005d71200d5432f67a0b1fa50c904df27251bc) (0.0.6.r566.g54005d71).
Daemon: 9989d1bb5f541d1637aca491d1901c64af8ce193.
Prebuilts: fba4acdc0db8fa6a5c649b8e82eb9c31bf5c06fc.
Source tested: [d0b12cb](https://github.com/K9T7/DroidVM/commit/d0b12cba904d3e20d708e8f028c8dd4159e450ed). CI: [48192759768](https://github.com/K9T7/DroidVM/actions/runs/48192759768).

The build reproduces the reference phone's runtime from the user-supplied archive. The 696-byte wrapper strips only unsupported stylus arguments and changes the original app-private path to cn.classfun.droidvr. No VM admission bypass; daemon/native source unchanged.

| Installed host file | SHA-256 |
|---|---|
| crosvm-v3-real | 123a0a757806e0d00db3ad4f461c7cf4b83b89bc40d03519f842a4596f6469db |
| libvirglrenderer.so | a163484eb04a8448d773a1e00c1e77fe2745e08ffc6f11dc98e4728ce5d156c1 |
| libgfxstream_backend.so | ed5395e443fb2b3f71f647e80e6f434e93b342b463ce841c9319903affedbf52 |
| libvncserver.so | eaf7d95c7f4fe0ca8a935192442f332e9313ba51563c5990a063759348eeeb00 |

Original wrapper SHA-256: 2f68a5f9a97a824dc8093934b6150fc837253e4ada6fa1d922d2402d60d91fdd.
Build input: [reference runtime archive](https://github.com/K9T7/DroidVM/releases/tag/r566-reference-runtime), SHA-256 495d33efafa08970a40ba1ec394a6c02735483bcf86571da991ecebd07b22b9b.
Host source: [R13 Crosvm](https://github.com/K9T7/crosvm/tree/238e5857629254216295d1bde8d7c6cfaf324eb7).
Guest source: [R12](https://github.com/K9T7/droidvm-gpu-build/tree/63df36a26dd114ee37f5b210edb3edc2a3e2cd5f).
Original input archive and manifest hashes are enforced in [prepare-reference-host.py](../scripts/universal/prepare-reference-host.py).

## Validation and limits

CI verified the runtime, archive manifest, wrapper arguments, APK package, APK signature, embedded R12 disk and JVM tests. Device owner confirmed VM boot and internet after creating a new gVisor network. Exact cause of the old NIC refusal remains unknown. Partial graphics validation is documented in [GPU-VALIDATION.md](GPU-VALIDATION.md); other devices and sustained testing remain unverified. The upstream translation lint previously failed on two added Graphics Center strings; do not interpret the passed build as all checks passing.

The previous tag-triggered upstream release workflow produced a separate APK without the reference integration. It is not the tested R566 build. The new publishing workflow promotes only the verified CI artifact. The original tag and build input remain immutable.

## Historical R12.1 external installer update

The unchanged APK embeds the original R12 installer. R12.1 previously supplied the external corrected [QCOW2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/Windows-GPU-R12.qcow2) for new installs. Source cf1af2e1edb546de561774aa2f457e3e96c65792; CI run 48379459210; signed driver bytes unchanged. Reference owner reported successful corrected installation; Direct3D 11/Direct2D pixel tests subsequently passed.

## Historical R12.2 external package (recovery)

[Release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-vulkan-fix2-retry) · [source](https://github.com/K9T7/droidvm-gpu-build/tree/0f60a61b618044b35a3d039a0164473dcc0d0385) · [CI](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48405469961). R12.2 preserves SYS/DLL bytes, fixes ICD path, updates INF and regenerates test-signed catalog. Version 20.15.2.0, installation and Vulkan rendering demonstrated. External disk SHA-256 0cd62be8d33d9cf3a918113dacd45fbc3bea15bae99e87d7927ccea1ab396552. The original APK and runtime build input remain unchanged.

## Historical R13 Unified external package (2026-12-11)

[Release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r13-unified-native-candidate) · [Exact source](https://github.com/K9T7/droidvm-gpu-build/tree/50c0c1a98937b3b7277038cc73a3a118656b00d1) · [CI](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48685383341). Driver 20.15.3.0, original SYS/D3D/Vulkan bytes and corrected manifest preserved; new INF and test-signed catalog, native Zink/EGL/GLES/clvk. Installation and all four native API probes passed. [Evidence](https://github.com/K9T7/droidvm-gpu-build/blob/gpu-3d-build/docs/VALIDATION-R13.md). QCOW2 SHA-256 `3343ea663507e209944be0faab36af48a186720ed2a4eceaf30d8da9a314df3f`; setup SHA-256 `37dee6055ece2f2d3fa231277890965437549763f4392f084b94589d21dfd0cb`. APK, embedded R12 and runtime archive unchanged. Host R13 and Windows driver R13 are distinct version series. R12.2 recovery retained. x64/x86 application graphics, other devices and sustained performance unverified.

## Current R15.3 Unified reference (2026-12-11)

[Release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r15.3-unified-validation) · [Evidence](https://github.com/K9T7/droidvm-gpu-build/blob/e9c7ff44e96f1df8cd005ae6750a4aa8e45bc7c1/docs/VALIDATION-R15.3.md) · [Exact source](https://github.com/K9T7/droidvm-gpu-build/tree/50fdb96590949e4fcc57c3ef8a606e876f1b20a6) · [CI](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48811017066). Driver 20.15.5.0, R15.1 signed package unchanged. 15/15 tests passed. QCOW2 SHA256 505557ec368c3b4793965aae7981276393c77fa620032c9e4f4f41a437c34878. APK and host R13 unchanged. No new driver install needed for existing 20.15.5.0. Fresh R15.3 installation subsequently passed 15/15 in a separate VM on the same device. Rollback and sustained stability still pending.
