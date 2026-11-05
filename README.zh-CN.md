# OCP Repository

[English](README.md) · [简体中文](README.zh-CN.md)

为 [OCP](https://github.com/openharmony-command-package/ocp) 提供 OpenHarmony 命令行工具配方。本仓库维护工具版本、下载来源、校验值、组装脚本与发布者信息。

本仓库是 **core** 仓库，包发布者为 **RicherFu**。OCP 应用、CLI 和打包工具在独立的 [OCP 仓库](https://github.com/openharmony-command-package/ocp) 中维护。

## 支持的工具

| 工具 | 当前版本 | 命令 | 上游项目 |
| --- | --- | --- | --- |
| Zig | 0.17.0 | `zig` | [openharmony-zig/zig-patch](https://github.com/openharmony-zig/zig-patch/releases/tag/0.17.0) |
| Go | 1.27.3 | `go`、`gofmt` | [openharmony-command-package/go-patch](https://github.com/openharmony-command-package/go-patch/releases/tag/v1.27.3) |

Zig 配方覆盖 `arm64-v8a`、`x86_64` 和 `armeabi-v7a`。当前设备验证覆盖 DevEco ARM64 2in1 模拟器上的安装、更新、卸载与 PTY 编译。其他架构已固定下载元数据，尚未通过设备验证。另保留 ARM64 的 0.16.0 配方用于升级测试。

## 使用仓库

注册维护者提供的已部署软件包索引，再安装工具：

```sh
eval "$(/data/service/hnp/bin/ocp shellenv)"
ocp tap add core <仓库索引地址>
ocp update
ocp install core/zig
zig version
```

Git 地址不是可安装的软件包索引。本仓库目前尚未提供公开托管的索引地址。工具包不包含 UI，并配置为安装后不新增桌面图标。

## Go 工具链

构建该配方需使用 OCP [1ebcea0](https://github.com/openharmony-command-package/ocp/commit/1ebcea0) 或更新版本，以支持 Go 编译器包装器使用的归档内硬链接。

Go 配方使用原生 OpenHarmony 归档，覆盖 `arm64-v8a`（arm64）、`x86_64`（amd64）和 `armeabi-v7a`（ARMv7，`GOARM=7`）。组装时保留完整 `go/` 目录，包括 `bin/`、`pkg/tool/`、`src/`、OHOS 资源和许可证，对外导出 `go` 与 `gofmt`。

维护者完成该配方的构建、签名并部署到已注册索引后，可使用：

```sh
ocp install core/go
export GOTOOLCHAIN=local
go version
go env GOROOT GOHOSTOS GOHOSTARCH
CGO_ENABLED=0 go build -o hello ./hello.go
```

保持 `GOTOOLCHAIN=local`，因为上游自动下载的工具链不包含这份 OpenHarmony 适配。让 Go 自动定位安装目录；已有的 `GOROOT` 不应指向其他 Go 安装。

原生构建需要终端 `PATH` 中有可用的 `binary-sign-tool`；适配工具链会签署生成的 OpenHarmony 可执行文件和共享库，签名失败时构建也会失败。OCP 基础包（`ocp.hnp`）已在 `/data/service/hnp/bin` 中内置导出 `ocp-sign` 与 `binary-sign-tool`。纯 Go 构建可使用 `CGO_ENABLED=0`；cgo 还需要设备端可运行的 C/C++ 编译器及配套 OpenHarmony SDK 配置。详见[上游使用说明](https://github.com/openharmony-command-package/go-patch#native-ohos-go-and-automatic-self-signing)。

上游 QEMU 验证与 OCP 安装及应用 PTY 执行分别记录，OCP Go 包的设备验证尚待完成。

## 参与贡献

配方位于 `installer/<tool>/`，包含 `component.json`、`assemble.sh` 和可选的历史版本配方。可以先在本地校验元数据：

```sh
python3 scripts/validate.py --root .
```

新增工具、更新版本、构建、签名和发布流程见 [贡献指南](CONTRIBUTING.zh-CN.md)。二进制、构建产物、缓存和签名材料不提交到本仓库。

## 许可证

配方、脚本和文档使用 [MIT 许可证](LICENSE)。下载的工具及附带库保留各自上游许可证，见 [第三方许可说明](THIRD_PARTY_NOTICES.zh-CN.md)。
