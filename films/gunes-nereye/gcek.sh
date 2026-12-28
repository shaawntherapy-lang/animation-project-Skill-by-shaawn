#!/bin/bash
# gcek.sh <ad> <istek> [ref]: Google (Antigravity görsel aracı) -> kare/<ad>.png
export PATH=$HOME/.local/bin:$PATH; W=/home/user/limon/g/$1; mkdir -p $W; cd $W; ad=$1; m=$2; [ -s ../../kare/$ad.png ] && exit 0
[ -n "${3:-}" ] && cp "$3" ref.png && m="The file ref.png in this folder is the style and character reference: pass it to the image tool as input image. $m"
touch basla; timeout 280 agy --mode accept-edits --model gemini-4-carbon-medium --print-timeout 270s --output-format json -p "Use your built-in image generation tool exactly once to create ONE vertical image with aspect ratio 9:16, highest resolution. $m No text, letters, logo or watermark. Do not run terminal commands. Answer with the absolute path of the image file. If you have no image tool answer NO_IMAGE_TOOL." </dev/null > out.json 2> err.txt
f=$(find $HOME/.gemini $W -newer basla -type f \( -name '*.png' -o -name '*.jpg' -o -name '*.webp' \) ! -name ref.png -printf '%T@ %p\n' | grep -F "$(python3 -c "import json;print(json.load(open('out.json')).get('conversation_id','yok'))")" | sort -n | tail -1 | cut -d' ' -f2-)
[ -z "$f" ] && f=$(find $W -newer basla -type f \( -name '*.png' -o -name '*.jpg' \) ! -name ref.png | head -1)
[ -n "$f" ] && convert "$f" ../../kare/$ad.png && echo "$ad tamam $(identify -format %wx%h "$f")" || { echo "$ad YOK"; head -c 600 out.json; cat err.txt; }
