#!/usr/bin/env bash
# Beş aracın kaynağını, incelenen sabit sürümlerde vendor/ içine indirir.
set -euo pipefail
cd "$(dirname "$0")/.."; mkdir -p vendor
get() { # repo klasör commit
  local d="vendor/$2"
  [ "$(git -C "$d" rev-parse HEAD 2>/dev/null || true)" = "$3" ] && [ "$(git -C "$d" rev-parse --show-toplevel)" = "$PWD/$d" ] && { echo "hazır: $2"; return; }
  mkdir -p "$d"; git -C "$d" init -q
  GIT_LFS_SKIP_SMUDGE=1 git -C "$d" fetch -q --depth 1 "https://github.com/$1.git" "$3"
  GIT_LFS_SKIP_SMUDGE=1 git -C "$d" checkout -q FETCH_HEAD; echo "indi: $2"
}
get facebookresearch/map-anything  map-anything    b9e220cd778b8559e8a868a553bc6890e684ae94
get ahujasid/mcp-for-blender       blender-mcp     ed60f22a78d1a30e57178622092dcb6bda0fa9e6
get Tencent-Hunyuan/Hunyuan3D-2.1  Hunyuan3D-2.1   cb8965df64dd1b462fd77cbe86d7728e6b2e23ef
get VAST-AI-Research/UniRig        UniRig          6793c6640ff01c8fb389f3993434124bb43d2933
get Poly-Haven/Public-API          Public-API      ff96508111013b5cf267c6aace12dc016510a39e
