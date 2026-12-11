<h1 align="center">DroidVM Universal</h1>
<p align="center"><strong>Windows ARM64 no Android, com aceleração gráfica por hardware</strong></p>
<p align="center">Português · <a href="README.en.md">English</a> · <a href="README.zh.md">简体中文</a></p>
<p align="center"><img alt="Android 13+" src="https://img.shields.io/badge/Android-13%2B-3DDC84?style=flat-square"> <img alt="Windows ARM64" src="https://img.shields.io/badge/Windows-ARM64-0078D4?style=flat-square"> <img alt="Adreno 830" src="https://img.shields.io/badge/GPU-Adreno%20830-CC3333?style=flat-square"> <img alt="Experimental" src="https://img.shields.io/badge/Status-Experimental-E5A000?style=flat-square"></p>

Fork não oficial do [DroidVM](https://github.com/Droid-VM/DroidVM), focado na integração gráfica de máquinas virtuais Windows ARM64. A versão de referência foi testada no **REDMAGIC 10S Pro**, com Adreno 830, Gunyah e Crosvm.

<p align="center"><img src="docs/media/2026-12-09/vulkan-cube-adreno830.webp" alt="Vulkan Cube renderizado na Adreno 830 dentro do Windows 11 ARM64 no REDMAGIC 10S Pro" width="760"></p>
<p align="center"><sub>Demonstração real de Vulkan na R12.2 · <a href="docs/media/2026-12-09/vulkan-cube-demo.mp4">Assistir ao vídeo</a> · <a href="docs/GPU-VALIDATION.md#media-evidence">Galeria completa</a></sub></p>

## Download

**Versão recomendada para o aparelho de referência — R566 + GPU R13 Unified**  
Driver Windows **20.15.3.0** · Validado em 11/12/2026

| Etapa | Arquivo |
| :--- | :--- |
| 1. Instalar o aplicativo no Android | **[Baixar APK R566](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk)** |
| 2. Instalar o driver dentro do Windows | **[Baixar GPU R13 Unified (.qcow2)](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/Windows-GPU-R13-Unified.qcow2)** |

Já tem internet dentro do Windows? Use o [Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/DroidVM-GPU-Setup.exe) em vez do QCOW2. Ambos instalam o mesmo driver; não é necessário instalar a R13.1 separadamente.

[Todos os arquivos da release](https://github.com/K9T7/DroidVM/releases/tag/r566-reference-runtime) · [Hashes do APK](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt) e [QCOW2](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/Windows-GPU-R13-Unified.sha256) · [R12.2 para recuperação](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-vulkan-fix2-retry)

> O APK continua com o antigo instalador R12 embutido. **Use o driver externo acima**, não a exportação do Graphics Center. Se já utiliza o APK R566, não precisa reinstalá-lo.

## Instalação

**Requisitos:** Android 13+ ARM64, root, virtualização por hardware/kernel compatíveis e Windows 11 ARM64. A imagem do Windows não está incluída.

1. Desligue a VM e faça backup do disco de boot, UEFI e configuração. Pare o daemon do app oficial antes de iniciar o fork.
2. Instale o APK, importe o disco do Windows e configure a VM. Para internet, use uma gVisor bridge com nome exclusivo, NAT e DHCP.
3. Com a VM desligada, selecione **SimpleFB** e anexe o QCOW2 da GPU como disco secundário.
4. Inicie o Windows, abra **WINGPU_R13** e execute **DroidVM-GPU-Setup.exe** como administrador.
5. Desligue completamente o Windows. Ative **VirtIO GPU / Native Context DRM-KGSL** e inicie novamente.

**[Tutorial completo →](docs/INSTALLATION.md)** — instalação do Windows, upgrade, testes e recuperação. Se registrou a R13.1 permanentemente, faça o rollback desse sidecar antes da instalação unificada.

## O que funciona

| Recurso | Evidência |
| :--- | :--- |
| Windows 11 ARM64 e internet | Confirmados no aparelho de referência |
| OpenGL desktop (WGL) | ✅ R13: Zink/Turnip via OpenGL32.dll |
| OpenGL ES 1.1 e 2 / EGL 1.4 | ✅ R13: desenho, leitura de pixels e apresentação; ES 3.2 reportado |
| OpenCL | ✅ R13: detecção automática e compute 256/256 |
| Vulkan | ✅ R12.2: Vulkan 1.4.358 e cubo; backend confirmado na R13 |
| Direct3D 11 / Direct2D | ✅ R12.1: testes de pixels; reteste R13 pendente |
| Direct3D 12 | ⚠️ R12.2: criação em FL 11_0/11_1; renderização pendente |
| Aplicações x64/x86, jogos e outras GPUs | Em investigação |

A R13 Unified passou nos **4 testes nativos integrados**. O driver é experimental, assinado para teste (não WHQL); não representa certificação completa das APIs ou compatibilidade geral com jogos.

[Relatório técnico e desempenho](docs/GPU-VALIDATION.md) · [Logs de validação R13](https://github.com/K9T7/droidvm-gpu-build/blob/gpu-3d-build/docs/VALIDATION-R13.md)

## Documentação e desenvolvimento

| | |
| :--- | :--- |
| 📖 [Central de documentação](docs/README.md) | Tutoriais, diagnóstico, galeria e roadmap |
| 🧩 [Driver gráfico](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r13-unified-native-candidate) | Pacote R13 Unified e código-fonte |
| 🔧 [Referência técnica](docs/REFERENCE-R566.md) | Builds, hashes e versões exatas |
| 📝 [Changelog](CHANGELOG.md) | Histórico de melhorias |
| 🐞 [Issues](https://github.com/K9T7/DroidVM/issues) | Relatar problemas |

---

Projeto independente, baseado no trabalho dos desenvolvedores do [DroidVM original](https://github.com/Droid-VM/DroidVM) e das comunidades crosvm, Mesa, VirtIO e clvk. [Créditos completos](docs/CREDITS.md) · [GPL-3.0-or-later](LICENSE.txt) · [Licenciamento](LICENSING.md).
