# Instalação e validação (Português do Brasil)

**Novos usuários da v0.2:** [Instalação simplificada R13](R13.md), sem Termux. O tutorial R12 abaixo continua válido para instalar o driver no Windows.

> **Fork não oficial e experimental.** Leia os [créditos](CREDITS.md) e as [limitações técnicas](UNIVERSAL.md). Não substitua uma VM funcional só para experimentar esta versão.

## Aceleração gráfica no Windows — avanço da R12

**Direct3D com aceleração de hardware está habilitado no ambiente de referência do DroidVM, com Windows 11 ARM64 no REDMAGIC 10S Pro / Adreno 830.** Após a instalação da R12, houve relato de desaparecimento aparente dos artefatos da interface do Windows. Esse é o principal avanço do fork: tornar mais utilizável a aceleração gráfica já desenvolvida pelo projeto original.

O DxDiag de 8 de dezembro de 2026 registrou o adaptador VirtIO como GPU de hardware (PCI 1AF4:1050), driver 20.15.1.9, WDDM 2.0 e DirectDraw, Direct3D e AGP habilitados. Antes da R12, o diagnóstico por pixels já havia aprovado a renderização básica Direct3D 11 na GPU selecionada, mas falhava em Direct2D. A R12 integra as correções de shaders e capacidades propostas por terceiros. Ainda falta repetir o teste completo por pixels após a R12 e verificar os contadores da GPU física. O DxDiag sozinho não comprova execução real de todos os recursos, Direct3D 12 ou decodificação de vídeo. O novo APK e outros modelos de GPU ainda precisam de testes.

## 1. Requisitos

