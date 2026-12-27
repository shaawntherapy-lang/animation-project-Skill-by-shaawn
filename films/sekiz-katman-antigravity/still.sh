#!/usr/bin/env bash
set -euo pipefail

if [ $# -lt 2 ]; then
  echo "Usage: $0 <second> <out.png> [scale]" >&2
  exit 1
fi

SEC="$1"
OUT="$2"
SCALE="${3:-1.0}"

case "$OUT" in
  /*) ;;
  *) OUT="$(pwd)/$OUT" ;;
esac

cd "$(dirname "$0")"

if [ ! -x build/renderer ] || [ ! -f build/assets/manifest.txt ]; then
  bash build.sh
fi

read -r W H < <(python3 -c "
s = float('$SCALE')
w = max(2, int(round(1080 * s)))
h = max(2, int(round(1920 * s)))
print(w, h)
")

OUT_DIR="$(dirname "$OUT")"
if [ -n "$OUT_DIR" ] && [ "$OUT_DIR" != "." ]; then
  mkdir -p "$OUT_DIR"
fi

./build/renderer --time "$SEC" --width "$W" --height "$H" --pipe \
  | python3 scripts/raw_to_png.py "$W" "$H" "$OUT"
