# OCP Repository

[English](README.md) · [简体中文](README.zh-CN.md)

Tool recipes for [OCP](https://github.com/openharmony-command-package/ocp), the OpenHarmony command package manager. This repository maintains declarative tool metadata only — versions, URL templates (`{version}`, `{abi}`, `{arch}`, `{arch_url}`), SHA-256 checksums, and publisher declarations — with zero custom executable scripts for improved security.

This is the **core** repository, with **RicherFu** as its package publisher. The OCP app, CLI, and packaging toolkit are maintained in the separate [OCP repository](https://github.com/openharmony-command-package/ocp).

## Available tools

| Tool | Current version | Command | Upstream project |
| --- | --- | --- | --- |
| Zig | 0.17.0 | `zig` | [openharmony-zig/zig-patch](https://github.com/openharmony-zig/zig-patch/releases/tag/0.17.0) |
| Go | 1.27.3 | `go`, `gofmt` | [openharmony-command-package/go-patch](https://github.com/openharmony-command-package/go-patch/releases/tag/v1.27.3) |
| Zsh (Oh My Zsh) | 5.9.2 | `zsh`, `oh-my-zsh` | [openharmony-command-package/zsh-patch](https://github.com/openharmony-command-package/zsh-patch/releases/tag/v5.9.2) |
| Vim | 9.2.1448 | `vim`, `vimdiff` | [openharmony-command-package/vim-patch](https://github.com/openharmony-command-package/vim-patch/releases/tag/v9.2.1448) |
| Neovim | 0.12.7 | `nvim` | [openharmony-command-package/nvim-patch](https://github.com/openharmony-command-package/nvim-patch/releases/tag/v0.12.7) |
| LLVM | 23.1.7 | `clang`, `clang++`, `ld.lld`, `llvm-ar`, ... (23 tools) | [openharmony-command-package/llvm-patch](https://github.com/openharmony-command-package/llvm-patch/releases/tag/v23.1.7) |

Zig recipes cover `arm64-v8a`, `x86_64`, and `armeabi-v7a`. Device validation currently covers installation, upgrade, removal, and PTY compilation on the DevEco ARM64 2in1 emulator. Other architectures have pinned download metadata but have not passed device validation. An ARM64 0.16.0 recipe is retained for upgrade testing.

## Using the repository

Register the deployed package index supplied by a maintainer, then install a tool:

```sh
eval "$(/data/service/hnp/bin/ocp shellenv)"
ocp tap add core <repository-index-url>
ocp update
ocp install core/zig
zig version
```

The Git URL is not an installable package index. This repository does not yet document a public hosted index. Tool packages contain no UI and are configured to avoid adding desktop icons.

## Go toolchain

Build this recipe with OCP [1ebcea0](https://github.com/openharmony-command-package/ocp/commit/1ebcea0) or newer, which supports the archive hard links used by the Go compiler wrappers.

The Go recipe packages the native OpenHarmony archives for `arm64-v8a` (arm64), `x86_64` (amd64), and `armeabi-v7a` (ARMv7, `GOARM=7`). It preserves the complete `go/` tree, including `bin/`, `pkg/tool/`, `src/`, OHOS resources, and licenses. The package exports `go` and `gofmt`.

After a maintainer has built, signed, and deployed this recipe to your registered index:

```sh
ocp install core/go
export GOTOOLCHAIN=local
go version
go env GOROOT GOHOSTOS GOHOSTARCH
CGO_ENABLED=0 go build -o hello ./hello.go
```

Keep `GOTOOLCHAIN=local`: upstream automatic toolchain downloads do not contain this OpenHarmony port. Let Go locate its installed root; an existing `GOROOT` must not point to another Go installation.

Native builds require a working `binary-sign-tool` in the terminal's `PATH`; the patched toolchain signs generated OpenHarmony executables and shared libraries, and fails the build if signing fails. OCP's bootstrap package (`ocp.hnp`) provides both `ocp-sign` and `binary-sign-tool` in `/data/service/hnp/bin`. Pure Go builds can use `CGO_ENABLED=0`; cgo additionally requires a device-native C/C++ compiler and matching OpenHarmony SDK configuration. See the [upstream usage guide](https://github.com/openharmony-command-package/go-patch#native-ohos-go-and-automatic-self-signing).

Upstream QEMU validation is separate from OCP installation and execution in an application PTY. Device validation of the OCP Go package is pending.

## Zsh (Oh My Zsh), Vim, and Neovim

The `zsh`, `vim`, and `nvim` recipes provide out-of-the-box OpenHarmony terminal tools with self-contained wrappers (`command_types: script`), bundled `terminfo`, and relocatable runtime assets (`arm64-v8a`, `x86_64`, and `armeabi-v7a`):

- **Out-of-the-box usage**:
  ```sh
  eval "$(/data/service/hnp/bin/ocp shellenv)"
  ocp install core/zsh
  ocp install core/vim
  ocp install core/nvim
  zsh
  ```
  - **Zsh (`core/zsh`)**: Exports `zsh` (`5.9.2` with 20 static modules and `zsh/regex` autoloaded) and `oh-my-zsh`. The wrapper sets `FPATH`, `TERMINFO`, `ZSH`, `ZDOTDIR`, writable `HOME`, `TMPDIR`, `ZSH_CACHE_DIR`, and `ZSH_COMPDUMP` automatically; run `oh-my-zsh init` to copy starter `.zshenv`/`.zshrc` files into writable `HOME` for customization.
  - **Vim (`core/vim`)**: Exports `vim` (`9.2.1448`, `+huge`, static `ncursesw`) and `vimdiff`. Defaults `shell=/system/bin/sh`, `mouse=`, and `/data/local/tmp` temporary directories, and automatically exports `VIM` and `VIMRUNTIME`.
  - **Neovim (`core/nvim`)**: Exports `nvim` (`0.12.7`) with patched `libuv` (`io_uring` disabled on `__OHOS__`, empty/NULL `passwd` fallback, `/data/local/tmp` tmpdir), `LuaJIT` with JIT disabled (`-DLUAJIT_DISABLE_JIT`) on `arm64-v8a`/`x86_64` or `Lua 5.1.5` (`-DPREFER_LUA=ON`) on `armeabi-v7a`, and 7 bundled tree-sitter `.so` parsers (`c`, `lua`, `vim`, `vimdoc`, `query`, `markdown`, `markdown_inline`) self-signed in the OCP Cellar by `ocp-sign`.
- **Declarative URL template recipes (`schema_version: 3`)**: The `zsh`, `vim`, `nvim`, and `llvm` recipes declare URL templates and per-version/ABI SHA-256 checksums matching the published `openharmony-command-package/*-patch` GitHub Releases across `arm64-v8a`, `x86_64`, and `armeabi-v7a`; OCP injects `{version}`, `{abi}`, and `{arch}` at packaging/resolution time with zero contributor scripts (`check-formulas.py --strict-tap` validates offline).
- **Validation status**: `arm64-v8a` Bottles passed end-to-end OCP Cellar validation (`ocp tap add`, `ocp update`, `ocp install`, `ocp-sign --check`, out-of-the-box execution under `ocp shellenv`, and `ocp uninstall`) on the DevEco ARM64 API 26 2in1 emulator. `x86_64` and `armeabi-v7a` Bottles are built and structurally verified, without device execution. On the tested commercial 2in1 device (`HAD-W32`, API 26), `hdc shell` (`u:r:sh:s0`) blocks direct ELF64 execution in `/data/local/tmp` (`Permission denied`, `rc=126`); execution on commercial hardware requires an authorized OCP or terminal host application.

## LLVM / Clang / LLD (`core/llvm`)

The `llvm` (`23.1.7`) recipe provides an out-of-the-box OpenHarmony C/C++ compiler toolchain (`arm64-v8a`, `x86_64`, `armeabi-v7a`) exporting 23 commands (`clang`, `clang++`, `cc`, `c++`, `cpp`, `ld.lld`, `lld`, `llvm-ar`, `ar`, `llvm-ranlib`, `ranlib`, `llvm-nm`, `nm`, `llvm-objcopy`, `objcopy`, `llvm-strip`, `strip`, `llvm-objdump`, `objdump`, `llvm-readelf`, `readelf`, `llvm-size`, `llvm-strings`) with bundled OpenHarmony API 26 sysroot, `__n1` `libc++`, and `compiler-rt`:

- **Out-of-the-box compilation & automatic self-signing**:
  ```sh
  eval "$(/data/service/hnp/bin/ocp shellenv)"
  ocp install core/llvm
  clang hello.c -o hello && ./hello
  clang++ -std=c++20 hello.cpp -o hello_cpp && ./hello_cpp
  ```
- Patched `ld.lld` (aligned with `go-patch` and `zig-patch`) automatically signs generated ELF32 and ELF64 `ET_EXEC`/`ET_DYN` OpenHarmony targets while preserving original file permissions, using `binary-sign-tool` or `ocp-sign` on `PATH` (or `/data/service/hnp/bin`, provided by `ocp.hnp`; set `OHOS_LLD_NO_SIGN=1` to skip), and defaults C++ executables to static `libc++` while linking `-shared` libraries with bundled `libc++_shared.so` + `-rpath`. Host multi-platform `darwin-*`, `linux-*`, and `windows-*` builds are also published in [llvm-patch v23.1.7](https://github.com/openharmony-command-package/llvm-patch/releases/tag/v23.1.7) as NDK `native/llvm` drop-in replacements.
- Note: Exporting `+` command names (`clang++`, `c++`) through `links.tsv` requires OCP's updated [ocp.sh](https://github.com/openharmony-command-package/ocp) (`ocp_command_name`).
- **Validation status**: `arm64-v8a` Bottle passed full OCP Cellar e2e (`ocp install core/llvm`, `ocp-sign --check` on all 14 core binaries/dylibs across 154 signed ELF64 files in the keg, compiling & running C, C++20 threads/exceptions, C++ shared library, and `ar` + `llvm-nm` archives, plus `ocp uninstall`) on the DevEco ARM64 API 26 emulator. `x86_64` and `armeabi-v7a` Bottles are built and structurally verified without device execution.

## Contributing

Recipes live in `installer/<tool>/component.json` as pure declarative JSON (`source` URL/root templates plus `versions` SHA-256 maps, with no `assemble.sh` or other custom scripts). To check metadata locally and verify the repository contains no scripts:

```sh
python3 ../ocp/scripts/check-formulas.py --root . --strict-tap
```

See the [contribution guide](CONTRIBUTING.md) for adding tools, updating versions, building, signing, and publishing. Binaries, build outputs, caches, and signing materials are not committed to this repository.

## License

Recipes, scripts, and documentation use the [MIT license](LICENSE). Downloaded tools and bundled libraries retain their upstream licenses; see [third-party notices](THIRD_PARTY_NOTICES.md).
