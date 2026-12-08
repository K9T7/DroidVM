# Changelog

All dates refer to publication or recorded validation, not claims of universal hardware support.

## v0.2 — R13 (2026-12-08)

- Feature 7 backport: actual DRM2KGSL pool GPA and size, no fixed RAM address on supported hosts.
- Exact R13 build succeeded; the reference owner reported an 8 GiB boot after daemon restart. Full negotiation and pixel tests pending.
- Standalone guarded runtime ZIP and APK candidate bundling R13, R3 gfxstream/vnc, R5 renderer and R12 disk. New APK device validation pending. [Quick start](docs/R13.md).

## v0.1 — 2026-12-08

First public experimental Android fork release, with R12 Windows guest driver.

### Android
- Separate package ID `cn.classfun.droidvu`, retaining upstream socket path length budget.
- Graphics Center: local SoC, GLES renderer, RAM, Vulkan and device-node inspection.
- Verified R12 auxiliary QCOW2 embedded in APK; export via Storage Access Framework.
- Original upstream update flow disabled for the fork.
- APK compile, signature, embedded-image checks and JVM unit tests passed in CI.

### Windows GPU R12
- Backport min10float fixes in Triton and DXBC-SPIRV.
- Integer input-layout signature reconciliation and shader lifecycle correction.
- Conservative D3D11 capabilities; FL 11_0 cap and unsupported ROV/min-precision flags removed.
- Scoped shader cache cleanup.
- Preserve earlier A830 corrections and exact pinned dependencies. Credit [KhanhNguyen9872](https://github.com/KhanhNguyen9872) and the original driver authors.
- Apparent UI artifact resolution reported on one REDMAGIC 10S Pro; post-R12 full pixel validation remains pending.

### Distribution
- [v0.1 release](https://github.com/K9T7/DroidVM/releases/tag/v0.1) contains APK, QCOW2, standalone installer, manual driver ZIP, uninstaller and SHA256 checksums.
- Exact APK source: ae05057cf581b6698d9045667a510f6ff7aa7be8.
- Exact R12 source: 63df36a26dd114ee37f5b210edb3edc2a3e2cd5f.
- This release is debug-signed; device validation and production signing are not complete.

Earlier experiments R1–R11 are retained in history, not recommended as downloads. See [validation](docs/VALIDATION.md) and [credits](https://github.com/K9T7/DroidVM/blob/universal/docs/CREDITS.md).
