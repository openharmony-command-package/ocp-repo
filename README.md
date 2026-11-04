# OCP Repository

[English](README.md) · [简体中文](README.zh-CN.md)

Tool recipes for [OCP](https://github.com/openharmony-command-package/ocp), the OpenHarmony command package manager. This repository maintains tool versions, download sources, checksums, assembly scripts, and publisher information.

This is the **core** repository, with **RicherFu** as its package publisher. The OCP app, CLI, and packaging toolkit are maintained in the separate [OCP repository](https://github.com/openharmony-command-package/ocp).

## Available tools

| Tool | Current version | Command | Upstream project |
| --- | --- | --- | --- |
| Zig | 0.17.0 | `zig` | [openharmony-zig/zig-patch](https://github.com/openharmony-zig/zig-patch/releases/tag/0.17.0) |

Zig recipes cover `arm64-v8a`, `x86_64`, and `armeabi-v7a`. Device validation currently covers installation, upgrade, removal, and PTY compilation on the DevEco ARM64 2in1 emulator. Other architectures have pinned download metadata but have not passed device validation. An ARM64 0.16.0 recipe is retained for upgrade testing.

## Using the repository

Register the deployed package index supplied by a maintainer, then install a tool:

```sh
ocp tap add core <repository-index-url>
ocp update
ocp install core/zig
zig version
```

The Git URL is not an installable package index. This repository does not yet document a public hosted index. Tool packages contain no UI and are configured to avoid adding desktop icons.

## Contributing

Recipes live in `installer/<tool>/`, with a `component.json`, an `assemble.sh`, and optional versioned recipes. To check metadata locally:

```sh
python3 scripts/validate.py --root .
```

See the [contribution guide](CONTRIBUTING.md) for adding tools, updating versions, building, signing, and publishing. Binaries, build outputs, caches, and signing materials are not committed to this repository.

## License

Recipes, scripts, and documentation use the [MIT license](LICENSE). Downloaded tools and bundled libraries retain their upstream licenses; see [third-party notices](THIRD_PARTY_NOTICES.md).
