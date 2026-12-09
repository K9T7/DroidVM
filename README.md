# DroidVM Universal | R566 + R13

> **R12.1 disponível — instalação corrigida e confirmada pelo usuário do REDMAGIC 10S Pro.** Use o [QCOW2 corrigido](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/Windows-GPU-R12.qcow2) nas novas instalações. O erro de certificado 0x80070005 foi tratado sem alterar o driver assinado. O APK R566 permanece intacto e ainda contém o instalador antigo no Graphics Center: não o exporte para uma nova instalação. Validação e FPS preliminares publicados abaixo; a [R12.2 experimental](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-vulkan-fix2-retry) corrige a descoberta automática do Vulkan.


**Windows 11 ARM64 no Android — integração experimental de GPU para Adreno 830.**

[English](README.en.md) · [Projeto original](https://github.com/Droid-VM/DroidVM) · [Créditos](docs/CREDITS.md)

> Fork não oficial. O DroidVM, o daemon e a infraestrutura de virtualização são trabalho da comunidade upstream. Este fork integra e testa modificações de host e guest; não distribui o Windows.

## Versão recomendada: R566 Reference

| Componente | Versão |
|---|---|
| Android | Base oficial 0.0.6.r566.g54005d71 |
| Host | Crosvm R13 e bibliotecas do aparelho de referência |
| Windows | R12.1 (instalador corrigido, ARM64, Adreno 830) |
| Pacote Android | cn.classfun.droidvr |
| Build validado | 48192759768 |

**[Baixar APK diretamente](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk)** · **[Baixar APK verificado (GitHub Actions, ZIP)](https://github.com/K9T7/DroidVM/actions/runs/48192759768/artifacts/16233021216)** · **[Releases e arquivos](https://github.com/K9T7/DroidVM/releases/tag/r566-reference-runtime)**

O artefato da build acima é o APK testado no REDMAGIC 10S Pro. Na release, use apenas o arquivo chamado `DroidVM-R566-R13-reference.apk` com `SHA256SUMS.txt`. O arquivo `DroidVM-R566-runtime.tar.gz` é entrada de compilação, não é um instalador.

| Downloads complementares | Link |
|---|---|
| **Disco auxiliar R12.1 (recomendado, offline)** | [Windows-GPU-R12.qcow2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/Windows-GPU-R12.qcow2) · [SHA-256](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/SHA256SUMS.txt) |
| Instalador de GPU R12.1 | [DroidVM-GPU-Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/DroidVM-GPU-Setup.exe) |
| Driver R12.1: arquivos e hashes | [Release R12.1](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-installer-fix1) |
| Diagnóstico ARM64 | [A830-GPU-Test.exe (ARM64)](https://github.com/K9T7/droidvm-gpu-build/releases/download/a830-gpu-test-v1/A830-GPU-Test.exe) |
| Compilação R566 | [Logs da build aprovada](https://github.com/K9T7/DroidVM/actions/runs/48192759768) |

## Demonstração e desempenho

**Windows 11 ARM64 no REDMAGIC 10S Pro · Adreno 830 · Gunyah · Crosvm R13**

Vulkan 1.4.358 via Mesa Turnip: inicialização, enumeração da Adreno 830 e renderização do Vulkan Cube demonstradas na R12.2. O vídeo fornecido mostra o cubo em movimento; não comprova conclusão dos 10.000 quadros.

| WebGL Aquarium — 720p | FPS observado |
|---|---:|
| 100 peixes | 59 |
| 1.000 peixes | 59 |
| 5.000 peixes | 43 |
| 10.000 peixes | 22 |

Capturas da sessão anterior à R12.2, em 09/12/2026. Valores exibidos no instante da captura, não médias de benchmark. Edge reporta aceleração de WebGL, WebGPU e composição; o backend específico não foi identificado.

<!-- MEDIA-GALLERY -->
Galeria e vídeo demonstrativo organizados para upload; consulte o [relatório técnico](docs/GPU-VALIDATION.md) para os resultados.
<!-- MEDIA-GALLERY-END -->

## Validação no aparelho

| Teste | Situação |
|---|---|
| Aplicativo, daemon e inicialização da VM | Confirmados pelo usuário |
| Rede gVisor e internet dentro da VM | Confirmadas pelo usuário |
| Instalação R12.1 | Sucesso relatado no aparelho de referência |
| Direct3D 11 / Direct2D (R12.1) | Testes de pixels aprovados |
| Vulkan (R12.2) | Inicialização, enumeração e Vulkan Cube demonstrados |
| Direct3D 12 (R12.2) | Criação do dispositivo em 11_0 e 11_1 aprovada; renderização pendente |
| OpenGL / OpenCL (R12.2) | OpenGL nativo não validado; OpenCL sem plataforma (-1001) |
| Outros aparelhos e GPUs | Não validados |

[Resultados detalhados, metodologia e limitações dos testes](docs/GPU-VALIDATION.md). FPS preliminares registrados acima; estabilidade, médias e benchmarks padronizados ainda pendentes.

## Instalação rápida

1. Desligue a VM e faça backup do disco Windows, da configuração e da UEFI. Não desinstale o app oficial.
2. Pare o daemon do DroidVM oficial antes de iniciar o fork. Instale o APK R566 e conclua a configuração.
3. Em **Networks**, crie uma rede **gVisor bridge**, com nome exclusivo (ex.: `dvbr13`), NAT e DHCP. Inicie a rede antes de anexá-la à VM.
4. Importe ou configure o Windows ARM64 com os discos corretos. Não use o mesmo disco gravável em duas VMs simultaneamente.
5. Se a VM apresentar `VM start was not admitted; reload state before retrying`, remova temporariamente a interface de rede e teste. Se funcionar, recrie a bridge gVisor com nome exclusivo.
6. Se o Windows já usa R12, não reinstale o driver sem necessidade. Caso contrário, use o QCOW2 R12.1 corrigido. Leia o [guia de instalação](docs/INSTALLATION.md).

Requer Android ARM64 13+ com root, virtualização de hardware e kernel compatíveis. A aceleração Adreno 830 é experimental. APK assinado para desenvolvimento: não substitui o aplicativo oficial nem garante atualização sobre outra assinatura.

## Como executar o instalador dentro do Windows

O Setup.exe é um aplicativo Windows, não Android. Se a VM já tem internet, abra o navegador **dentro do Windows ARM64** e baixe o [instalador R12.1](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/DroidVM-GPU-Setup.exe) na pasta Downloads. Clique com o botão direito e escolha **Executar como administrador**.

Sem internet, ou se o EXE foi baixado no Android: use o novo disco auxiliar externo; o APK R566 contém apenas o instalador antigo. Baixe o [Windows-GPU-R12.qcow2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/Windows-GPU-R12.qcow2) diretamente no Android (R12.1 corrigido). Importe o arquivo em **Disks**. Com a VM desligada, anexe-o como disco secundário (não substitua o disco Windows). Para uma nova instalação do driver, use temporariamente SimpleFB e desative VirtIO GPU. Inicie o Windows, abra Este Computador > WINGPU_R12 e execute o instalador como administrador. Depois desligue o Windows, reative VirtIO GPU e o backend compatível Native Context DRM/KGSL.

[Passo a passo e comando PowerShell](docs/INSTALLATION.md#windows-r12).

## Código e documentação

- [Guia de instalação, rede e recuperação](docs/INSTALLATION.md)
- [Arquitetura, revisões e hashes do R566](docs/REFERENCE-R566.md)
- [Histórico e versões anteriores](CHANGELOG.md)
- [Créditos e licenças](docs/CREDITS.md)
- [R13 host](https://github.com/K9T7/crosvm/tree/238e5857629254216295d1bde8d7c6cfaf324eb7) · [R12 guest](https://github.com/K9T7/droidvm-gpu-build/tree/63df36a26dd114ee37f5b210edb3edc2a3e2cd5f)
- [Relatar erro neste fork](https://github.com/K9T7/DroidVM/issues) · [Projeto upstream e wiki](https://github.com/Droid-VM/DroidVM/wiki)

A branch principal `universal` acompanha a base R566; a build testada permanece fixada em [d0b12cb](https://github.com/K9T7/DroidVM/commit/d0b12cba904d3e20d708e8f028c8dd4159e450ed). Experimentos v0.1/v0.2 estão arquivados e não são recomendados para nova instalação. O [workflow de build](.github/workflows/build.yml) verifica os binários R13, o wrapper e o disco R12.

GPL-3.0-or-later; veja [LICENSE.txt](LICENSE.txt), [LICENSING.md](LICENSING.md) e os avisos originais.
