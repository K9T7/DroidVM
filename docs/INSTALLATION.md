# Instalação — R566 + host R13 + GPU R16.2 Unified

**Versão recomendada:** R16.2, driver 20.16.2.0. REDMAGIC 10S Pro (Adreno 830) é o aparelho de referência. Android ARM64 13+, root, Gunyah/kernel compatíveis e Windows 11 ARM64 com carregadores Vulkan/OpenCL do sistema são necessários. Não distribuimos a imagem Windows.

1. Desligue a VM e faça backup do disco de boot, UEFI e configuração. Pare o daemon oficial antes de iniciar o fork. Não reinicie o Android se o root é temporário.
2. Instale o [APK R566](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk) (cn.classfun.droidvr, assinatura de desenvolvimento). Se já instalado, não reinstale.
3. Importe o disco Windows ARM64 e UEFI/configuração compatível. Para instalar o Windows, use [mídia oficial ARM64](https://www.microsoft.com/software-download/windows11arm64) e [wiki upstream](https://github.com/Droid-VM/DroidVM/wiki). Nunca conecte o mesmo disco gravável a duas VMs ativas.
4. Para internet, crie uma gVisor bridge exclusiva com NAT e DHCP, inicie e conecte com a VM desligada.
5. Para instalar o driver numa VM limpa, desligue, selecione **SimpleFB** e anexe o [QCOW2 R16.2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r16.2-d3d-experimental/Windows-GPU-R16.2-Experimental.qcow2) como disco secundário. No Windows, abra **WINGPU_R162** e execute **DroidVM-GPU-Setup.exe** como administrador. Alternativa: [EXE](https://github.com/K9T7/droidvm-gpu-build/releases/download/r16.2-d3d-experimental/DroidVM-GPU-Setup.exe). O instalador é offline, não exige versões anteriores.
6. Após sucesso, desligue completamente o Windows e selecione **VirtIO GPU / Native Context DRM-KGSL**. Inicie. Esperado: Adreno 830, driver 20.16.2.0, Status OK.

**Se 20.16.2.0 já funciona, não reinstale.** Use os diagnósticos instalados. O instalador R16.2 exige uma VM sem pacote VirtIO GPU anterior; não atualize diretamente. Preserve a VM antiga e o backup. Não use o R12 embutido no Graphics Center do APK.

## Testar

Com VirtIO GPU ativa, abra a pasta probes (Program Files\DroidVM-GPU-R162\probes) e execute **Test-Direct3D.ps1** e **Test-Unified.ps1** no PowerShell ARM64 nativo, sem administrador, com política de execução apropriada para a sessão. Esperado: 27 resultados PASS, EXIT_CODE=0. Logs em %TEMP%\DroidVM-R162-Direct3D.txt e %TEMP%\DroidVM-R162-Regression.txt. [Evidência](https://github.com/K9T7/droidvm-gpu-build/blob/gpu-3d-build/docs/VALIDATION-R16.2.md).

## Recuperação e limites

Se falhar, volte a SimpleFB, consulte C:\ProgramData\DroidVM-GPU\install.log e restaure o backup. Desinstalação apenas em SimpleFB; rollback ainda não testado. Se a VM não iniciar após alteração de rede, retire a NIC temporariamente e recrie a bridge. Driver assinado para teste, não WHQL; jogos, conformidade completa e estabilidade prolongada pendentes. A instalação limpa reportada da R16.2 passou nos 27 testes.

[Hashes GPU](https://github.com/K9T7/droidvm-gpu-build/releases/download/r16.2-d3d-experimental/SHA256SUMS.txt) · [Hashes APK](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt) · [English](INSTALLATION.en.md) · [Validação](GPU-VALIDATION.md).
