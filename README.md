# DroidVM Universal | Windows ARM64 no Android

**R566 · Crosvm R13 (host) · GPU Windows R13 Unified**

[English](README.en.md) · [Instalação](docs/INSTALLATION.md) · [Testes e desempenho](docs/GPU-VALIDATION.md) · [Créditos](docs/CREDITS.md)

Fork não oficial do [DroidVM](https://github.com/Droid-VM/DroidVM), com integração gráfica experimental para Adreno 830. Windows 11 ARM64 inicializado no REDMAGIC 10S Pro com Gunyah e aceleração Vulkan demonstrada. Não inclui uma licença ou imagem do Windows.

> **Versão recomendada no aparelho de referência:** APK R566 + host R13 + driver externo R13 Unified (20.15.3.0). Em 11/12/2026, instalação e quatro testes nativos integrados aprovados: OpenCL 256/256, OpenGL desktop WGL, OpenGL ES 1.1 e ES 2 via Zink/Turnip. Pré-release experimental, não WHQL; apenas REDMAGIC 10S Pro validado.

## 1. Downloads

| Arquivo | Onde usar |
|---|---|
| **[DroidVM APK R566](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk)** | Android |
| **[Disco auxiliar R13 Unified (QCOW2)](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/Windows-GPU-R13-Unified.qcow2)** | Android, importar como disco secundário |
| [Setup.exe R13 Unified](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/DroidVM-GPU-Setup.exe) | Alternativa: baixar dentro do Windows |
| [Hashes APK](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt) · [Hashes driver](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/SHA256SUMS.txt) | Verificação dos downloads |
| [Release do APK](https://github.com/K9T7/DroidVM/releases/tag/r566-reference-runtime) · [Release R13 Unified](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r13-unified-native-candidate) | Arquivos e notas |
| [R12.2 (recuperação)](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-vulkan-fix2-retry) · [R12.1 (histórico)](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1) | Versão anterior |
| [A830 GPU Test](https://github.com/K9T7/droidvm-gpu-build/releases/download/a830-gpu-test-v1/A830-GPU-Test.exe) | Diagnóstico no Windows ARM64 |

**Atenção:** o APK R566 testado continua igual, com o disco R12 antigo embutido no Graphics Center. Não exporte esse disco para instalar a versão atual. Baixe o QCOW2 externo R13 Unified acima. O arquivo runtime.tar.gz da release é entrada de compilação, não um instalador. Não precisa reinstalar o APK se já usa R566.

## 2. Instalação rápida

Requisitos: Android ARM64 13+ com root, hipervisor/kernel compatíveis e Windows 11 ARM64 instalado ou mídia legítima para instalá-lo. A GPU foi testada apenas no REDMAGIC 10S Pro.

1. Desligue a VM e faça backup do disco Windows, UEFI e configuração. Pare o daemon oficial antes de usar o fork; não desinstale o app oficial.
2. Instale o APK R566 e conclua a configuração. Importe seu disco Windows ARM64 em **Disks** e associe à VM. Se ainda não tem Windows instalado, consulte o [guia](docs/INSTALLATION.md#2-preparar-o-windows-arm64).
3. Em **Networks**, crie uma **gVisor bridge**, com nome exclusivo (ex.: dvbr13), NAT e DHCP. Inicie a rede e associe à VM desligada.
4. Com a VM desligada, desative VirtIO GPU temporariamente e selecione SimpleFB. Importe e anexe o QCOW2 R13 Unified como disco **secundário**, nunca como disco de boot.
5. Inicie o Windows, abra **Este Computador > WINGPU_R13**, execute **DroidVM-GPU-Setup.exe** como administrador e confirme sucesso. Se o Windows tiver internet, pode baixar o Setup.exe diretamente e dispensar o disco auxiliar.
6. Desligue o Windows completamente (não reinicie). Reative VirtIO GPU com Native Context DRM/KGSL compatível e inicie novamente.
7. Execute dxdiag e confira Adreno 830, versão 20.15.3.0, Status OK. Consulte os [testes de verificação](docs/INSTALLATION.md#6-verificar-a-instalação).

**Já usa R12/R12.1/R12.2?** Atualize seguindo os passos 4–7, mantendo backup e o pacote anterior. Não precisa instalar R13.1 separadamente; se já registrou o sidecar R13.1 permanentemente, faça seu rollback antes. Se 20.15.3.0 já funcionar, não reinstale.

[**Tutorial completo — com alternativas, comandos e recuperação**](docs/INSTALLATION.md)

## 3. Demonstração e desempenho

Vulkan 1.4.358 via Mesa Turnip: inicialização, enumeração da Adreno 830 e Vulkan Cube em movimento demonstrados na R12.2.

| WebGL Aquarium — 1280 × 720 | FPS observado |
|---|---:|
| 100 peixes | 59 |
| 1.000 peixes | 59 |
| 5.000 peixes | 43 |
| 10.000 peixes | 22 |

Capturas anteriores à R12.2, consistentes com a sessão R12.1 de 09/12/2026. Valores exibidos no instante da captura, não médias; backend exato do navegador não capturado. O vídeo mostra o cubo em movimento, não a conclusão de 10.000 quadros.

<!-- MEDIA-GALLERY -->
![Vulkan Cube on Adreno 830 — R12.2](docs/media/2026-12-09/vulkan-cube-adreno830.webp)

**[Vídeo demonstrativo — Vulkan Cube (8 s)](docs/media/2026-12-09/vulkan-cube-demo.mp4)** · [MP4 download](https://raw.githubusercontent.com/K9T7/DroidVM/universal/docs/media/2026-12-09/vulkan-cube-demo.mp4)

### Galeria de testes

| Windows 11 | DxDiag R12.1 |
|---|---|
| ![Desktop](docs/media/2026-12-09/windows-desktop.webp) | ![DxDiag](docs/media/2026-12-09/dxdiag-r12.1.webp) |

| 100 fish · 59 FPS | 1,000 fish · 59 FPS |
|---|---|
| ![100 fish](docs/media/2026-12-09/webgl-100-fish-59fps.webp) | ![1,000 fish](docs/media/2026-12-09/webgl-1000-fish-59fps.webp) |

| 5,000 fish · 43 FPS | 10,000 fish · 22 FPS |
|---|---|
| ![5,000 fish](docs/media/2026-12-09/webgl-5000-fish-43fps.webp) | ![10,000 fish](docs/media/2026-12-09/webgl-10000-fish-22fps.webp) |

[Edge GPU status](docs/media/2026-12-09/edge-gpu-status.webp) · [SHA-256](docs/media/2026-12-09/SHA256SUMS.txt)
<!-- MEDIA-GALLERY-END -->

## 4. Compatibilidade comprovada e limites

| Recurso | Situação |
|---|---|
| VM Windows e internet (gVisor) | Confirmadas no aparelho de referência |
| R13 Unified | Instalação, boot e quatro testes nativos aprovados |
| Vulkan | R12.2: enumeração/cubo; R13: backend Vulkan confirmado nos novos testes |
| Direct3D 11 / Direct2D | Testes de pixels aprovados na R12.1; reteste R13 pendente |
| Direct3D 12 | Criação no adaptador padrão em FL 11_0 e 11_1; FL 12_0/12_1 falharam; renderização pendente |
| WebGL / WebGPU | Edge reporta aceleração; WebGL Aquarium demonstrado; WebGPU sem teste de renderização |
| OpenGL desktop | R13: WGL via DLL padrão do Windows, Zink e pixel correto |
| OpenGL ES | R13: GLES1.1 e GLES2 aprovados; ES 3.2 reportado, EGL 1.4 |
| OpenCL | R13: detecção automática e GPU compute 256/256 via loader padrão |
| x64/x86 e conformidade completa | Pendentes |
| Outros aparelhos, jogos, estabilidade prolongada | Não validados |

O driver é test-signed, não WHQL. Versão máxima desktop GL não medida; ES 3.2 reportado não equivale a conformidade completa. Memória gráfica anunciada pelo adaptador virtual não equivale a VRAM física. [Relatório detalhado](docs/GPU-VALIDATION.md).

## 5. Desenvolvimento e documentação

- [Referência técnica, builds e hashes](docs/REFERENCE-R566.md) · [Histórico](CHANGELOG.md)
- [Código host R13](https://github.com/K9T7/crosvm/tree/238e5857629254216295d1bde8d7c6cfaf324eb7) · [Código exato R13 Unified](https://github.com/K9T7/droidvm-gpu-build/tree/50c0c1a98937b3b7277038cc73a3a118656b00d1)
- [Build APK verificada](https://github.com/K9T7/DroidVM/actions/runs/48192759768) · [Build R13 Unified](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48685383341) · [Evidências R13](https://github.com/K9T7/droidvm-gpu-build/blob/gpu-3d-build/docs/VALIDATION-R13.md)
- [Reportar problema](https://github.com/K9T7/DroidVM/issues) · [Wiki upstream](https://github.com/Droid-VM/DroidVM/wiki)

Pacote Android: cn.classfun.droidvr, assinatura de desenvolvimento. O código do APK testado permanece fixado em [d0b12cb](https://github.com/K9T7/DroidVM/commit/d0b12cba904d3e20d708e8f028c8dd4159e450ed). Builds anteriores v0.1/v0.2 são experimentos arquivados. Créditos e licenças upstream preservados: [GPL-3.0-or-later](LICENSE.txt), [LICENSING.md](LICENSING.md), [CREDITS.md](docs/CREDITS.md).
