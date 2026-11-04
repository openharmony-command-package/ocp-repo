#!/usr/bin/env bash
set -euo pipefail

ocp_go_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
: "${OCP_ROOT:?Run scripts/build-hnp.sh}"
: "${OCP_ABI:?Missing target ABI}"
: "${OCP_STAGE:?Missing HNP staging directory}"
: "${OCP_METADATA_DIR:?Missing component metadata directory}"

ocp_go_config="${OCP_COMPONENT_CONFIG:-$ocp_go_dir/component.json}"

# Keep the full Go root, including pkg/tool, src, licenses and OHOS resources.
python3 "$OCP_ROOT/scripts/ocp.py" component \
  --config "$ocp_go_config" \
  --abi "$OCP_ABI" \
  --stage "$OCP_STAGE" \
  --metadata-dir "$OCP_METADATA_DIR"
