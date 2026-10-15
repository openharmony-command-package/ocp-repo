# 第三方许可说明

[English](THIRD_PARTY_NOTICES.md) · [简体中文](THIRD_PARTY_NOTICES.zh-CN.md)

本仓库的 [MIT 许可证](LICENSE) 覆盖配方、组装脚本和文档，不重新授权下载的工具或其依赖。

Zig 资源来自 [openharmony-zig/zig-patch](https://github.com/openharmony-zig/zig-patch/releases/tag/0.17.0)。Zig 与适配仓库使用 MIT 许可证。发行资源还包含 libc、libc++、libc++abi、libunwind、WASI 等具有各自许可文件的组件，不能把整个归档笼统标为仅受本仓库的 MIT 许可证授权。

组装器保留完整 Zig 安装前缀。已核对 ARM64 HNP 包含上游顶层 `LICENSE`、`lib/libcxx/LICENSE.TXT`、`lib/libcxxabi/LICENSE.TXT`、`lib/libunwind/LICENSE.TXT`、`lib/libc/musl/COPYRIGHT`、WASI 声明及其他原有文件。维护者需要逐个复核版本与 ABI 的实际归档，保留所需的许可文件与版权声明，并在新增工具时更新本文档。

来源：[Zig 许可证](https://github.com/ziglang/zig/blob/master/LICENSE) 与 [OpenHarmony 适配项目](https://github.com/openharmony-zig/zig-patch)。再分发产物以所选发布版本附带的文件为准。
