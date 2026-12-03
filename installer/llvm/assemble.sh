#!/usr/bin/env bash
set -euo pipefail

ocp_llvm_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
: "${OCP_ROOT:?Run scripts/build-hnp.sh}"
: "${OCP_ABI:?Missing target ABI}"
: "${OCP_STAGE:?Missing HNP staging directory}"
: "${OCP_METADATA_DIR:?Missing component metadata directory}"

ocp_llvm_config="${OCP_COMPONENT_CONFIG:-$ocp_llvm_dir/component.json}"

# Preserve LLVM/Clang/LLD binaries, bundled dylibs, resource headers, libc++, sysroot, and licenses.
python3 "$OCP_ROOT/scripts/ocp.py" component \
  --config "$ocp_llvm_config" \
  --abi "$OCP_ABI" \
  --stage "$OCP_STAGE" \
  --metadata-dir "$OCP_METADATA_DIR"
