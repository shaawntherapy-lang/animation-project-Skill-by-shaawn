#!/bin/bash
# cek.sh bolum [adim] [son]
cd /home/user/isblender; timeout ${SURE:-900} xvfb-run -a -s "-screen 0 1080x1440x24 +extension GLX" env LP_NUM_THREADS=${LP:-4} /root/blender/blender --factory-startup --enable-event-simulate --window-geometry 0 0 1080 1440 -P $1.py -- $1 ${2:-1} ${3:-999999} > log/$1.txt 2>&1; grep -E "BITTI|Error|error|line" log/$1.txt | head -8
