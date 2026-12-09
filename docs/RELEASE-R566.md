# R566 Reference — R13 host + R12 guest

Download **DroidVM-R566-R13-reference.apk** and verify it with **SHA256SUMS.txt**. It is the exact artifact from [CI run 48192759768](https://github.com/K9T7/DroidVM/actions/runs/48192759768), not a rebuild.

- Reference REDMAGIC 10S Pro: VM start and internet via gVisor confirmed by the owner.
- GPU diagnostics on this APK remain pending.
- The runtime tar.gz is a build input and must be preserved. It is not an installer.
- Stop the official daemon before starting the fork. No Windows image is included.
- [Installation and network workaround](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.md)
- [R12 Windows driver](https://github.com/K9T7/droidvm-gpu-build/releases/tag/wingpu-a830-48029114197)
- [Upstream credits](https://github.com/K9T7/DroidVM/blob/universal/docs/CREDITS.md)
