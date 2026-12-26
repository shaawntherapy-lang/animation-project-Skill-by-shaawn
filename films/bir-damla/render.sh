#!/usr/bin/env bash
# render.sh [çözünürlük%] [örnek]   Dört çekimi sırayla render eder; yarım kalırsa kaldığı yerden sürer.
cd "$(dirname "$0")"; O=../../outputs/bevira/frames_${1:-50}
for s in A D B C; do ~/blender/blender -b -P scene.py -- $s $O ${1:-50} ${2:-12} 2>&1 | grep -E 'Error:|File.*line' ; done
