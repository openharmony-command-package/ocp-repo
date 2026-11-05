# OCP Repository

[English](README.md) · [简体中文](README.zh-CN.md)

Tool recipes for [OCP](https://github.com/openharmony-command-package/ocp), the OpenHarmony command package manager. This repository maintains tool versions, download sources, checksums, assembly scripts, and publisher information.

This is the **core** repository, with **RicherFu** as its package publisher. The OCP app, CLI, and packaging toolkit are maintained in the separate [OCP repository](https://github.com/openharmony-command-package/ocp).

## Available tools

| Tool | Current version | Command | Upstream project |
| --- | --- | --- | --- |
| Zig | 0.17.0 | `zig` | [openharmony-zig/zig-patch](https://github.com/openharmony-zig/zig-patch/releases/tag/0.17.0) |
| Go | 1.27.3 | `go`, `gofmt` | [openharmony-command-package/go-patch](https://github.com/openharmony-command-package/go-patch/releases/tag/v1.27.3) |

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

## Contributing

Recipes live in `installer/<tool>/`, with a `component.json`, an `assemble.sh`, and optional versioned recipes. To check metadata locally:

```sh
python3 scripts/validate.py --root .
```

See the [contribution guide](CONTRIBUTING.md) for adding tools, updating versions, building, signing, and publishing. Binaries, build outputs, caches, and signing materials are not committed to this repository.

## License

Recipes, scripts, and documentation use the [MIT license](LICENSE). Downloaded tools and bundled libraries retain their upstream licenses; see [third-party notices](THIRD_PARTY_NOTICES.md).
