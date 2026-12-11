# Instalação — R566 + host R13 + GPU R15.3 Unified

**Versão recomendada:** R15.3, driver 20.15.5.0. REDMAGIC 10S Pro (Adreno 830) é o aparelho de referência. Android ARM64 13+, root, Gunyah/kernel compatíveis e Windows 11 ARM64 com carregadores Vulkan/OpenCL do sistema são necessários. Não distribuimos a imagem Windows.

1. Desligue a VM e faça backup do disco de boot, UEFI e configuração. Pare o daemon oficial antes de iniciar o fork. Não reinicie o Android se o root é temporário.
2. Instale o [APK R566](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk) (cn.classfun.droidvr, assinatura de desenvolvimento). Se já instalado, não reinstale.
3. Importe o disco Windows ARM64 e UEFI/configuração compatível. Para instalar o Windows, use [mídia oficial ARM64](https://www.microsoft.com/software-download/windows11arm64) e [wiki upstream](https://github.com/Droid-VM/DroidVM/wiki). Nunca conecte o mesmo disco gravável a duas VMs ativas.
4. Para internet, crie uma gVisor bridge exclusiva com NAT e DHCP, inicie e conecte com a VM desligada.
5. Para instalar o driver numa VM limpa, desligue, selecione **SimpleFB** e anexe o [QCOW2 R15.3](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/Windows-GPU-R15.3-Unified.qcow2) como disco secundário. No Windows, abra **WINGPU_R153** e execute **DroidVM-GPU-Setup.exe** como administrador. Alternativa: [EXE](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/DroidVM-GPU-Setup.exe). O instalador é offline, não exige versões anteriores.
6. Após sucesso, desligue completamente o Windows e selecione **VirtIO GPU / Native Context DRM-KGSL**. Inicie. Esperado: Adreno 830, driver 20.15.5.0, Status OK.

**Se 20.15.5.0 já funciona, não reinstale:** R15.3 contém o mesmo driver assinado. Baixe apenas [diagnósticos ZIP](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/DroidVM-R15.3-Probes.zip) e extraia. Para versões R13/R14.2 anteriores, preserve backup; upgrade e rollback da R15.3 ainda não foram validados. Não use o R12 embutido no Graphics Center do APK.

## Testar

Com VirtIO GPU ativa, abra a pasta probes do instalador (Program Files\DroidVM-GPU-R151\probes) ou do ZIP, execute **Test-GPU.cmd** sem administrador. PowerShell nativo 5.1 ou 7. Esperado: 15 resultados PASS, EXIT_CODE=0. Log em %TEMP%\DroidVM-R153.txt. [Evidência](https://github.com/K9T7/droidvm-gpu-build/blob/184e0c3ef6d6327d57a7b82df17b6123aea21026/docs/VALIDATION-R15.3.md).

## Recuperação e limites

Se falhar, volte a SimpleFB, consulte C:\ProgramData\DroidVM-GPU\install.log e restaure o backup. Desinstalação apenas em SimpleFB; rollback ainda não testado. Se a VM não iniciar após alteração de rede, retire a NIC temporariamente e recrie a bridge. Driver assinado para teste, não WHQL; jogos, D3D atual, conformidade completa e estabilidade prolongada pendentes. R15.1 foi instalada numa VM limpa; R15.3 foi validada com os diagnósticos sobre os mesmos binários. O próprio EXE R15.3 ainda requer teste de instalação limpa.

[Hashes GPU](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/SHA256SUMS.txt) · [Hashes APK](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt) · [English](INSTALLATION.en.md) · [Validação](GPU-VALIDATION.md).
