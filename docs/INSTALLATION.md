# Instalação do DroidVM — R566 + host R13 + R13 Unified

Este guia separa a instalação do aplicativo Android, o Windows e o driver gráfico. **Não é necessário um PC** se você já tem um Windows ARM64 inicializável ou consegue prepará-lo pelo fluxo upstream. A imagem do Windows não é distribuída aqui.

## 1. Antes de começar

- Aparelho ARM64 com Android 13+, root funcional, Gunyah/kernel compatíveis. REDMAGIC 10S Pro (Adreno 830) é o único aparelho validado para esta configuração.
- Faça backup com a VM desligada: disco de boot QCOW2, UEFI e configuração. Tenha espaço suficiente para o backup e para o Windows.
- Se usa root temporário, reiniciar o celular pode perdê-lo. Não reinicie o Android para instalar o driver.
- Pare a VM e o daemon do DroidVM oficial antes de iniciar o fork. O fork tem pacote cn.classfun.droidvr separado; não desinstale o original ou apague dados para resolver conflito de assinatura.

### Baixe os arquivos certos

| Arquivo | Função |
|---|---|
| [DroidVM-R566-R13-reference.apk](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk) | Instalar no Android |
| [Windows-GPU-R13-Unified.qcow2 — R13 Unified](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/Windows-GPU-R13-Unified.qcow2) | Disco auxiliar para instalar o driver offline |
| [DroidVM-GPU-Setup.exe — R13 Unified](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/DroidVM-GPU-Setup.exe) | Alternativa, se o Windows já tem internet |

O APK contém o antigo disco R12 no Graphics Center: **não use a exportação embutida para uma instalação nova**. O QCOW2 externo contém somente o instalador, não o Windows. O arquivo runtime.tar.gz é insumo de compilação, não deve ser instalado. Não precisa baixar o EXE se usar o QCOW2.

Verificação opcional, mas recomendada no Termux (download em Download; nomes devem coincidir):

```sh
termux-setup-storage
cd ~/storage/downloads
sha256sum DroidVM-R566-R13-reference.apk Windows-GPU-R13-Unified.qcow2
```

Compare os valores de cada arquivo:

- APK: `62666974f5eb94cf0b2ff23d4bc140bc2e174f2c3b61e0fba700986bcb89cceb`
- QCOW2 R13 Unified: `3343ea663507e209944be0faab36af48a186720ed2a4eceaf30d8da9a314df3f`

Se forem diferentes, não instale. [Hashes oficiais do APK](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt) · [Hashes do pacote R13 Unified](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/SHA256SUMS.txt).

## 2. Preparar o Windows ARM64

**Se já tem Windows funcionando:** instale o APK R566 no Android e conclua a configuração do app/daemon. Em Disks, importe seu disco Windows, configure uma VM com a UEFI e os parâmetros compatíveis do ambiente anterior. Use um backup antes de migrar. Nunca use o mesmo disco gravável em duas VMs simultaneamente.

