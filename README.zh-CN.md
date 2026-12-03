# OCP Repository

[English](README.md) · [简体中文](README.zh-CN.md)

为 [OCP](https://github.com/openharmony-command-package/ocp) 提供 OpenHarmony 命令行工具配方。本仓库采用纯声明式资源维护（仅维护版本、URL 模板 `{version}` / `{abi}` / `{arch}` / `{arch_url}`、SHA-256 校验值与发布者信息），不包含任何自定义可执行脚本，以减少构建与供应链安全风险。

本仓库是 **core** 仓库，包发布者为 **RicherFu**。OCP 应用、CLI 和打包工具在独立的 [OCP 仓库](https://github.com/openharmony-command-package/ocp) 中维护。

## 支持的工具

| 工具 | 当前版本 | 命令 | 上游项目 |
| --- | --- | --- | --- |
| Zig | 0.17.0 | `zig` | [openharmony-zig/zig-patch](https://github.com/openharmony-zig/zig-patch/releases/tag/0.17.0) |
| Go | 1.27.3 | `go`、`gofmt` | [openharmony-command-package/go-patch](https://github.com/openharmony-command-package/go-patch/releases/tag/v1.27.3) |
| Zsh (Oh My Zsh) | 5.9.2 | `zsh`、`oh-my-zsh` | [openharmony-command-package/zsh-patch](https://github.com/openharmony-command-package/zsh-patch/releases/tag/v5.9.2) |
| Vim | 9.2.1448 | `vim`、`vimdiff` | [openharmony-command-package/vim-patch](https://github.com/openharmony-command-package/vim-patch/releases/tag/v9.2.1448) |
| Neovim | 0.12.7 | `nvim` | [openharmony-command-package/nvim-patch](https://github.com/openharmony-command-package/nvim-patch/releases/tag/v0.12.7) |
| LLVM | 23.1.7 | `clang`、`clang++`、`ld.lld`、`llvm-ar` 等 23 个命令 | [openharmony-command-package/llvm-patch](https://github.com/openharmony-command-package/llvm-patch/releases/tag/v23.1.7) |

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

## Zsh（Oh My Zsh）、Vim 与 Neovim

`zsh`、`vim` 与 `nvim` 配方提供开箱即用的 OpenHarmony 终端工具，包含自适应包装入口（`command_types: script`）、内置 `terminfo` 与可重定位运行时资源（支持 `arm64-v8a`、`x86_64`、`armeabi-v7a`）：

- **开箱即用**：
  ```sh
  eval "$(/data/service/hnp/bin/ocp shellenv)"
  ocp install core/zsh
  ocp install core/vim
  ocp install core/nvim
  zsh
  ```
  - **Zsh（`core/zsh`）**：导出 `zsh`（`5.9.2`，静态编译 20 个常用模块并默认启用 `zsh/regex`）与 `oh-my-zsh`。包装脚本自动配置 `FPATH`、`TERMINFO`、`ZSH`、`ZDOTDIR`、可写 `HOME`、`TMPDIR`、`ZSH_CACHE_DIR` 与 `ZSH_COMPDUMP`，无需手动设置环境变量；如需自定义 `.zshrc`，可执行 `oh-my-zsh init` 初始化到可写 `HOME`。
  - **Vim（`core/vim`）**：导出 `vim`（`9.2.1448`，`+huge`，静态链接 `ncursesw`）与 `vimdiff`。默认设置 `shell=/system/bin/sh`、`mouse=` 与 `/data/local/tmp` 临时目录，并自动配置 `VIM` 与 `VIMRUNTIME`。
  - **Neovim（`core/nvim`）**：导出 `nvim`（`0.12.7`），集成适配后的 `libuv`（`__OHOS__` 禁用 `io_uring`、空/NULL `passwd` 回退、`/data/local/tmp` 临时目录）、`arm64-v8a`/`x86_64` 使用关闭 JIT 的 `LuaJIT`（`-DLUAJIT_DISABLE_JIT`）而 `armeabi-v7a` 使用 `Lua 5.1.5`（`-DPREFER_LUA=ON`），并内置 7 个 tree-sitter `.so` 解析器（`c`、`lua`、`vim`、`vimdoc`、`query`、`markdown`、`markdown_inline`），安装到 OCP Cellar 时由 `ocp-sign` 统一完成自签名。
- **声明式 URL 模板（`schema_version: 3`）**：`zsh`、`vim`、`nvim` 与 `llvm` 配方均只声明下载链接模板与各版本/ABI 的 SHA-256 校验值，由 OCP 在组装/解析时动态注入 `{version}`、`{abi}` 与 `{arch}` 并从 `openharmony-command-package/*-patch` GitHub Releases 拉取与校验归档，仓库内不含任何自定义脚本（`check-formulas.py --strict-tap` 可完全离线校验）。
- **验证边界**：`arm64-v8a` Bottle 已在 DevEco ARM64 API 26 2in1 模拟器上完成 OCP Cellar 端到端验证（`ocp tap add`、`ocp update`、`ocp install`、`ocp-sign --check`、`ocp shellenv` 下零额外配置执行以及 `ocp uninstall`）；`x86_64` 与 `armeabi-v7a` Bottle 已完成构建与包结构/ABI 校验，尚未在目标设备运行。在受限商用真机（`HAD-W32`，API 26）上，`hdc shell`（`u:r:sh:s0`）禁止直接执行 `/data/local/tmp` 下的自签名 ELF64 文件（`rc=126`），需在具备相应权限的 OCP / 终端宿主应用中运行。

## LLVM / Clang / LLD 工具链（`core/llvm`）

`llvm`（`23.1.7`）配方提供开箱即用的 OpenHarmony C/C++ 原生编译工具链（`arm64-v8a`、`x86_64`、`armeabi-v7a`），导出 23 个命令（`clang`、`clang++`、`cc`、`c++`、`cpp`、`ld.lld`、`lld`、`llvm-ar`、`ar`、`llvm-ranlib`、`ranlib`、`llvm-nm`、`nm`、`llvm-objcopy`、`objcopy`、`llvm-strip`、`strip`、`llvm-objdump`、`objdump`、`llvm-readelf`、`readelf`、`llvm-size`、`llvm-strings`），内置 OpenHarmony API 26 sysroot、`__n1` `libc++` 与 `compiler-rt`：

- **开箱即用与自动自签名**：
  ```sh
  eval "$(/data/service/hnp/bin/ocp shellenv)"
  ocp install core/llvm
  clang hello.c -o hello && ./hello
  clang++ -std=c++20 hello.cpp -o hello_cpp && ./hello_cpp
  ```
- 补丁后的 `ld.lld`（已对齐 `go-patch` 与 `zig-patch` 签名策略）仅针对 OHOS 目标（ELF32 与 ELF64）自动调用 `PATH` 或 `/data/service/hnp/bin` 中的 `binary-sign-tool` / `ocp-sign` 完成 `.codesign` 自签名并保留原文件权限（由 `ocp.hnp` 提供，或通过 `BINARY_SIGN_TOOL` 指定；设置 `OHOS_LLD_NO_SIGN=1` 可跳过）；C++ 可执行文件默认静态链接 `libc++`，而 `-shared` 动态链接内置 `libc++_shared.so` 并自动注入 `-rpath`。[llvm-patch v23.1.7](https://github.com/openharmony-command-package/llvm-patch/releases/tag/v23.1.7) 同时提供可用作 NDK `native/llvm` 替换的 `darwin-*`、`linux-*` 与 `windows-*` 宿主机交叉编译器归档。
- 注意：通过 `links.tsv` 导出含 `+` 的命令名（如 `clang++`、`c++`）需配合已更新的 OCP `ocp.sh`（`ocp_command_name`）。
- **验证状态**：`arm64-v8a` Bottle 已在 DevEco ARM64 API 26 模拟器上完成完整 OCP Cellar 端到端测试（`ocp install core/llvm`、对 Keg 中 154 个 ELF64 文件及全部 14 个核心 `libexec/*` 与 `lib/*.so*` 通过 `ocp-sign --check`、验证 `cc`/`c++`/`clang++ -shared`/`ar`/`llvm-nm` 编译与自签名运行以及 `ocp uninstall core/llvm`）；`x86_64` 与 `armeabi-v7a` Bottle 已完成构建与校验，尚未上机运行。

## 参与贡献

配方位于 `installer/<tool>/component.json`，采用纯声明式 JSON（通过 `source` 与 `versions` 声明 URL/root 模板与校验值，不包含 `assemble.sh` 等任何自定义脚本）。可在本地离线校验元数据与无脚本约束：

```sh
python3 ../ocp/scripts/check-formulas.py --root . --strict-tap
```

新增工具、更新版本、构建、签名和发布流程见 [贡献指南](CONTRIBUTING.zh-CN.md)。二进制、构建产物、缓存和签名材料不提交到本仓库。

## 许可证

配方、脚本和文档使用 [MIT 许可证](LICENSE)。下载的工具及附带库保留各自上游许可证，见 [第三方许可说明](THIRD_PARTY_NOTICES.zh-CN.md)。
