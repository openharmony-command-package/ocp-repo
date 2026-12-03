# Third-party notices

[English](THIRD_PARTY_NOTICES.md) · [简体中文](THIRD_PARTY_NOTICES.zh-CN.md)

The repository's [MIT license](LICENSE) covers its recipes, assembly scripts, and documentation. It does not relicense downloaded tools or their dependencies.

Zig resources come from [openharmony-zig/zig-patch](https://github.com/openharmony-zig/zig-patch/releases/tag/0.17.0). Zig and the adaptation repository use MIT licenses. The distribution also includes libc, libc++, libc++abi, libunwind, WASI, and other components with their own license files; the complete archive must not be described as licensed solely under this repository's MIT license.

The assembler preserves the entire Zig installation prefix. The ARM64 HNP has been checked for the upstream top-level `LICENSE`, `lib/libcxx/LICENSE.TXT`, `lib/libcxxabi/LICENSE.TXT`, `lib/libunwind/LICENSE.TXT`, `lib/libc/musl/COPYRIGHT`, WASI notices, and other original files. Maintainers must review the actual archive for each release and ABI, preserve required license files and copyright notices, and update this document when adding tools.

Sources: [Zig license](https://github.com/ziglang/zig/blob/master/LICENSE) and [OpenHarmony adaptation project](https://github.com/openharmony-zig/zig-patch). The files included in the selected release are the reference for redistributed artifacts.

Go resources come from [openharmony-command-package/go-patch](https://github.com/openharmony-command-package/go-patch/releases/tag/v1.27.3), based on Go 1.27.3. Go and the adaptation repository use the BSD 3-Clause license. Preserve the top-level `LICENSE` and `PATENTS`, source copyright notices, and the bundled port's `ohos-port/LICENSE` and `ohos-port/THIRD-PARTY-NOTICES.md`. Third-party source subdirectories retain their own notices.

The Go assembler preserves the complete upstream tree, including the reusable OpenHarmony port. The external signing tool, OpenHarmony SDK, and native C/C++ compiler are not included by this recipe and retain their own licenses. See the [adaptation project's source and license notes](https://github.com/openharmony-command-package/go-patch/blob/main/THIRD-PARTY-NOTICES.md).

Zsh (with Oh My Zsh) resources are built from `openharmony-command-package/zsh-patch` (`zsh 5.9.2`, `ohmyzsh`, and `ncurses 6.5`). Zsh is licensed under the Zsh license (permissive MIT-style license; note that upstream `LICENCE` flags optional GPL-licensed user-contributed shell functions, which must be reviewed if redistributed separately). Oh My Zsh and `ncurses` (plus bundled terminfo entries) use MIT/X11 licenses. The recipe preserves `LICENSE-ZSH` and `LICENSE-OHMYZSH`.

Vim resources are built from `openharmony-command-package/vim-patch` (`vim 9.2.1448` and `ncurses 6.5`). Vim is licensed under the Vim charityware license, and modified builds retain the unmodified `LICENSE-VIM` text alongside the source modifications published in `vim-patch` (`patches/vim-ohos-9.2.1448.patch`) per Vim License clause II. Bundled `ncurses` and terminfo retain their MIT/X11 license.

Neovim resources are built from `openharmony-command-package/nvim-patch` (`neovim 0.12.7`). Neovim uses the Apache-2.0 license with portions under the Vim license (`LICENSE-NEOVIM` is preserved inside the package). Static libraries and bundled tree-sitter parsers retain their upstream licenses: `libuv` (MIT), `LuaJIT` / `Lua 5.1.5` (MIT), `unibilium` (LGPL-3.0+), `utf8proc` (MIT + Unicode), `lpeg` (MIT), `luv` (Apache-2.0), `lua-compat-5.3` (MIT), `ncurses` terminfo (MIT/X11), `tree-sitter` (MIT), and the bundled grammar parsers (`tree-sitter-c`, `tree-sitter-lua`, `tree-sitter-vim`, `tree-sitter-vimdoc`, `tree-sitter-query`, `tree-sitter-markdown`; MIT / Apache-2.0 per upstream parser repositories).

LLVM / Clang / LLD resources are built from `openharmony-command-package/llvm-patch` (`llvmorg-23.1.7`, version `23.1.7`). Upstream LLVM, Clang, and LLD are licensed under the Apache License v2.0 with LLVM Exceptions (`licenses/LICENSE-LLVM` is preserved inside the package). To work standalone on OpenHarmony devices, each package also bundles target headers and runtime libraries from the OpenHarmony Native SDK (`26.0.0.105` / API 26, including musl sysroot headers/libraries, `__n1` `libc++` headers and static/shared runtime libraries, `libunwind.a`, and `compiler-rt` builtins/crt objects) alongside `licenses/OHOS-SDK-NOTICE.txt`, `licenses/OHOS-LLVM-NOTICE.txt`, `licenses/THIRD-PARTY-NOTICES.md`, and `licenses/LICENSE-MIT`.
