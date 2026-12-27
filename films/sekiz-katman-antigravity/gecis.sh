#!/bin/bash
# gecis.sh <tur>: geçiş anları
cd /home/user/ecobe-antigravity; D=shots$1/m; mkdir -p $D; export D
one(){ timeout 50 bash still.sh $1 $D/$(printf %05.2f $1).png 0.4 >/dev/null 2>&1; }; export -f one; printf '%s\n' 2.7 2.8 2.9 3.3 3.6 4.0 5.88 5.95 13.55 13.65 14.0 14.4 17.5 18.25 18.4 24.5 | timeout 100 xargs -P4 -I{} bash -c 'one {}'; montage $D/*.png -tile 8x -geometry 300x+3+3 shots$1/m.jpg; ls $D | wc -l
