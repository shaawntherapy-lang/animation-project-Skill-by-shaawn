#!/bin/bash
# bak.sh cikis t1 t2 ...: deneme kareleri
cd /home/user/bugday; o=$1; shift; rm -f k/*.png; printf '%s\n' "$@" | xargs -P3 -I{} sh -c './film $(python3 -c "print(round({}*60))") 1 | convert -size 1080x1920 -depth 8 rgb:- -resize 420x k/$(printf %05.2f {}).png'
montage k/*.png -tile 6x -geometry +3+3 $o
