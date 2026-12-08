# DroidVM Universal

![DroidVM Universal — unofficial fork](docs/media/banner.svg)

**Windows 11 ARM64 no Android com correções gráficas R12 e pool gráfico automático R13.**

[English](https://github.com/K9T7/DroidVM/blob/universal/README.md) | [Guia completo de instalação](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.pt-BR.md) | [Créditos](https://github.com/K9T7/DroidVM/blob/universal/docs/CREDITS.md) | [Documentação técnica](https://github.com/K9T7/DroidVM/blob/universal/docs/UNIVERSAL.md)

> **Fork não oficial do [DroidVM](https://github.com/Droid-VM/DroidVM), criado originalmente por [BigfootACA](https://github.com/BigfootACA) e desenvolvido pela comunidade Droid-VM.** Nosso trabalho é de integração, adaptação, testes e empacotamento. Não somos os criadores do motor de virtualização nem dos drivers originais.

## v0.2 — Pool gráfico automático (R13)

[**Baixar pela página da v0.2**](https://github.com/K9T7/DroidVM/releases/tag/v0.2) · [**Instalação simplificada**](https://github.com/K9T7/DroidVM/blob/universal/docs/R13.md)

O CrosVM R13 negocia o endereço e tamanho reais do pool a cada inicialização. No REDMAGIC 10S Pro de referência, o usuário relatou sucesso com 8 GB após reiniciar o daemon. O ZIP separado exige a base R3 exata. O APK integrado em compilação instala o runtime pelo assistente normal e inclui o disco R12: não exige Termux. O APK completo ainda precisa de validação em aparelho; será disponibilizado somente após as verificações de build.

## Versão anterior — v0.1

[**Baixar APK — Android (149,2 MB)**](https://github.com/K9T7/DroidVM/releases/download/v0.1/DroidVM-Universal-v0.1.apk)

[**Baixar disco auxiliar R12 — QCOW2 (7,6 MB)**](https://github.com/K9T7/DroidVM/releases/download/v0.1/Windows-GPU-R12.qcow2) · [Instalador R12 (.exe)](https://github.com/K9T7/DroidVM/releases/download/v0.1/DroidVM-GPU-Setup.exe)

[Todos os arquivos da release](https://github.com/K9T7/DroidVM/releases/tag/v0.1) · [Driver ZIP](https://github.com/K9T7/DroidVM/releases/download/v0.1/DroidVM-GPU-driver.zip) · [Desinstalador](https://github.com/K9T7/DroidVM/releases/download/v0.1/DroidVM-GPU-Uninstall.exe) · [Checksums SHA-256](https://github.com/K9T7/DroidVM/releases/download/v0.1/SHA256SUMS.txt)

**Já utiliza o DroidVM?** Baixe somente o QCOW2 ou o EXE. O APK modificado é opcional. A v0.1 passou na compilação e nos testes unitários, mas ainda requer testes em aparelhos. Windows não está incluído. Leia as instruções de instalação e backup.

## 1. O que este fork resolve

O DroidVM original já possui uma implementação de aceleração gráfica. No REDMAGIC 10S Pro (Adreno 830), versões anteriores do driver conseguiam renderizar cenas Direct3D 11, porém apresentavam artefatos nos elementos da interface do Windows. A R12 incorpora correções de shaders e capacidades gráficas para solucionar esse problema.

**Resultado no aparelho de referência:** a aceleração Direct3D está habilitada e, após a instalação da R12, o usuário relatou que os artefatos visuais aparentemente desapareceram. O DxDiag de 8/12/2026 registrou o adaptador VirtIO como GPU de hardware (PCI 1AF4:1050), driver 20.15.1.9, WDDM 2.0 e Direct3D, DirectDraw e AGP habilitados.

Esse é o principal avanço da R12. Ainda falta repetir o teste completo de renderização após a atualização e verificar os contadores da GPU física. Direct3D 12, decodificação de vídeo, o novo APK e outros aparelhos precisam de validação própria. Compatibilidade universal é o objetivo, não uma garantia.

[Resultados e evidências reais](https://github.com/K9T7/DroidVM/blob/universal/docs/VALIDATION.md) · [Changelog](https://github.com/K9T7/DroidVM/blob/universal/CHANGELOG.md)

## 2. Qual arquivo escolher?

- **APK:** aplicativo Android modificado, inclui o disco R12 exportável.
- **QCOW2:** disco auxiliar pronto para conectar à VM Windows existente; não é o disco de boot.
- **EXE / ZIP:** driver R12 para instalação independente no Windows.

## 3. Requisitos

| Requisito | Detalhes |
|---|---|
| Android | 13 ou superior, ARM64, root |
| Virtualização | Gunyah, GenieZone ou KVM disponível e funcional no kernel/firmware |
| Windows | Windows 11 ARM64 inicializável; não acompanha o APK |
| Aceleração R12 | Qualcomm Adreno com backend Native Context DRM to KGSL funcional |
| RAM e armazenamento | Suficientes para Android, VM e backup completo |

| GPU | Situação |
|---|---|
| Adreno 830 (REDMAGIC 10S Pro) | Aceleração habilitada e melhora visual relatada |
| Outras Adreno 7xx e 8xx | Experimentais, sem validação deste pacote |
| Mali, Xclipse e outras famílias | Não suportadas pela R12 |

O nome da GPU ou a existência de um dispositivo em /dev não comprova a compatibilidade.

## 4. Instalação resumida

1. Desligue a VM e faça backup do disco Windows, variáveis UEFI e configuração. Não substitua o disco principal.
2. **Opção A:** pare o daemon original, instale o APK modificado, conclua a configuração e abra Settings > Graphics Center. Exporte um novo `Windows-GPU-R12.qcow2`. **Opção B:** baixe o QCOW2 publicado acima ou transfira o instalador por um disco auxiliar ou compartilhamento funcional.
3. Conecte o disco auxiliar à VM. Mantenha SimpleFB ativo e desative temporariamente VirtIO GPU.
4. Inicie o Windows e execute `DroidVM-GPU-Setup.exe` como administrador. O instalador usa certificado de teste e pode habilitar TESTSIGNING; não possui certificação WHQL.
5. Desligue o Windows completamente. Reative VirtIO GPU e o backend Native Context DRM to KGSL compatível. Inicie novamente.
6. Confira a aceleração. Caso haja tela preta, desligue a VM, desative VirtIO GPU, inicialize via SimpleFB e restaure o driver anterior ou o backup.

**[Leia o tutorial completo: preparação do disco, configurações, instalação, testes e recuperação](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.pt-BR.md).**

Não execute os daemons root dos dois aplicativos simultaneamente. Nenhum módulo de kernel desconhecido nem biblioteca Android modificada é instalado automaticamente.

## 5. Como confirmar a aceleração

- `dxdiag`: GPU de hardware e Direct3D habilitado.
- `edge://gpu`: composição e WebGL por hardware, sem renderizador de software.
- [Diagnóstico ARM64](https://github.com/K9T7/droidvm-gpu-build/actions/runs/47952464366): verificar CLEAR, D3D11_DRAW, D2D_BLEND e texturas compartilhadas na seção HARDWARE. Passar somente no WARP não é suficiente.

A R12 limita deliberadamente recursos D3D11 incompatíveis para evitar corrupção gráfica. O DxDiag sozinho não comprova que todos os recursos funcionam.

## 6. O que modificamos

| Componente | Alterações |
|---|---|
| Driver Windows | Adaptações A830, integração de correções Direct2D/WinUI/DWM, precisão min10float, atributos inteiros, capacidades gráficas e limpeza de cache |
| Runtime R13 | Negociação dinâmica do pool via feature 7; APK integrado experimental |
| Aplicativo Android | Central gráfica com detecção de hardware e exportação do disco R12 integrado |
| Distribuição | Código com revisões fixadas, checksums, compilação automatizada e documentação |

A v0.1 mantém o runtime original. O APK candidato v0.2 integra CrosVM R13, bibliotecas gfxstream/vnc da R3 e renderizador R5 ao assistente normal. Instalação automática dentro do Windows, outros perfis de GPU e assinatura de produção permanecem no planejamento.

## 7. Créditos, código-fonte e licença

- [BigfootACA](https://github.com/BigfootACA) e [Droid-VM](https://github.com/Droid-VM/DroidVM): criação e desenvolvimento original.
- anonymix007 e equipe Droid-VM: implementação original dos drivers Windows, conforme os créditos herdados.
- [KhanhNguyen9872](https://github.com/KhanhNguyen9872): propostas de correções gráficas decisivas utilizadas na R12 — [Triton](https://github.com/Droid-VM/virtio-d3d11/pull/1), [DXBC-SPIRV](https://github.com/doitsujin/dxbc-spirv/pull/109) e [empacotamento](https://github.com/Gl1ch5/droidvm-win11-gpu-driver/pull/1).
- [K9T7](https://github.com/K9T7): integração, adaptações, testes, empacotamento e documentação do fork.

[Créditos completos](https://github.com/K9T7/DroidVM/blob/universal/docs/CREDITS.md) | [README original](https://github.com/K9T7/DroidVM/blob/universal/docs/UPSTREAM-README.md) | [Código APK](https://github.com/K9T7/DroidVM/tree/universal) | [Código R12](https://github.com/K9T7/droidvm-gpu-build/tree/63df36a26dd114ee37f5b210edb3edc2a3e2cd5f)

As licenças e os direitos autorais originais são preservados. Consulte LICENSE.txt, LICENSING.md e as licenças de cada dependência. Windows não é distribuído neste projeto.

## 8. Compilar ou reportar problemas

Siga o [guia completo](https://github.com/K9T7/DroidVM/blob/universal/docs/INSTALLATION.pt-BR.md) para preparar o ambiente e compilar a branch universal. Para erros exclusivos do fork, utilize [nossas issues](https://github.com/K9T7/DroidVM/issues) (modelos disponíveis). Para problemas reproduzidos no projeto original, utilize as [issues oficiais](https://github.com/Droid-VM/DroidVM/issues). Informe aparelho, GPU, kernel, configuração da VM, versão do APK/driver e resultados dos testes, sem divulgar dados pessoais.

---
[Organização dos repositórios](https://github.com/K9T7/DroidVM/blob/universal/docs/BRANCHES.md) · [Assinatura permanente](https://github.com/K9T7/DroidVM/blob/universal/docs/SIGNING.md) · [Segurança](https://github.com/K9T7/DroidVM/blob/universal/SECURITY.md)
