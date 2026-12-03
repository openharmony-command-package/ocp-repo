# 贡献指南

[English](CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md)

本仓库维护工具配方。OCP 应用、CLI、安装后端或软件包协议的改动在 [OCP](https://github.com/openharmony-command-package/ocp) 维护。新增工具前，先确认上游许可允许再分发，并有适配 OpenHarmony 的可执行资源。

## 新增工具

创建纯声明式的 `installer/<tool>/component.json`，遵循[配方格式](schemas/formula.schema.json)（禁止添加 `assemble.sh` 等任何自定义脚本）。配方声明以下内容：

- 工具名、默认三段数字版本号与导出命令（可选 `command_types`）。
- 使用白名单占位符（`{name}`、`{version}`、`{abi}`、`{arch}`、`{arch_url}`）的 `source.url` / `source.root` 模板及可选 `arch_map`。
- `versions` 映射表，列出每个支持版本与 ABI 的 SHA-256 校验值。
- 包发布者 `publisher.name`，以及可选的维护者地址 `publisher.url`。
- 上游项目或发布地址模板 `release`。

包发布者与上游作者是不同字段。发布者元数据是仓库声明，不能证明签名身份。

OCP 工具链在组装阶段自行注入 `{version}` / `{abi}` / `{arch}`、下载并校验归档、完成打包，全程不执行本仓库中的任何贡献者脚本。请勿在本仓库添加 `.sh`、`.py`、符号链接或可执行文件。

工具包产物包含命令、必要运行资源和许可证。不得导出 `ocp`、`ocp-maker`、`ocp-bm`、`ocp-sign`、`binary-sign-tool` 等保留命令。依赖不会自动解析，需要提供能够独立运行的工具，或说明限制。

## 更新版本

1. 从上游官方发布中获取资源，逐个核对模板 URL、ABI 与 SHA-256。
2. 更新 `component.json` 中的 `version` 与 `versions` 映射（仅把仍支持或用于升级测试的旧版本保留在 `versions` 中）。
3. 确认上游归档保留了许可证、版权文件与运行资源，并说明平台要求或行为变化。
4. 运行 `python3 ../ocp/scripts/check-formulas.py --root . --strict-tap`，将声明式配方与文档一起提交。
5. 维护者审核具体 commit 后才进行可信构建；审核后的改动需要重新审核。

## 构建

元数据校验使用 OCP 工具链的离线严格校验器（`check-formulas.py --strict-tap`），不会下载资源，本仓库也不含任何可执行脚本。构建软件包还需要 OCP 工具仓库和 macOS DevEco SDK：

```sh
git clone https://github.com/openharmony-command-package/ocp.git ../ocp
python3 ../ocp/scripts/check-formulas.py --root . --strict-tap
python3 ../ocp/scripts/ocp.py build-tap --repo . --abi arm64-v8a --dry-run
python3 ../ocp/scripts/ocp.py build-tap --repo . --abi arm64-v8a
```

最后一条命令直接生成可安装的 `.tar.gz` 与 `.zip` Bottle 压缩包（内含 `payload.tar.gz` 与 `receipt.json`）。设备端执行 `ocp install` 时会自动解压至 Cellar 目录并调用内置的 `ocp-sign` 完成 ELF64 `.codesign` 自签名，无需再为每个工具单独打包 `.hap` 或在宿主机签名。产物位于工具仓库的 `dist/bottles/<abi>/<tool>/<version>/`。使用 `--tool zig` 选择工具，使用 `--version 0.16.0` 选择保留的 ARM64 升级测试版本。

模拟器调试签名需要提供其 **UDID**，不能用 HDC 的 host:port 地址替代：

```sh
python3 ../ocp/scripts/ocp.py build-tap --repo . --abi arm64-v8a \
  --debug-udid "$OCP_EMULATOR_UDID"
```

也可以通过 `--tool zig --signed-hap /path/to/zig.hap` 提供可信环境中已签名的 HAP。`--debug-udid` 与 `--signed-hap` 不能同时使用。已签名 HAP 必须与所选工具、版本、ABI 和导出命令一致。

## 验证

PR CI 使用目标分支的校验器读取贡献的配方树，只授予 `contents: read`，不会签名或发布软件包。维护者在可信环境构建已审核的 commit，校验上游归档 SHA，并检查 HNP/HAP 的 bundle、版本、ABI、命令、许可证与无 UI 条件。

设备验证覆盖安装、命令查询、编译器工具的编译、更新、卸载、缓存重装和命令冲突。使用真正的 DevEco 模拟器，调试签名绑定目标 UDID，并记录实际验证的设备与 ABI。独立 QEMU、HDC shell 执行和静态 ELF 检查与应用 PTY 执行不同。新编译可执行文件的运行位置与权限要求需要单独记录。

## 签名与发布

签名材料只在维护者的可信环境使用，不提供给外部 PR。工具签名 profile 需要 `AllowAppDesktopIconHide`，以免新增桌面图标；调试签名器会为选定模拟器配置该能力。正式发布需要平台批准的能力和证书。SDK 公共调试密钥仅用于开发，当前普通应用 BMS 安装路径要求开发者模式和工具 debug profile。

签名与设备验证完成后，计算最终 HAP SHA 并生成 Bottle。在 OCP 工具仓库运行发布器，使用实际的静态部署地址。以下地址代表你自己的服务：

```sh
python3 ../ocp/scripts/ocp.py publish --tap core \
  --base-url https://packages.example.org/core \
  --output ../ocp/dist/repositories/core
```

通过 HTTPS 部署整个输出目录，在所有引用的 Bottle 可下载后，最后发布索引。用户注册实际的 `index.tar.gz` 地址：

```sh
ocp tap add core https://packages.example.org/core/index.tar.gz
ocp update
ocp install core/zig
ocp upgrade core/zig
ocp uninstall core/zig
```

已发布版本保持不可变，不使用重签名的 HAP 或不同校验值覆盖同一版本；修复应发布新版本。回滚索引不会删除设备已安装的工具。变更已注册 tap 的来源时，先卸载其管理的工具，移除旧注册，再添加新地址。静态服务提供软件包文件，不提供 HDC 安装接口。

依赖解析、撤回列表和索引签名需要后续协议变更。应如实说明当前限制，不把尚未实现的能力写成已有功能。

## 提交变更

PR 中列明工具与版本、上游来源、发布者、支持的 ABI、导出命令、许可证、元数据校验、实际设备结果与已知限制。可使用中英文 [PR 模板](.github/PULL_REQUEST_TEMPLATE.md)。

问题反馈包含 OCP 与系统版本、ABI、`tap/tool`、执行命令与脱敏输出。许可文件保留要求见 [第三方许可说明](THIRD_PARTY_NOTICES.zh-CN.md)。
