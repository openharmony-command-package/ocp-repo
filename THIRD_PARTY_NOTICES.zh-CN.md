# 第三方许可说明

[English](THIRD_PARTY_NOTICES.md) · [简体中文](THIRD_PARTY_NOTICES.zh-CN.md)

本仓库的 [MIT 许可证](LICENSE) 覆盖配方、组装脚本和文档，不重新授权下载的工具或其依赖。

Zig 资源来自 [openharmony-zig/zig-patch](https://github.com/openharmony-zig/zig-patch/releases/tag/0.17.0)。Zig 与适配仓库使用 MIT 许可证。发行资源还包含 libc、libc++、libc++abi、libunwind、WASI 等具有各自许可文件的组件，不能把整个归档笼统标为仅受本仓库的 MIT 许可证授权。

组装器保留完整 Zig 安装前缀。已核对 ARM64 HNP 包含上游顶层 `LICENSE`、`lib/libcxx/LICENSE.TXT`、`lib/libcxxabi/LICENSE.TXT`、`lib/libunwind/LICENSE.TXT`、`lib/libc/musl/COPYRIGHT`、WASI 声明及其他原有文件。维护者需要逐个复核版本与 ABI 的实际归档，保留所需的许可文件与版权声明，并在新增工具时更新本文档。

来源：[Zig 许可证](https://github.com/ziglang/zig/blob/master/LICENSE) 与 [OpenHarmony 适配项目](https://github.com/openharmony-zig/zig-patch)。再分发产物以所选发布版本附带的文件为准。

Go 资源来自 [openharmony-command-package/go-patch](https://github.com/openharmony-command-package/go-patch/releases/tag/v1.27.3)，基于 Go 1.27.3。Go 与适配仓库使用 BSD 3-Clause 许可证。需要保留顶层 `LICENSE`、`PATENTS`、源码版权声明，以及随包提供的 `ohos-port/LICENSE` 和 `ohos-port/THIRD-PARTY-NOTICES.md`；第三方源码子目录保留各自的声明。

Go 组装器保留完整上游目录，包括可复用的 OpenHarmony 适配内容。外部签名工具、OpenHarmony SDK 与原生 C/C++ 编译器不由本配方提供，各自保留原有许可证。来源与归属见[适配项目的许可说明](https://github.com/openharmony-command-package/go-patch/blob/main/THIRD-PARTY-NOTICES.md)。