- Android 13 ou superior, aparelho ARM64, acesso root e firmware/kernel com virtualização disponível. O DroidVM original suporta Gunyah, GenieZone e KVM. A presença de um dispositivo em /dev não garante acesso nem funcionamento. Consulte o [guia oficial](https://droid-vm.github.io/en/guide/installation).
- Para o pacote gráfico R12: GPU Qualcomm Adreno e backend nativo DRM to KGSL funcional. O pacote foi desenvolvido para A830; outras Adreno são experimentais. Mali e Xclipse não são suportadas pelo driver R12.
- Windows 11 ARM64 já instalado e inicializável ou mídia legítima da Microsoft para instalação seguindo a documentação original. O APK não inclui Windows.
- Espaço livre para backup da VM, APK e disco auxiliar. Reserve RAM suficiente também para o Android. O ambiente A830 de referência utilizou 4 GiB na VM; não é uma recomendação universal.

## 2. Antes de começar

1. Desligue o Windows completamente. Não use suspensão. Pare todas as VMs e o daemon do aplicativo original nas configurações.
2. Exporte a configuração e copie o disco QCOW2 do Windows e os arquivos de variáveis UEFI para um local seguro, com a VM desligada. Verifique se a cópia pode ser lida. Anote as configurações atuais e a versão do driver.
3. Não desinstale o DroidVM original. O novo identificador é cn.classfun.droidvu; se instalou a compilação anterior, pare o daemon dela e faça backup antes de mudar. Embora o fork tenha outro identificador Android, o isolamento dos daemons root ainda não foi testado. Nunca execute ambos simultaneamente. Não carregue módulos de kernel desconhecidos nem troque bibliotecas nativas de versões diferentes.

## 3. Instalar o APK

1. Baixe o [APK](https://github.com/K9T7/DroidVM/releases/download/v0.1/DroidVM-Universal-v0.1.apk) e [SHA256SUMS.txt](https://github.com/K9T7/DroidVM/releases/download/v0.1/SHA256SUMS.txt) da [release v0.1](https://github.com/K9T7/DroidVM/releases/tag/v0.1). Se continuar usando o DroidVM original, pule a instalação do APK e baixe o [QCOW2 auxiliar R12](https://github.com/K9T7/DroidVM/releases/download/v0.1/Windows-GPU-R12.qcow2).
2. Extraia o ZIP se estiver usando o artefato do CI e compare o SHA-256 do APK com SHA256SUMS.txt. Se usar Termux: `sha256sum DroidVM-Universal-v0.1.apk`. Instale somente o APK verificado. A versão usa assinatura de desenvolvimento; a chave pode variar entre compilações. Não desinstale uma versão funcional para contornar divergência de assinatura.
3. Abra o DroidVM Universal e conclua a configuração original. Conceda root apenas se confiar na compilação. Se o setup falhar, pare o teste.
4. Abra Settings > Graphics Center (Configurações > Central gráfica). Confira GPU, SoC, ARM64, Vulkan, RAM e dispositivos de virtualização visíveis. A exportação é liberada quando ARM64, Adreno e o arquivo incorporado são detectados. Isso não comprova aceleração real.

## 4. Instalar o driver R12 no Windows

1. Toque em Export Windows GPU R12 disk. Salve um **novo** Windows-GPU-R12.qcow2 em Downloads. O aplicativo verifica o hash antes de copiar. Só utilize o arquivo após a mensagem de conclusão.
2. Importe o QCOW2 pelo gerenciador de discos do DroidVM. Na configuração da VM Windows, conecte-o como disco adicional gravável. Não substitua o disco de inicialização nem altere o firmware.
3. Com a VM desligada, mantenha SimpleFB ativo e desative temporariamente VirtIO GPU.
4. Inicie o Windows e abra o PowerShell como administrador:
   ```powershell
   $v = Get-Volume -FileSystemLabel WINGPU_R12
   Get-ChildItem "$($v.DriveLetter):\"
   Start-Process "$($v.DriveLetter):\DroidVM-GPU-Setup.exe" -Verb RunAs
   ```
   Revise as mensagens do instalador. O driver utiliza assinatura de teste, não certificação WHQL. Se houver rejeição da assinatura, não desative outras proteções indiscriminadamente: investigue o erro.
5. Conclua a instalação e desligue completamente. Reative VirtIO GPU com a VM desligada. O ambiente A830 de referência utilizou VirGL, Native Context DRM to KGSL, VNC CPU Copy, GPU Blit Provider desativado, SimpleFB ativo, 4 GiB de RAM na VM e pool DRM2KGSL de 64 MiB. Os nomes das opções variam por versão; esse perfil não foi validado em outros aparelhos. Remova apenas o disco auxiliar se desejar e inicie o Windows.

## 5. Verificar aceleração real

- Execute `dxdiag` e confira o adaptador VirtIO, atributos de GPU de hardware e Direct3D habilitado. O nome Adreno 830 e esses indicadores não provam por si só que a GPU física renderizou corretamente. A memória de vídeo anunciada é virtual. O R12 limita a capacidade D3D11 a FL 11_0; DxDiag pode apresentar 11_1 agregado de outras APIs.
- No Edge, abra `edge://gpu` e confira o renderizador, composição e WebGL por hardware. WARP/renderização por software não conta como sucesso. Direct3D 12 e decodificação de vídeo requerem testes separados.
- O [diagnóstico ARM64](https://github.com/K9T7/droidvm-gpu-build/actions/runs/47952464366), artefato A830-GPU-Test, pode ser transferido por um disco auxiliar ou compartilhamento já funcional, se estiver disponível. Execute `.\A830-GPU-Test.exe` no PowerShell da pasta do executável. Confira a seção HARDWARE (vendor 1af4, device 1050) e os resultados CLEAR, D3D11_DRAW, D2D_BLEND, SHARED_OPEN e SHARED_RETURN. Todos devem passar no hardware, não apenas no WARP.
- Teste menu Iniciar, barra de tarefas, Configurações, Bloco de Notas, desligamento e reinicialização.
- Resultado conhecido: no ambiente A830, o usuário relatou desaparecimento aparente dos artefatos após a R12; DxDiag registrou driver carregado e aceleração habilitada. Ainda falta validar o teste completo de pixels da R12, contadores da GPU física e o novo APK. Não há promessa de desempenho nem compatibilidade universal.

## 6. Recuperação e relatório de erros

Em caso de tela preta, desligue a VM, desative VirtIO GPU e inicialize via SimpleFB. Restaure o driver funcional ou o backup offline do Windows e da configuração. Não force a exclusão do driver em uso. Não abra duas VMs no mesmo disco gravável. Pare o daemon do fork antes de voltar ao original.

Ao reportar um problema, inclua aparelho, chipset/GPU, versão Android/kernel, hipervisor, commit do APK, versão do driver, RAM/configuração da VM, DxDiag, resultado do diagnóstico e logs quando habilitados (C:\ProgramData\DroidVM-GPU\dxvk\umd.log, mesa.log e install.log em C:\ProgramData\DroidVM-GPU). Remova informações pessoais, identificadores e segredos. Use as [issues do fork](https://github.com/K9T7/DroidVM/issues) para modificações nossas e as [issues originais](https://github.com/Droid-VM/DroidVM/issues) para defeitos reproduzíveis no original.

## 7. Compilar pelo código-fonte

Em Linux, instale o ambiente indicado no [README original](https://github.com/Droid-VM/DroidVM#building), com SDK 37, build-tools 34.0.0 e 36.0.0, JDK 21, NDK, CMake 3.22.1, Node 24, Python 3, qemu-utils, dosfstools, mtools, curl e git.
```bash
git clone -b universal --recurse-submodules https://github.com/K9T7/DroidVM.git
cd DroidVM
bash scripts/universal/prepare-r12.sh
./gradlew :app:assembleDebug
```
APK: app/build/outputs/apk/debug/app-debug.apk. O script verifica a revisão exata da R12, o checksum publicado do instalador e a estrutura MBR/FAT32 do QCOW2. O GitHub Actions valida ainda assinatura do APK, identificador e hash do disco. A primeira versão mantém o runtime Android original e não instala a biblioteca R5 modificada automaticamente.

## 8. O que realmente foi feito

O DroidVM original, o motor de virtualização e os drivers fundamentais não foram criados por nós. Integramos as correções de terceiros no driver R12, preservamos os patches anteriores necessários, criamos o painel gráfico e o empacotamento do instalador. Automação da instalação no Windows, integração nativa de outros perfis, assinatura permanente e validação em mais aparelhos ainda fazem parte do planejamento. Consulte [créditos e autoria](CREDITS.md) e [documentação técnica](UNIVERSAL.md).
