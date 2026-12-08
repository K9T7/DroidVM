# Repository layout and maintenance

| Location | Purpose |
|---|---|
| [DroidVM / universal](https://github.com/K9T7/DroidVM/tree/universal) | Active downstream Android source, build and documentation |
| [DroidVM / master](https://github.com/K9T7/DroidVM/tree/master) | Upstream-based landing branch; not the Universal build source |
| [v0.2 release](https://github.com/K9T7/DroidVM/releases/tag/v0.2) | R13 runtime ZIP and integrated APK candidate after CI |
| [Exact R13 source](https://github.com/K9T7/crosvm/tree/238e5857629254216295d1bde8d7c6cfaf324eb7) | Feature 7 host backport |
| [v0.1 release](https://github.com/K9T7/DroidVM/releases/tag/v0.1) | Published verified APK and R12 driver artifacts |
| [Exact APK revision](https://github.com/K9T7/DroidVM/tree/ae05057cf581b6698d9045667a510f6ff7aa7be8) | Source for the published APK |
| [R12 driver source](https://github.com/K9T7/droidvm-gpu-build/tree/63df36a26dd114ee37f5b210edb3edc2a3e2cd5f) | Exact driver revision |
| [stable/r12](https://github.com/K9T7/droidvm-gpu-build/tree/stable/r12) | Maintained R12 documentation and reference |
| [Host integration](https://github.com/K9T7/droidvm-meta-repo/tree/windows-gpu-fix) | Experimental host work, not automatically installed |
| [CrosVM fork](https://github.com/K9T7/crosvm) | Native virtualization research |

R1–R11 branches are historical experiments. Keep the release source commits and their ancestors reachable for licensing, rollback and reproducing binaries. Do not force-push, delete source tags, rewrite published releases, or remove patches inherited by R12 without testing. New work should be based on universal and reviewed against a known release. Versioned release assets should not be silently replaced.

Default branch: universal; Issues enabled. Preserve immutable releases and source revisions.
