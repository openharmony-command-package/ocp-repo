# Contributing

[English](CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md)

This repository maintains tool recipes. Changes to the OCP app, CLI, installation backend, or package protocol belong in [OCP](https://github.com/openharmony-command-package/ocp). Before adding a tool, confirm that its upstream terms allow redistribution and that OpenHarmony-compatible resources are available.

## Adding a tool

Create `installer/<tool>/component.json` and an executable `assemble.sh`. Follow the Zig recipe and [formula schema](schemas/formula.schema.json). A recipe declares:

- A tool name, a three-part numeric version, and exported commands.
- A download URL, SHA-256, and archive root for each supported ABI.
- The package publisher in `publisher.name`, with an optional `publisher.url`.
- The upstream project or release URL in `release`.

The package publisher and upstream author are separate fields. Publisher metadata is a repository declaration, not proof of signing identity.

Assembly scripts run only in a trusted build environment. Call the common assembler through `OCP_ROOT` and use the supplied `OCP_ABI`, `OCP_STAGE`, `OCP_METADATA_DIR`, and `OCP_COMPONENT_CONFIG`. Do not depend on personal absolute paths, request elevated privileges, access signing materials, or change host or device security policies.

A package payload contains commands, required runtime resources, and licenses. Do not export reserved commands such as `ocp`, `ocp-maker`, `ocp-bm`, `ocp-sign`, or `binary-sign-tool`. Dependency resolution is not automatic: supply a self-contained tool or document its limitations.

## Updating a version

1. Obtain resources from an official upstream release and verify the URL, ABI, and SHA-256 for each asset.
2. Update `component.json`. Keep older recipes in `versions/<version>.json` only when still supported or needed for upgrade tests.
3. Preserve upstream licenses, copyright files, and runtime resources. Document changes to platform requirements or behavior.
4. Run `python3 scripts/validate.py --root .` and submit the recipe, scripts, and documentation together.
5. Maintainers review the exact commit before a trusted build. Changes made after review require another review.

## Building

Metadata validation requires Python 3.10+ and neither downloads resources nor runs `assemble.sh`. Package builds additionally require the OCP toolkit and a macOS DevEco SDK:

```sh
git clone https://github.com/openharmony-command-package/ocp.git ../ocp
python3 scripts/validate.py --root .
python3 scripts/build.py --ocp-root ../ocp --abi arm64-v8a --dry-run
python3 scripts/build.py --ocp-root ../ocp --abi arm64-v8a
```

The last command creates installable `.tar.gz` and `.zip` Bottle archives (`payload.tar.gz` + `receipt.json`). When installed on a device, `ocp` unpacks the Bottle into its Cellar directory and runs the built-in `ocp-sign` binary to self-sign all ELF64 binaries on the device—no per-package `.hap` or host-side BMS signing is required. Outputs are written to the toolkit's `dist/bottles/<abi>/<tool>/<version>/` directory. Use `--tool zig` to select a tool and `--version 0.16.0` to select its retained ARM64 upgrade-test version.

For emulator debug signing, supply its **UDID**, not an HDC host:port target:

```sh
python3 scripts/build.py --ocp-root ../ocp --abi arm64-v8a \
  --debug-udid "$OCP_EMULATOR_UDID"
```

A trusted, already signed HAP can instead be supplied with `--tool zig --signed-hap /path/to/zig.hap`. `--debug-udid` and `--signed-hap` are mutually exclusive. The signed HAP must match the selected tool, version, ABI, and exported commands.

## Validation

PR CI uses the target branch's validator to read the proposed recipe tree, with only `contents: read`; it does not sign or publish packages. Maintainers build reviewed commits in a trusted environment, verify upstream archive checksums, and check the resulting HNP/HAP's bundle, version, ABI, commands, licenses, and absence of UI.

Device validation covers installation, command lookup, compilation for compiler tools, upgrade, removal, cached reinstallation, and command conflicts. Use a real DevEco emulator and bind debug signing to its UDID. Record the actual device and ABI tested. Standalone QEMU, HDC shell execution, and static ELF inspection are distinct from execution through an app PTY. Document separately where newly compiled executables run and which permissions they require.

## Signing and publishing

Keep signing materials in the maintainer's trusted environment; never expose them to external PRs. Tool signing profiles require `AllowAppDesktopIconHide` to avoid desktop icons. The debug signer configures this capability for the selected emulator. Production releases require platform-approved capabilities and certificates. SDK public debug keys are only for development, and the current normal-app BMS installation path requires developer mode and a tool debug profile.

After signing and device validation, calculate the final HAP SHA and create the Bottle. Run the publisher from the OCP toolkit, using the actual static deployment URL. The following address is a placeholder for your service:

```sh
python3 ../ocp/scripts/ocp.py publish --tap core \
  --base-url https://packages.example.org/core \
  --output ../ocp/dist/repositories/core
```

Deploy the output directory over HTTPS and publish the index last, after all referenced Bottles are downloadable. Users then register the actual `index.tar.gz` URL:

```sh
ocp tap add core https://packages.example.org/core/index.tar.gz
ocp update
ocp install core/zig
ocp upgrade core/zig
ocp uninstall core/zig
```

Keep published versions immutable: never overwrite a version with a newly signed HAP or a different hash. Publish a new version for fixes. Index rollback does not remove tools already installed on devices. To change an existing tap's origin, uninstall its managed tools, remove the old registration, then add the new one. The static service exposes package files, not an HDC installation API.

Dependency resolution, revocation lists, and index signatures require future protocol changes. Describe current limitations clearly rather than implying those features already exist.

## Submitting a change

Include the tool and version, upstream source, publisher, supported ABIs, exported commands, licenses, metadata validation, actual device results, and known limitations in your PR. Use the bilingual [PR template](.github/PULL_REQUEST_TEMPLATE.md).

For issue reports, include OCP and system versions, ABI, `tap/tool`, the command run, and redacted output. See [third-party notices](THIRD_PARTY_NOTICES.md) for license preservation requirements.
