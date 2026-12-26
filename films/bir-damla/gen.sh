#!/bin/bash
# gen.sh name "prompt" : one image through agy, copied next to this script
export PATH="$HOME/.local/bin:$PATH"; W=$(cd "$(dirname "$0")/../../outputs/bevira/v2/img" && pwd); mkdir -p $W/$1; cd $W/$1; touch .t
for k in 1 2 3; do timeout 100 agy --mode accept-edits --print-timeout 95s -p "Use your image generation tool to create ONE image named $1, portrait 9:16, highest resolution available. Do nothing else. Image: $2" </dev/null > log.txt 2>&1
f=$(find /root/.gemini/antigravity-cli/brain -name "$1_*.jpg" -newer .t | head -1); [ -n "$f" ] && { cp "$f" $W/$1.jpg; echo ok $1; exit; }; sleep 6; done; echo FAIL $1; tail -4 log.txt
