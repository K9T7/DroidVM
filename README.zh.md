<h1 align="center">DroidVM Universal</h1>
<p align="center"><strong>在 Android 上运行 Windows ARM64，并使用硬件图形加速</strong></p>
<p align="center"><a href="README.md">Português</a> · <a href="README.en.md">English</a> · 简体中文</p>
<p align="center"><img alt="Android 13+" src="https://img.shields.io/badge/Android-13%2B-3DDC84?style=flat-square"> <img alt="Windows ARM64" src="https://img.shields.io/badge/Windows-ARM64-0078D4?style=flat-square"> <img alt="Adreno 830" src="https://img.shields.io/badge/GPU-Adreno%20830-CC3333?style=flat-square"> <img alt="Experimental" src="https://img.shields.io/badge/Status-Experimental-E5A000?style=flat-square"></p>

本项目是 [DroidVM](https://github.com/Droid-VM/DroidVM) 的非官方分支，专注于 Windows ARM64 虚拟机图形集成。参考设备：**REDMAGIC 10S Pro / Adreno 830 / Gunyah / Crosvm**。

<p align="center"><img src="docs/media/2026-12-09/vulkan-cube-adreno830.webp" alt="Windows ARM64 Vulkan Cube on Adreno 830" width="760"></p>
<p align="center"><sub>R12.2 实机 Vulkan 演示 · <a href="docs/media/2026-12-09/vulkan-cube-demo.mp4">视频</a> · <a href="docs/GPU-VALIDATION.md#media-evidence">完整截图</a></sub></p>

## 下载

**R566 + GPU R13 Unified（20.15.3.0）** · 2026-12-11 参考设备验证

| 步骤 | 文件 |
| --- | --- |
| Android 应用 | **[APK R566](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk)** |
| Windows 图形驱动 | **[R13 Unified QCOW2](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/Windows-GPU-R13-Unified.qcow2)** |

Windows 内可联网时，可直接使用 [Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/r13-unified-native-candidate/DroidVM-GPU-Setup.exe)，无需单独安装 R13.1。

[发布文件](https://github.com/K9T7/DroidVM/releases/tag/r566-reference-runtime) · [APK 校验](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt) · [QCOW2 校验](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/Windows-GPU-R13-Unified.sha256) · [R12.2 恢复](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r12-vulkan-fix2-retry)

> APK 内仍包含旧 R12 安装盘。请使用上面的外部 R13 驱动。已安装 R566 无需重装 APK。

## 安装

需要 Android 13+ ARM64、root、支持硬件虚拟化的内核，以及 Windows 11 ARM64。此项目不提供 Windows 系统镜像。

1. 关闭虚拟机并备份启动盘、UEFI 和配置，停止官方应用的 daemon。
2. 安装 APK，导入 Windows 启动盘；如需网络，创建名称唯一的 gVisor bridge，启用 NAT 和 DHCP。
3. 关闭虚拟机，选择 SimpleFB，将 QCOW2 作为第二块磁盘添加。
4. 在 Windows 中打开 WINGPU_R13，以管理员身份运行 DroidVM-GPU-Setup.exe。
5. 完全关闭 Windows，启用 VirtIO GPU / Native Context DRM-KGSL，然后启动。

[完整英文教程](docs/INSTALLATION.en.md) · [葡萄牙语教程](docs/INSTALLATION.md)。若已经永久注册 R13.1，请先回滚该组件。

## 验证结果

| 功能 | 状态 |
| --- | --- |
| Windows ARM64 / 网络 | 参考设备验证通过 |
| OpenGL WGL | ✅ R13 Zink/Turnip |
| OpenGL ES 1.1 / 2、EGL 1.4 | ✅ R13 渲染、像素读取及交换；报告 ES 3.2 |
| OpenCL | ✅ R13 自动发现，256/256 计算正确 |
| Vulkan | ✅ R12.2 Vulkan 1.4.358 演示；R13 后端确认 |
| D3D11 / Direct2D | ✅ R12.1 像素测试；R13 待复测 |
| D3D12 | ⚠️ R12.2 FL 11_0/11_1 创建设备；渲染待测 |
| x64/x86 应用、游戏及其他 GPU | 待验证 |

实验性测试签名驱动，非 WHQL。四项 ARM64 API 测试通过不代表完整 API 一致性认证。

[详细验证](docs/GPU-VALIDATION.md) · [文档中心](docs/README.md) · [技术参考](docs/REFERENCE-R566.md) · [更新记录](CHANGELOG.md) · [问题反馈](https://github.com/K9T7/DroidVM/issues)

原始 DroidVM 及相关项目的贡献者与许可证均予保留。[致谢](docs/CREDITS.md) · [GPL](LICENSE.txt) · [许可说明](LICENSING.md)。
