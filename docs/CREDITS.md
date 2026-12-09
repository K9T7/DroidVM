# Credits and upstream attribution

**DroidVM Universal is an unofficial downstream fork, not the original DroidVM project.** We did not create the virtualization engine, the Android VM manager, or the underlying graphics stack. The original project remains [Droid-VM/DroidVM](https://github.com/Droid-VM/DroidVM).

- [BigfootACA](https://github.com/BigfootACA), author of the original DroidVM initial commit and upstream maintainer, and [all original DroidVM contributors](https://github.com/Droid-VM/DroidVM/graphs/contributors): Android app, daemon, VM management, display, input and storage integration.
- [Droid-VM](https://github.com/Droid-VM) maintainers and contributors, including [lateautumn233](https://github.com/lateautumn233) for upstream D3D11 development: Windows guest stack, native context integration, host/guest patches, and build infrastructure. See [virtio-d3d11 history](https://github.com/Droid-VM/virtio-d3d11/commits/wingpu/) and the upstream repositories.
- [anonymix007](https://github.com/anonymix007) and the DroidVM team: original Windows guest driver work, as credited in the inherited driver packaging documentation.
- [KhanhNguyen9872](https://github.com/KhanhNguyen9872): the decisive Windows UI fixes backported in R12. Original submissions: [Droid-VM/virtio-d3d11 PR #1](https://github.com/Droid-VM/virtio-d3d11/pull/1), [dxbc-spirv PR #109](https://github.com/doitsujin/dxbc-spirv/pull/109) (merged), [Gl1ch5 guest-driver PR #1](https://github.com/Gl1ch5/droidvm-win11-gpu-driver/pull/1).
- [Gl1ch5](https://github.com/Gl1ch5/droidvm-win11-gpu-driver): independent guest-driver packaging and investigation of Windows graphics issues.
- [crosvm](https://github.com/google/crosvm), [QEMU](https://www.qemu.org/), [Mesa / Turnip](https://gitlab.freedesktop.org/mesa/mesa), [DXVK](https://github.com/doitsujin/dxvk), [dxbc-spirv](https://github.com/doitsujin/dxbc-spirv), [vkd3d-proton](https://github.com/HansKristian-Work/vkd3d-proton), [virtio-win](https://github.com/virtio-win/kvm-guest-drivers-windows), and their respective authors and contributors.
- [K9T7](https://github.com/K9T7): downstream integration, device-specific experiments, R12 backport and packaging, diagnostic tooling, Android Graphics Center and documentation. These contributions do not transfer authorship of the upstream work.

## License and source

Preserve original copyright notices, licenses, source history and [additional permissions](../ADDITIONAL-PERMISSIONS). See [LICENSE.txt](../LICENSE.txt), [LICENSING.md](../LICENSING.md), [CONTRIBUTING.md](../CONTRIBUTING.md), and the licenses of each dependency. The app is derived from GPL-3.0-or-later DroidVM. Each inherited dependency retains its own license. Use the pinned source revisions and build scripts in [the app source](https://github.com/K9T7/DroidVM/tree/universal) and [the R12 guest source](https://github.com/K9T7/droidvm-gpu-build/tree/63df36a26dd114ee37f5b210edb3edc2a3e2cd5f); see the guest release for source revisions. Windows itself is proprietary and is not distributed by this fork.

We encourage reporting original DroidVM issues to upstream and submitting reproducible fixes upstream rather than presenting existing work as our own. Fork-specific issues belong in this fork. Follow upstream's contribution and DCO requirements for upstream submissions.

## Portuguese / Português

Este projeto é somente um fork não oficial. O mérito pela criação do DroidVM pertence a BigfootACA e à comunidade do projeto original. As correções decisivas da interface gráfica foram propostas por KhanhNguyen9872 nos PRs acima. Nosso trabalho é integração, adaptação, testes, empacotamento e documentação. Todos os créditos e licenças originais devem ser preservados.
