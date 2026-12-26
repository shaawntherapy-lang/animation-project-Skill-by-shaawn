#!/bin/bash
# edit.sh out src "instruction"
export PATH="$HOME/.local/bin:$PATH"; W=$(cd "$(dirname "$0")/../../outputs/bevira/v2/img" && pwd); mkdir -p $W/$1; cp $W/$2.jpg $W/$1/$2.jpg; cd $W/$1; touch .t
for k in 1 2; do timeout 55 agy --mode accept-edits --print-timeout 50s -p "Use your image generation tool to edit the image $W/$1/$2.jpg (pass it as the input image), name the result $1, same 9:16 framing and size. $3 Everything else must stay exactly the same, pixel for pixel: same camera, same composition, same light. Do nothing else." </dev/null > log.txt 2>&1
f=$(find /root/.gemini/antigravity-cli/brain -name "$1_*.jpg" -newer .t | head -1); [ -n "$f" ] && { cp "$f" $W/$1.jpg; echo ok $1; exit; }; done; echo FAIL $1; tail -4 log.txt
