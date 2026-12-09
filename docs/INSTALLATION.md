# R566 — instalação, rede e recuperação

> **R12.1 disponível — instalação corrigida e confirmada pelo usuário do REDMAGIC 10S Pro.** Use o [QCOW2 corrigido](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/Windows-GPU-R12.qcow2) nas novas instalações. O erro de certificado 0x80070005 foi tratado sem alterar o driver assinado. O APK R566 permanece intacto e ainda contém o instalador antigo no Graphics Center: não o exporte para uma nova instalação. Testes gráficos completos ainda pendentes.


## Antes de instalar

- Android ARM64 13+, root e um hipervisor compatível. O perfil de GPU deste fork é experimental para Adreno 830.
- Faça backup do Windows QCOW2, UEFI e configuração com a VM desligada.
- Pare o daemon oficial antes de executar o fork. O pacote cn.classfun.droidvr é separado; não desinstale o oficial. Não execute dois daemons root simultaneamente.
- O APK tem assinatura de desenvolvimento. Não desinstale um app com dados para contornar um erro de assinatura.

## Download

Use o [APK verificado da build 48192759768](https://github.com/K9T7/DroidVM/actions/runs/48192759768/artifacts/16233021216) ou o arquivo `DroidVM-R566-R13-reference.apk` com `SHA256SUMS.txt` na [release R566](https://github.com/K9T7/DroidVM/releases/tag/r566-reference-runtime), ou [baixe o APK diretamente](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk).

Termux:

```sh
gh run download 48192759768 -R K9T7/DroidVM -n DroidVM-R566-R13-reference -D /sdcard/Download/DroidVM-R566
cd /sdcard/Download/DroidVM-R566
sha256sum -c SHA256SUMS.txt
```

## Rede: solução testada no aparelho de referência

1. Termine a configuração do app. Crie uma nova rede em Networks, tipo gVisor bridge, nome de bridge exclusivo (ex.: dvbr13), NAT e DHCP.
2. Inicie a rede separadamente. Associe-a à VM desligada e inicie a VM.
3. Se aparecer VM start was not admitted; reload state before retrying, remova a interface da VM temporariamente. Se ela iniciar, revise a configuração de rede e crie outra bridge exclusiva.
4. No Windows, teste a conexão. A rede gVisor e internet foram confirmadas pelo usuário; o motivo exato da falha da interface anterior não foi determinado.

## Windows R12

Se o driver R12 já está instalado, mantenha-o. Para uma nova instalação, faça backup da VM desligada, desative temporariamente VirtIO GPU e use SimpleFB para ter uma tela funcional durante a instalação.

### Método A — Windows com internet

1. Inicie a VM Windows ARM64 e abra Edge ou outro navegador **dentro do Windows**, não no Android.
2. Baixe [DroidVM-GPU-Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/DroidVM-GPU-Setup.exe) para Downloads. Consulte também os [hashes da release R12.1](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/SHA256SUMS.txt).
3. No Explorador de Arquivos, abra Downloads, clique com o botão direito no instalador e selecione Executar como administrador.

### Método B — sem internet no Windows (QCOW2 pronto para download)

1. Baixe [Windows-GPU-R12.qcow2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/Windows-GPU-R12.qcow2) no Android. Use apenas a versão R12.1.
2. Salve o arquivo na pasta Download ou outra pasta acessível. Confira o [SHA-256](https://github.com/K9T7/droidvm-gpu-build/releases/download/r12-installer-fix1/SHA256SUMS.txt) se baixou a imagem. O disco contém o instalador R12.1 e não é uma imagem de boot do Windows.
3. Importe o arquivo no gerenciador **Disks**. Nas configurações de armazenamento da VM, adicione-o como disco secundário, mantendo o disco de boot do Windows intacto.
4. Inicie o Windows. Abra o Explorador de Arquivos > Este Computador > **WINGPU_R12**. Clique com o botão direito em `DroidVM-GPU-Setup.exe` e escolha Executar como administrador.
5. Alternativamente, abra PowerShell no Windows e execute:

```powershell
$v = Get-Volume -FileSystemLabel WINGPU_R12 -ErrorAction Stop
if (-not $v.DriveLetter) { throw "O disco auxiliar precisa de uma letra de unidade." }
$exe = "$($v.DriveLetter):\DroidVM-GPU-Setup.exe"
Start-Process -FilePath $exe -Verb RunAs -Wait
```

Se o volume não aparecer, verifique se o QCOW2 foi anexado e reconhecido no Gerenciamento de Disco. Não inicialize, formate ou modifique o disco de boot.

### Depois de instalar (ambos os métodos)

- O driver é test-signed, não WHQL. O instalador verifica o pacote no Driver Store e trata TESTSIGNING quando necessário. Em caso de falha, mantenha SimpleFB e consulte C:\ProgramData\DroidVM-GPU\install.log. Desligue completamente, não use Reiniciar.
- Desligue o Windows completamente. Reative VirtIO GPU e o backend compatível Native Context DRM/KGSL. Inicie novamente.
- Verifique com dxdiag e [A830-GPU-Test](https://github.com/K9T7/droidvm-gpu-build/actions/runs/47952464366/artifacts/16119358718). Um resultado WARP/software não valida renderização de hardware.

O EXE isolado baixado no Android não pode ser executado no Android. Se preferir, use uma pasta compartilhada já funcional para copiá-lo ao guest; o método B evita depender dessa configuração.

## Recuperação

Se a interface gráfica falhar, volte para SimpleFB e use o desinstalador R12 ou restaure o backup. Não reinicie o celular nem modifique módulos do kernel apenas para corrigir a rede. O daemon grava `/data/data/cn.classfun.droidvr/cache/daemon.log`; os logs individuais usam `cache/console_<vm_id>_stdio.log`. Remova informações privadas antes de enviar logs ao [issue tracker](https://github.com/K9T7/DroidVM/issues).

## Compilar

A build oficial do fork é `.github/workflows/build.yml`, acionada manualmente. Ela usa submódulos fixos, JDK 21, Android SDK/NDK, Node na versão indicada em webui/.node-version, Python e ferramentas qemu-utils/dosfstools/mtools. Prepara R12, baixa a entrada R566 e valida os hashes antes de compilar. Uma simples build Gradle sem esse preparo **não** produz o APK R13 equivalente.
