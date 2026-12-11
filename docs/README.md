# Documentation / Documentação

[← DroidVM Universal](../README.md) · [English home](../README.en.md) · [中文](../README.zh.md)

## Get started / Comece aqui

| Guide | Description |
| --- | --- |
| [Instalação PT-BR](INSTALLATION.md) | Windows ARM64, root, gVisor, driver online/offline, upgrades, validation and recovery |
| [Installation EN](INSTALLATION.en.md) | English setup and recovery guide |
| [Current release](https://github.com/K9T7/DroidVM/releases/tag/r566-reference-runtime) | R566 app and R15.3 GPU linked separately on the home page |
| [GPU release](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r15.3-unified-validation) | Exact R15.3 Unified EXE, ZIP, checksums and release notes |

## Evidence and development

- [GPU validation report](GPU-VALIDATION.md) — R15.3 API results, historical D3D/Vulkan tests and limitations.
- [Full screenshots and video](GPU-VALIDATION.md#media-evidence) — Windows desktop, Vulkan Cube, DxDiag, Edge and WebGL Aquarium.
- [R15.3 test evidence](https://github.com/K9T7/droidvm-gpu-build/blob/184e0c3ef6d6327d57a7b82df17b6123aea21026/docs/VALIDATION-R15.3.md).
- [Technical reference](REFERENCE-R566.md) — exact host/runtime and guest build provenance.
- [Historical R566 release notes](RELEASE-R566.md) · [Changelog](../CHANGELOG.md).
- [Credits](CREDITS.md) · [Licensing](../LICENSING.md).

## Project structure

| Component | Repository | Validated revision |
| --- | --- | --- |
| Android app and VM management | [DroidVM Universal](https://github.com/K9T7/DroidVM) | [R566 app source](https://github.com/K9T7/DroidVM/commit/d0b12cba904d3e20d708e8f028c8dd4159e450ed) |
| Host virtualization runtime | [Crosvm](https://github.com/K9T7/crosvm) | [Host R13](https://github.com/K9T7/crosvm/tree/238e5857629254216295d1bde8d7c6cfaf324eb7) |
| Windows guest graphics | [GPU build](https://github.com/K9T7/droidvm-gpu-build) | [R15.3 Unified](https://github.com/K9T7/droidvm-gpu-build/tree/50fdb96590949e4fcc57c3ef8a606e876f1b20a6) |

Host R13 and Windows GPU R15.3 are separate version series. The unchanged app package is cn.classfun.droidvr, development-signed. The original runtime archive is a build input, not an installer. Archived releases are not the current reference setup.

[APK CI](https://github.com/K9T7/DroidVM/actions/runs/48192759768) · [GPU CI](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48811017066)

## Roadmap / Próximos passos

Priorities, not promised features or release dates:

- Retest Direct3D on R15.3 and verify desktop GL version/extensions.
- Test real x64/x86 games and applications.
- Validate actual Direct3D 12 rendering and investigate feature-level limits.
- Test real applications, sustained performance, thermals and rollback.
- Validate other compatible devices before expanding hardware claims.

Use the [issue tracker](https://github.com/K9T7/DroidVM/issues) for reports, include driver version, device, configuration and relevant logs with personal information removed.
