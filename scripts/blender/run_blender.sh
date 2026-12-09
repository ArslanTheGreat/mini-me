#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
BLENDER="$ROOT/.tools/blender/blender"
if [[ ! -x "$BLENDER" ]]; then
  echo "Blender is not installed under .tools/blender. See scripts/blender/README.md." >&2
  exit 2
fi
export LD_LIBRARY_PATH="$ROOT/.tools/sysroot/usr/lib/x86_64-linux-gnu:$ROOT/.tools/sysroot/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec "$BLENDER" "$@"
