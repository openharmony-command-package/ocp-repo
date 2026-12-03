# 第三方许可说明

[English](THIRD_PARTY_NOTICES.md) · [简体中文](THIRD_PARTY_NOTICES.zh-CN.md)

本仓库的 [MIT 许可证](LICENSE) 覆盖配方、组装脚本和文档，不重新授权下载的工具或其依赖。

Zig 资源来自 [openharmony-zig/zig-patch](https://github.com/openharmony-zig/zig-patch/releases/tag/0.17.0)。Zig 与适配仓库使用 MIT 许可证。发行资源还包含 libc、libc++、libc++abi、libunwind、WASI 等具有各自许可文件的组件，不能把整个归档笼统标为仅受本仓库的 MIT 许可证授权。

组装器保留完整 Zig 安装前缀。已核对 ARM64 HNP 包含上游顶层 `LICENSE`、`lib/libcxx/LICENSE.TXT`、`lib/libcxxabi/LICENSE.TXT`、`lib/libunwind/LICENSE.TXT`、`lib/libc/musl/COPYRIGHT`、WASI 声明及其他原有文件。维护者需要逐个复核版本与 ABI 的实际归档，保留所需的许可文件与版权声明，并在新增工具时更新本文档。

来源：[Zig 许可证](https://github.com/ziglang/zig/blob/master/LICENSE) 与 [OpenHarmony 适配项目](https://github.com/openharmony-zig/zig-patch)。再分发产物以所选发布版本附带的文件为准。

Go 资源来自 [openharmony-command-package/go-patch](https://github.com/openharmony-command-package/go-patch/releases/tag/v1.27.3)，基于 Go 1.27.3。Go 与适配仓库使用 BSD 3-Clause 许可证。需要保留顶层 `LICENSE`、`PATENTS`、源码版权声明，以及随包提供的 `ohos-port/LICENSE` 和 `ohos-port/THIRD-PARTY-NOTICES.md`；第三方源码子目录保留各自的声明。

Go 组装器保留完整上游目录，包括可复用的 OpenHarmony 适配内容。外部签名工具、OpenHarmony SDK 与原生 C/C++ 编译器不由本配方提供，各自保留原有许可证。来源与归属见[适配项目的许可说明](https://github.com/openharmony-command-package/go-patch/blob/main/THIRD-PARTY-NOTICES.md)。

Zsh（含 Oh My Zsh）资源构建自 `openharmony-command-package/zsh-patch`（`zsh 5.9.2`、`ohmyzsh` 与 `ncurses 6.5`）。Zsh 使用宽松的类 MIT Zsh 许可证（注意上游 `LICENCE` 说明部分可选 shell 函数带 GPL 声明）；Oh My Zsh 与 `ncurses`（含内置 terminfo 数据库）使用 MIT/X11 许可证。打包产物保留 `LICENSE-ZSH` 与 `LICENSE-OHMYZSH`。

Vim 资源构建自 `openharmony-command-package/vim-patch`（`vim 9.2.1448` 与 `ncurses 6.5`）。Vim 使用 Vim 慈善许可协议（Vim License）；按其第 II 条修改分发要求，产物保留未修改的 `LICENSE-VIM`，对应源码补丁公开发布于 `vim-patch`（`patches/vim-ohos-9.2.1448.patch`）。附带 `ncurses` 与 terminfo 保留 MIT/X11 许可证。

Neovim 资源构建自 `openharmony-command-package/nvim-patch`（`neovim 0.12.7`）。Neovim 主体采用 Apache-2.0 许可证，源自 Vim 的部分延续 Vim 许可证（包内保留 `LICENSE-NEOVIM`）。静态链接依赖与内置 tree-sitter 解析器保留各自上游许可证：`libuv`（MIT）、`LuaJIT` / `Lua 5.1.5`（MIT）、`unibilium`（LGPL-3.0+）、`utf8proc`（MIT + Unicode）、`lpeg`（MIT）、`luv`（Apache-2.0）、`lua-compat-5.3`（MIT）、`ncurses` terminfo（MIT/X11）、`tree-sitter`（MIT），以及 7 个内置语法解析器（`tree-sitter-c`、`tree-sitter-lua`、`tree-sitter-vim`、`tree-sitter-vimdoc`、`tree-sitter-query`、`tree-sitter-markdown`，均为上游 MIT / Apache-2.0）。

LLVM / Clang / LLD 资源构建自 `openharmony-command-package/llvm-patch`（`llvmorg-23.1.7`，版本 `23.1.7`）。上游 LLVM、Clang 与 LLD 采用 Apache-2.0 WITH LLVM-exception 许可证（包内保留 `licenses/LICENSE-LLVM`）。为支持在 OpenHarmony 设备端独立编译运行，产物同时随包提供来自 OpenHarmony Native SDK（`26.0.0.105` / API 26）的目标端头文件与运行时库（包括 musl sysroot 头文件与库、`__n1` `libc++` 头文件及动/静态库、`libunwind.a` 与 `compiler-rt` builtins/启动对象），并保留 `licenses/OHOS-SDK-NOTICE.txt`、`licenses/OHOS-LLVM-NOTICE.txt`、`licenses/THIRD-PARTY-NOTICES.md` 与 `licenses/LICENSE-MIT`。
