# Third-party notices

[English](THIRD_PARTY_NOTICES.md) · [简体中文](THIRD_PARTY_NOTICES.zh-CN.md)

The repository's [MIT license](LICENSE) covers its recipes, assembly scripts, and documentation. It does not relicense downloaded tools or their dependencies.

Zig resources come from [openharmony-zig/zig-patch](https://github.com/openharmony-zig/zig-patch/releases/tag/0.17.0). Zig and the adaptation repository use MIT licenses. The distribution also includes libc, libc++, libc++abi, libunwind, WASI, and other components with their own license files; the complete archive must not be described as licensed solely under this repository's MIT license.

The assembler preserves the entire Zig installation prefix. The ARM64 HNP has been checked for the upstream top-level `LICENSE`, `lib/libcxx/LICENSE.TXT`, `lib/libcxxabi/LICENSE.TXT`, `lib/libunwind/LICENSE.TXT`, `lib/libc/musl/COPYRIGHT`, WASI notices, and other original files. Maintainers must review the actual archive for each release and ABI, preserve required license files and copyright notices, and update this document when adding tools.

Sources: [Zig license](https://github.com/ziglang/zig/blob/master/LICENSE) and [OpenHarmony adaptation project](https://github.com/openharmony-zig/zig-patch). The files included in the selected release are the reference for redistributed artifacts.
