# R566 — instalação, rede e recuperação

## Antes de instalar

- Android ARM64 13+, root e um hipervisor compatível. O perfil de GPU deste fork é experimental para Adreno 830.
- Faça backup do Windows QCOW2, UEFI e configuração com a VM desligada.
- Pare o daemon oficial antes de executar o fork. O pacote cn.classfun.droidvr é separado; não desinstale o oficial. Não execute dois daemons root simultaneamente.
- O APK tem assinatura de desenvolvimento. Não desinstale um app com dados para contornar um erro de assinatura.

## Download

Use o [APK verificado da build 48192759768](https://github.com/K9T7/DroidVM/actions/runs/48192759768/artifacts/16233021216) ou o arquivo `DroidVM-R566-R13-reference.apk` com `SHA256SUMS.txt` na [release R566](https://github.com/K9T7/DroidVM/releases/tag/r566-reference-runtime), quando publicado.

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

Se já instalado, mantenha o driver existente. Para instalar em um novo guest ARM64:

1. Exporte o disco auxiliar no Graphics Center ou baixe o [instalador e hashes da release R12](https://github.com/K9T7/droidvm-gpu-build/releases/tag/wingpu-a830-48029114197).
2. Com a VM desligada, anexe o disco auxiliar sem substituir o disco de boot. Temporariamente use SimpleFB e desative VirtIO GPU para instalação.
3. Execute DroidVM-GPU-Setup.exe como administrador. O driver é test-signed, não WHQL. A instalação pode requerer TESTSIGNING.
4. Desligue o guest, reative VirtIO GPU e o backend compatível de contexto nativo DRM/KGSL.
5. Teste com dxdiag e [A830-GPU-Test](https://github.com/K9T7/droidvm-gpu-build/actions/runs/47952464366/artifacts/16119358718). Um resultado WARP/software não valida renderização de hardware.

## Recuperação

Se a interface gráfica falhar, volte para SimpleFB e use o desinstalador R12 ou restaure o backup. Não reinicie o celular nem modifique módulos do kernel apenas para corrigir a rede. O daemon grava `/data/data/cn.classfun.droidvr/cache/daemon.log`; os logs individuais usam `cache/console_<vm_id>_stdio.log`. Remova informações privadas antes de enviar logs ao [issue tracker](https://github.com/K9T7/DroidVM/issues).

## Compilar

A build oficial do fork é `.github/workflows/build.yml`, acionada manualmente. Ela usa submódulos fixos, JDK 21, Android SDK/NDK, Node na versão indicada em webui/.node-version, Python e ferramentas qemu-utils/dosfstools/mtools. Prepara R12, baixa a entrada R566 e valida os hashes antes de compilar. Uma simples build Gradle sem esse preparo **não** produz o APK R13 equivalente.
