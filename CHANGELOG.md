# Changelog

## 2026-12-08 — R566 Reference (recommended development build)

- Exact upstream app and daemon revision from the reference phone.
- R13 host binaries verified against installed hashes and original wrapper restored.
- R12 auxiliary disk preserved; separate Android package cn.classfun.droidvr.
- Reference device: app, VM start, gVisor network and internet confirmed.
- Workaround: replace failing network interface with a new gVisor bridge and unique name.
- Pending: DirectX/Vulkan/OpenGL/OpenCL and rendering tests on this APK.

[Verified build](https://github.com/K9T7/DroidVM/actions/runs/48192759768) | [Source](https://github.com/K9T7/DroidVM/commit/d0b12cba904d3e20d708e8f028c8dd4159e450ed)

## Archived experiments (not recommended)

- v0.2/v0.2.1/v0.2.2: R13 direct integration, stylus compatibility and admission diagnostics; superseded by R566.
- v0.1: original R12 packaging and Graphics Center.

[Previous source, guides and experimental workflows](https://github.com/K9T7/DroidVM/tree/archive/universal-v0.2.2) | [v0.2 release](https://github.com/K9T7/DroidVM/releases/tag/v0.2) | [v0.1 release](https://github.com/K9T7/DroidVM/releases/tag/v0.1)
