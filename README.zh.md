<h1 align="center">DroidVM Universal</h1>
<p align="center"><strong>在 Android 上运行 Windows ARM64，并使用硬件图形加速</strong></p>
<p align="center"><a href="README.md">Português</a> · <a href="README.en.md">English</a> · 简体中文</p>
<p align="center"><img alt="Android 13+" src="https://img.shields.io/badge/Android-13%2B-3DDC84?style=flat-square"> <img alt="Windows ARM64" src="https://img.shields.io/badge/Windows-ARM64-0078D4?style=flat-square"> <img alt="Adreno 830" src="https://img.shields.io/badge/GPU-Adreno%20830-CC3333?style=flat-square"> <img alt="Validated reference" src="https://img.shields.io/badge/Status-15%2F15%20Validated-2E8B57?style=flat-square"></p>

本项目是 [DroidVM](https://github.com/Droid-VM/DroidVM) 的非官方分支，专注于 Windows ARM64 虚拟机图形集成。参考设备：**REDMAGIC 10S Pro / Adreno 830 / Gunyah / Crosvm**。

<p align="center"><img src="docs/media/2026-12-09/vulkan-cube-adreno830.webp" alt="Windows ARM64 Vulkan Cube on Adreno 830" width="760"></p>
<p align="center"><sub>R12.2 实机 Vulkan 演示 · <a href="docs/media/2026-12-09/vulkan-cube-demo.mp4">视频</a> · <a href="docs/GPU-VALIDATION.md#media-evidence">完整截图</a></sub></p>

## 下载

**R566 + GPU R15.3 Unified（20.15.5.0）** · 2026-12-11 参考设备验证

| 步骤 | 文件 |
| --- | --- |
| Android 应用 | **[APK R566](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/DroidVM-R566-R13-reference.apk)** |
| Windows 图形驱动 | **[R15.3 Unified QCOW2](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/Windows-GPU-R15.3-Unified.qcow2)** |

Windows 内可联网时，可直接使用 [Setup.exe](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/DroidVM-GPU-Setup.exe)，无需旧版驱动或修复脚本。已安装并正常运行 20.15.5.0 时无需重装。

[GPU 发布文件](https://github.com/K9T7/droidvm-gpu-build/releases/tag/r15.3-unified-validation) · [APK 校验](https://github.com/K9T7/DroidVM/releases/download/r566-reference-runtime/SHA256SUMS.txt) · [QCOW2 校验](https://github.com/K9T7/droidvm-gpu-build/releases/download/r15.3-unified-validation/SHA256SUMS.txt)

> APK 内仍包含旧 R12 安装盘。请使用上面的外部 R15.3 驱动。已安装 R566 无需重装 APK。

## 安装

需要 Android 13+ ARM64、root、支持硬件虚拟化的内核，以及 Windows 11 ARM64。此项目不提供 Windows 系统镜像。

1. 关闭虚拟机并备份启动盘、UEFI 和配置，停止官方应用的 daemon。
2. 安装 APK，导入 Windows 启动盘；如需网络，创建名称唯一的 gVisor bridge，启用 NAT 和 DHCP。
3. 关闭虚拟机，选择 SimpleFB，将 QCOW2 作为第二块磁盘添加。
4. 在 Windows 中打开 WINGPU_R153，以管理员身份运行 DroidVM-GPU-Setup.exe。
5. 完全关闭 Windows，启用 VirtIO GPU / Native Context DRM-KGSL，然后启动。

[完整英文教程](docs/INSTALLATION.en.md) · [葡萄牙语教程](docs/INSTALLATION.md)。旧版本仅保留用于历史记录和复现。

## 验证结果

| 功能 | 状态 |
| --- | --- |
| Windows ARM64 / 网络 | 参考设备验证通过 |
| Vulkan 1.4.358 | ✅ ARM64、x64、x86；系统自动发现、256/256 |
| OpenCL | ✅ ARM64、x64、x86；GPU 计算 256/256 |
| OpenGL WGL | ✅ ARM64、x64、x86；Zink/Turnip |
| OpenGL ES 1.1 / 2、EGL 1.4 | ✅ 三种架构渲染、像素读取及交换；报告 ES 3.2 |
| D3D11 / Direct2D | ✅ R12.1 像素测试；当前版本待复测 |
| D3D12 | ⚠️ R12.2 FL 11_0/11_1 创建设备；渲染待测 |
| 游戏、持续性能及其他 GPU | 待验证 |

R15.3 为参考设备推荐稳定版本；在同一参考设备的两台独立虚拟机上均完成 **15/15** 测试，退出码均为 0：首次使用相同 R15.1 驱动，第二次全新安装 R15.3。测试签名，非 WHQL。回滚、长期稳定性和完整 API 一致性仍待验证。

[详细验证](docs/GPU-VALIDATION.md) · [R15.3 日志](https://github.com/K9T7/droidvm-gpu-build/blob/e9c7ff44e96f1df8cd005ae6750a4aa8e45bc7c1/docs/VALIDATION-R15.3.md) · [文档中心](docs/README.md) · [技术参考](docs/REFERENCE-R566.md) · [更新记录](CHANGELOG.md) · [问题反馈](https://github.com/K9T7/DroidVM/issues)

原始 DroidVM 及相关项目的贡献者与许可证均予保留。[致谢](docs/CREDITS.md) · [GPL](LICENSE.txt) · [许可说明](LICENSING.md)。
