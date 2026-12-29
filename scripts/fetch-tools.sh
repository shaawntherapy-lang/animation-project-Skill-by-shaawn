#!/usr/bin/env bash
# Araçların kaynağını, incelenen sabit sürümlerde vendor/ içine indirir.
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
get EL4CTEO/blender-skills         blender-skills  d26a1324ab74b5e1b952b1f7d5e776231d3aae8e
get microsoft/TRELLIS.2            TRELLIS.2       75fbf0183001ed9876c8dbb35de6b68552ee08bd
get ByteDance-Seed/Depth-Anything-3 Depth-Anything-3 3d835ec1a5802d64a8b8b15f817a1ab54809bfe4
get facebookresearch/vggt          vggt            a288dd0f14786c93483e45524328726ab7b1b4ce
get cnr-isti-vclab/meshlab         meshlab         71e7b0b53cd98f520f84cb17b31bac6f1ef947cc
get princeton-vl/infinigen         infinigen       3a33ea7191a9cece395eb572ee6136643b3c2a80
get carson-katri/dream-textures    dream-textures  5895fcb5cb20eab1885276145b4d6ecec3d5a191
get wrong-nebula/sculta             wrong-nebula_sculta     933d7e1ba93dbe2df89582625d0ab3ccf46fffb8
get doorlessai/explainer-video     explainer-video         342e7a0d4ec2924d45d6bac742a09133706b5198
get Leonxlnx/taste-skill         taste-skill      033b4aa63209158a6a8dd90c8a20bc2e782efbca
get VoltAgent/awesome-design-md    awesome-design-md 990a5dcc995de6690a4af28ad65c2cad0b2eb475
get Vincentwei1021/video-shotcraft video-shotcraft 7c8f06b6720833a48809f2201d8085b78fa4a486
(cd vendor/video-shotcraft/template; npm ci --ignore-scripts --no-audit --no-fund; npm i --no-save --ignore-scripts --no-audit --no-fund @remotion/motion-blur@4.0.484)
(cd vendor/explainer-video; npm i --ignore-scripts --no-audit --no-fund)
(cd .claude/kit; npm i --ignore-scripts --no-audit --no-fund; mkdir -p vendor; cp node_modules/gsap/dist/gsap.min.js vendor/)
mkdir -p vendor/web3d; (cd vendor/web3d; [ -f package.json ] || npm init -y >/dev/null; npm i --ignore-scripts --no-audit --no-fund @babylonjs/core@9.40.0 @babylonjs/loaders@9.40.0 filament@1.53.4)
