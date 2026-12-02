#!/usr/bin/env bash
set -euo pipefail

ocp_nvim_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
: "${OCP_ROOT:?Run scripts/build-hnp.sh}"
: "${OCP_ABI:?Missing target ABI}"
: "${OCP_STAGE:?Missing HNP staging directory}"
: "${OCP_METADATA_DIR:?Missing component metadata directory}"

ocp_nvim_config="${OCP_COMPONENT_CONFIG:-$ocp_nvim_dir/component.json}"

# Preserve the complete Neovim runtime, tree-sitter parsers, terminfo, and licenses.
python3 "$OCP_ROOT/scripts/ocp.py" component \
  --config "$ocp_nvim_config" \
  --abi "$OCP_ABI" \
  --stage "$OCP_STAGE" \
  --metadata-dir "$OCP_METADATA_DIR"