**Se ainda não tem Windows:** obtenha mídia oficial ARM64 da [Microsoft](https://www.microsoft.com/software-download/windows11arm64) e siga o [guia upstream do DroidVM](https://github.com/Droid-VM/DroidVM/wiki) para criar o disco de boot, configurar UEFI e instalar o Windows com os drivers de armazenamento/entrada adequados. O pacote GPU não instala o sistema operacional; esta etapa depende da configuração do aparelho e não foi revalidada do zero com o APK R566. Comece em SimpleFB, com VirtIO GPU desativado, até ter um Windows funcional.

A configuração observada no aparelho de referência usou cerca de 8 GB de RAM para a VM. Ajuste a RAM e CPUs conforme seu aparelho e deixe recursos para o Android; não copie essa quantidade para aparelhos com pouca RAM.

## 3. Configurar a internet

1. No app, abra Networks e crie uma rede do tipo **gVisor bridge**.
2. Defina um nome exclusivo, por exemplo dvbr13. Habilite NAT e DHCP.
3. Inicie a rede. Com a VM desligada, associe a interface a essa rede.
4. Inicie a VM e teste o navegador no Windows.

Se aparecer `VM start was not admitted; reload state before retrying`, desligue a VM, remova temporariamente a interface de rede e tente iniciar. Se funcionar, recrie a bridge exclusiva e associe novamente. A causa exata da falha anterior não foi determinada. Sem internet, continue pelo método B.

## 4. Preparar a instalação do driver R13 Unified

<a id="windows-r12"></a>

Se o driver atual já for 20.15.3.0 e funcionar, pule para a verificação. Para R12/R12.1/R12.2 ou instalação nova:

1. Desligue o Windows completamente.
2. Nas configurações gráficas da VM, selecione **SimpleFB** e desative VirtIO GPU temporariamente.
3. Escolha **apenas um** dos métodos abaixo. Ambos instalam o mesmo pacote R13 Unified. Não remova os drivers antigos preventivamente. Não é necessário instalar R13.1 separadamente. Se registrou permanentemente o sidecar R13.1, faça o rollback dele antes.

### Método A — Windows com internet

1. Inicie o Windows em SimpleFB.
2. No navegador **dentro do Windows**, baixe [Setup.exe R13 Unified](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/DroidVM-GPU-Setup.exe).
3. Abra Downloads no Explorador, clique com o botão direito em DroidVM-GPU-Setup.exe e selecione **Executar como administrador**. Confirme a elevação.
4. Aguarde o resultado do instalador. Se falhar, vá à seção de recuperação.

### Método B — offline, usando o disco auxiliar

1. No Android, baixe o [QCOW2 R13 Unified](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/Windows-GPU-R13-Unified.qcow2).
2. Com a VM desligada, importe esse arquivo em **Disks**.
3. Abra as configurações de armazenamento da VM e adicione o disco auxiliar como **segundo disco**, sem remover ou substituir o disco Windows.
4. Inicie a VM em SimpleFB. No Windows, abra Explorador > Este Computador > **WINGPU_R13**.
5. Clique com o botão direito em DroidVM-GPU-Setup.exe e selecione **Executar como administrador**.

Alternativa em PowerShell dentro do Windows:

```powershell
$v = Get-Volume -FileSystemLabel WINGPU_R13 -ErrorAction Stop
if (-not $v.DriveLetter) { throw "O disco auxiliar precisa de uma letra." }
$exe = "$($v.DriveLetter):\DroidVM-GPU-Setup.exe"
if (-not (Test-Path $exe)) { throw "Instalador nao encontrado." }
$p = Start-Process -FilePath $exe -Verb RunAs -Wait -PassThru
"Installer exit code: $($p.ExitCode)"
```

Se WINGPU_R13 não aparecer, confira se anexou o QCOW2 correto. Não formate, inicialize ou altere o disco de boot.

## 5. Ativar a GPU

O driver é assinado para teste, não WHQL; o instalador trata a configuração de teste quando necessário. Se o instalador falhar, mantenha SimpleFB e consulte o log; não force assinatura nem desative proteções do Android.

1. Após instalação bem-sucedida, **desligue** o Windows pelo menu Iniciar (não escolha Reiniciar). Espere a VM parar.
2. Nas configurações da VM, reative **VirtIO GPU** e o backend **Native Context DRM/KGSL** compatível com Adreno 830. Não confunda o backend nativo com SimpleFB. Use o perfil compatível disponível no app.
3. Inicie o Windows. O disco auxiliar pode ser retirado da configuração com a VM desligada após a instalação; mantenha o disco de boot.

## 6. Verificar a instalação

No PowerShell dentro do Windows:

```powershell
Get-CimInstance Win32_VideoController |
  Format-Table Name, DriverVersion, Status -AutoSize
```

Esperado: Qualcomm Adreno 830 (DroidVM, unofficial build), 20.15.3.0, Status OK. O adaptador básico Microsoft pode aparecer adicionalmente. Execute dxdiag > Exibir; a R12.2 reportava WDDM 2.0, nível máximo 11_1 e DDI 12, a confirmar na R13. Não confunda DDI 12 com Feature Level 12_0.

Para verificar Direct3D 11, baixe [A830-GPU-Test.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/a830-gpu-test-v1/A830-GPU-Test.exe) dentro do Windows e execute. Confira o bloco HARDWARE (não apenas WARP). Resultados de pixels da R12.1 estão no [relatório](GPU-VALIDATION.md).

Para Vulkan, use as ferramentas Windows ARM64 do [Vulkan SDK](https://vulkan.lunarg.com/sdk/home) (opcional; não substitua o driver). Execute vulkaninfo --summary ou vulkaninfoSDK.exe --summary, conforme o nome disponível, e vkcube.exe. Esperado: Adreno 830 / Mesa Turnip / Vulkan 1.4.358 e cubo renderizado. A instalação de SDK não é necessária para rodar o Windows normalmente. O SDK foi usado como ferramenta de diagnóstico; não configure overrides de ICD para simular sucesso.

### Validar as APIs instaladas (ARM64)

No PowerShell 7 ARM64 nativo normal, com VirtIO GPU ativa:

~~~powershell
cd "$env:ProgramFiles\DroidVM-GPU-R13\probes"
foreach ($t in 'OpenCL','OpenGL','GLES1','GLES2') {
    pwsh -NoProfile -File .\Test-Unified.ps1 -Test $t
}
~~~

Resultados esperados: `SYSTEM_OPENCL_REGISTERED_PASS`, `OPENCL_GPU_COMPUTE_PASS 256/256 values`, `SYSTEM_OPENGL_WGL_PASS`, `PASS --gles1`, `PASS --gles2` e `EXIT_CODE=0` em cada teste. ES 3.2 é versão reportada, não conformidade completa. Não é necessário disco auxiliar de testes.

Para copiar o resumo dos quatro logs:

~~~powershell
& {
    Get-CimInstance Win32_VideoController |
        Format-List Name,DriverVersion,Status | Out-String
    foreach ($t in 'OpenCL','OpenGL','GLES1','GLES2') {
        "========== $t =========="
        Get-Content "$env:TEMP\DroidVM-R13-$t.txt" |
            Select-String 'PASS|FAIL|EXIT_CODE|GL_RENDERER|GL_VERSION|GPU=|RGBA='
    }
} | Out-String -Width 300 | Set-Clipboard
~~~

[Registro técnico](https://github.com/K9T7/droidvm-gpu-build/blob/gpu-3d-build/docs/VALIDATION-R13.md).

## 7. Recuperação e problemas comuns

| Problema | Ação |
|---|---|
| Instalação falha | Mantenha SimpleFB; veja C:\ProgramData\DroidVM-GPU\install.log |
| Tela preta/crash após ativar GPU | Desligue a VM, volte para SimpleFB, restaure o backup ou use procedimento de recuperação apropriado |
| Versão anterior continua ativa | Confira se executou o pacote externo R13 Unified; verifique o log e desligue completamente. Não remova todos os drivers à força |
| R13 não funciona no seu aparelho | Desligue, selecione SimpleFB, inicie e desinstale somente R13 Unified pelo painel de aplicativos (rollback ainda não testado no aparelho). Restaure o backup se necessário. [R12.2 anterior](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-vulkan-fix2-retry) está disponível; executar instalador antigo sozinho não garante downgrade |
| Não há internet | Use o método B e revise gVisor |
| Não há OpenCL ou WGL | Confirme 20.15.3.0 e PowerShell ARM64 nativo; execute os testes acima. Não substitua DLLs do sistema |

Logs Android: `/data/data/cn.classfun.droidvr/cache/daemon.log` e `cache/console_<vm_id>_stdio.log`. Remova dados pessoais antes de enviar logs em [Issues](https://github.com/K9T7/DroidVM/issues).

## 8. Compilação (desenvolvedores)

A build do APK R566 usa [.github/workflows/build.yml](../.github/workflows/build.yml), submódulos fixos, JDK 21, Android SDK/NDK, Node (webui/.node-version), Python e qemu-utils/dosfstools/mtools. Prepara o disco histórico R12 embutido e baixa o runtime R566 com verificação de hashes. Uma build Gradle simples não reproduz a integração R13. A atualização externa R13 Unified não modifica o APK. [Código exato](https://github.com/K9T7/droidvm-gpu-build/tree/50c0c1a98937b3b7277038cc73a3a118656b00d1) · [CI](https://github.com/K9T7/droidvm-gpu-build/actions/runs/48685383341). [Referência técnica](REFERENCE-R566.md).
