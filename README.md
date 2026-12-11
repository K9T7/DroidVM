<h1 align="center">DroidVM Universal</h1>
<p align="center"><strong>Windows ARM64 no Android, com aceleração gráfica por hardware</strong></p>
<p align="center">Português · <a href="README.en.md">English</a> · <a href="README.zh.md">简体中文</a></p>
<p align="center"><img alt="Android 13+" src="https://img.shields.io/badge/Android-13%2B-3DDC84?style=flat-square"> <img alt="Windows ARM64" src="https://img.shields.io/badge/Windows-ARM64-0078D4?style=flat-square"> <img alt="Adreno 830" src="https://img.shields.io/badge/GPU-Adreno%20830-CC3333?style=flat-square"> <img alt="Validated reference" src="https://img.shields.io/badge/Status-15%2F15%20Validated-2E8B57?style=flat-square"></p>

Fork não oficial do [DroidVM](https://github.com/Droid-VM/DroidVM), focado na integração gráfica de máquinas virtuais Windows ARM64. A versão de referência foi testada no **REDMAGIC 10S Pro**, com Adreno 830, Gunyah e Crosvm.

<p align="center"><img src="docs/media/2026-12-09/vulkan-cube-adreno830.webp" alt="Vulkan Cube renderizado na Adreno 830 dentro do Windows 11 ARM64 no REDMAGIC 10S Pro" width="760"></p>
<p align="center"><sub>Demonstração real de Vulkan na R12.2 · <a href="docs/media/2026-12-09/vulkan-cube-demo.mp4">Assistir ao vídeo</a> · <a href="docs/GPU-VALIDATION.md#media-evidence">Galeria completa</a></sub></p>

## Download

**Versão estável de referência para o aparelho testado — R566 + GPU R15.3 Unified**  
Driver Windows **20.15.5.0** · Validado em 11/12/2026

| Etapa | Arquivo |
| :--- | :--- |
| 1. Instalar o aplicativo no Android | **[Baixar APK R566](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk)** |
| 2. Instalar o driver dentro do Windows | **[Baixar GPU R15.3 Unified (.qcow2)](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/Windows-GPU-R15.3-Unified.qcow2)** |

Já tem internet dentro do Windows? Use o [Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/DroidVM-GPU-Setup.exe) em vez do QCOW2. Ambos instalam o mesmo driver offline, sem versões anteriores ou scripts de reparo. Se o driver 20.15.5.0 já funciona, não reinstale.

[Todos os arquivos da GPU](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r15.3-unified-validation) · [Hashes do APK](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt) e [QCOW2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/SHA256SUMS.txt)

> O APK continua com o antigo instalador R12 embutido. **Use o driver externo acima**, não a exportação do Graphics Center. Se já utiliza o APK R566, não precisa reinstalá-lo.

## Instalação

**Requisitos:** Android 13+ ARM64, root, virtualização por hardware/kernel compatíveis e Windows 11 ARM64. A imagem do Windows não está incluída.

1. Desligue a VM e faça backup do disco de boot, UEFI e configuração. Pare o daemon do app oficial antes de iniciar o fork.
2. Instale o APK, importe o disco do Windows e configure a VM. Para internet, use uma gVisor bridge com nome exclusivo, NAT e DHCP.
3. Com a VM desligada, selecione **SimpleFB** e anexe o QCOW2 da GPU como disco secundário.
4. Inicie o Windows, abra **WINGPU_R153** e execute **DroidVM-GPU-Setup.exe** como administrador.
5. Desligue completamente o Windows. Ative **VirtIO GPU / Native Context DRM-KGSL** e inicie novamente.

**[Tutorial completo →](docs/INSTALLATION.md)** — instalação do Windows, upgrade, testes e recuperação. Versões anteriores estão arquivadas; use a R15.3 para instalações novas.

## O que funciona

| Recurso | Evidência |
| :--- | :--- |
| Windows 11 ARM64 e internet | Confirmados no aparelho de referência |
| Vulkan 1.4.358 | ✅ ARM64, x64, x86 — descoberta pelo sistema e 256/256 |
| OpenCL | ✅ ARM64, x64, x86 — compute 256/256 |
| OpenGL desktop (WGL) | ✅ ARM64, x64, x86 — Zink/Turnip |
| OpenGL ES 1.1 e 2 / EGL 1.4 | ✅ ARM64, x64, x86 — desenho, leitura de pixels e apresentação; ES 3.2 reportado |
| Direct3D 11 / Direct2D | ✅ R12.1: testes de pixels; reteste atual pendente |
| Direct3D 12 | ⚠️ R12.2: criação em FL 11_0/11_1; renderização pendente |
| Jogos, desempenho prolongado e outras GPUs | Em investigação |

A R15.3 passou nos **15 de 15 testes** com código de saída zero, em duas VMs distintas no mesmo aparelho: primeiro sobre o driver idêntico da R15.1 e depois após instalação limpa da R15.3. Driver assinado para teste (não WHQL); rollback, estabilidade prolongada e conformidade completa ainda pendentes. As versões anteriores estão superadas para uso normal, preservadas para histórico e reprodução.

[Relatório técnico e desempenho](docs/GPU-VALIDATION.md) · [Validação R15.3](https://github.com/K9T7/droidvm-gpu-build/blob/e9c7ff44e96f1df8cd005ae6750a4aa8e45bc7c1/docs/VALIDATION-R15.3.md)

## Documentação e desenvolvimento

| | |
| :--- | :--- |
| 📖 [Central de documentação](docs/README.md) | Tutoriais, diagnóstico, galeria e roadmap |
| 🧩 [Driver gráfico](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r15.3-unified-validation) | Pacote R15.3 Unified e código-fonte |
| 🔧 [Referência técnica](docs/REFERENCE-R566.md) | Builds, hashes e versões exatas |
| 📝 [Changelog](CHANGELOG.md) | Histórico de melhorias |
| 🐞 [Issues](https://github.com/K9T7/DroidVM/issues) | Relatar problemas |

---

Projeto independente, baseado no trabalho dos desenvolvedores do [DroidVM original](https://github.com/Droid-VM/DroidVM) e das comunidades crosvm, Mesa, VirtIO e clvk. [Créditos completos](docs/CREDITS.md) · [GPL-3.0-or-later](LICENSE.txt) · [Licenciamento](LICENSING.md).
