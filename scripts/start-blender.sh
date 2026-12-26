#!/usr/bin/env bash
# Blender'ı MCP eklentisiyle açar (localhost:9876). Ekran yoksa sanal ekran kullanır.
# Kullanım: scripts/start-blender.sh [sahne.blend]
set -euo pipefail
R="$(cd "$(dirname "$0")/.." && pwd)"; B="${BLENDER_HOME:-$HOME/blender}/blender"
export BLENDERMCP_NO_UPDATE_CHECK=1
CMD=("$B" "$@" --python "$R/scripts/load_addon.py")
[ -n "${DISPLAY:-}" ] && exec "${CMD[@]}"
exec xvfb-run -a -s "-screen 0 1920x1080x24" "${CMD[@]}"
