#!/usr/bin/env bash
# Blender 5.2.6 (Linux x64) indirir, özetini doğrular, ~/blender içine açar.
set -euo pipefail
V=5.2.6; B="${BLENDER_HOME:-$HOME/blender}"
[ -x "$B/blender" ] && { echo "hazır: $B/blender"; exit; }
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; cd "$T"
U=https://download.blender.org/release/Blender5.2
F=blender-$V-linux-x64.tar.xz
curl -fsSLO "$U/$F"; curl -fsSLO "$U/blender-$V.sha256"
grep " $F\$" "blender-$V.sha256" | sha256sum -c -
mkdir -p "$B"; tar -xf "$F" -C "$B" --strip-components=1; echo "kuruldu: $B/blender"
