# OCP Repository

[English](README.md) · [简体中文](README.zh-CN.md)

为 [OCP](https://github.com/openharmony-command-package/ocp) 提供 OpenHarmony 命令行工具配方。本仓库维护工具版本、下载来源、校验值、组装脚本与发布者信息。

本仓库是 **core** 仓库，包发布者为 **RicherFu**。OCP 应用、CLI 和打包工具在独立的 [OCP 仓库](https://github.com/openharmony-command-package/ocp) 中维护。

## 支持的工具

| 工具 | 当前版本 | 命令 | 上游项目 |
| --- | --- | --- | --- |
| Zig | 0.17.0 | `zig` | [openharmony-zig/zig-patch](https://github.com/openharmony-zig/zig-patch/releases/tag/0.17.0) |

Zig 配方覆盖 `arm64-v8a`、`x86_64` 和 `armeabi-v7a`。当前设备验证覆盖 DevEco ARM64 2in1 模拟器上的安装、更新、卸载与 PTY 编译。其他架构已固定下载元数据，尚未通过设备验证。另保留 ARM64 的 0.16.0 配方用于升级测试。

## 使用仓库

注册维护者提供的已部署软件包索引，再安装工具：

```sh
ocp tap add core <仓库索引地址>
ocp update
ocp install core/zig
zig version
```

Git 地址不是可安装的软件包索引。本仓库目前尚未提供公开托管的索引地址。工具包不包含 UI，并配置为安装后不新增桌面图标。

## 参与贡献

配方位于 `installer/<tool>/`，包含 `component.json`、`assemble.sh` 和可选的历史版本配方。可以先在本地校验元数据：

```sh
python3 scripts/validate.py --root .
```

新增工具、更新版本、构建、签名和发布流程见 [贡献指南](CONTRIBUTING.zh-CN.md)。二进制、构建产物、缓存和签名材料不提交到本仓库。

## 许可证

配方、脚本和文档使用 [MIT 许可证](LICENSE)。下载的工具及附带库保留各自上游许可证，见 [第三方许可说明](THIRD_PARTY_NOTICES.zh-CN.md)。
