#!/bin/bash
# kare.sh <cikis.jpg> <sutun> <kare...>
cd /home/user/kopuk; o=$1; c=$2; shift 2; mkdir -p k; printf '%s\n' "$@" | xargs -P3 -I{} sh -c './film {} 1 | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -i - k/{}.png'
l=(); for i in "$@"; do l+=(k/$i.png); done; montage "${l[@]}" -resize 480x -tile ${c}x -geometry +4+4 $o
