#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p build/assets build/chunks

chmod +x build.sh still.sh render.sh scripts/prepare_assets.py scripts/raw_to_png.py 2>/dev/null || true

echo "[build] Preparing unwrapped bottle label, logo, and Turkish typography overlays..."
python3 scripts/prepare_assets.py

echo "[build] Compiling C++20 ray-traced renderer with clang++..."
clang++ -O3 -std=c++20 -march=native -fno-math-errno -fno-trapping-math -funroll-loops \
  -Wall -Wextra -Wno-unused-function \
  src/main.cpp -o build/renderer

echo "[build] Build complete: build/renderer"
