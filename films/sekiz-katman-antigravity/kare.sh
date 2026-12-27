#!/bin/bash
# kare.sh <tur>: derle, 12 kare çiz, tabloya diz
cd /home/user/ecobe-antigravity; export PATH=/home/user/animation-project-skill-by-shaawn/outputs/bevira/v2/venv/bin:$PATH; bash build.sh 2>&1 | grep -E 'error|Error|complete' | head -20; D=shots$1; mkdir -p $D; [ -n "$(find src scripts -newer build/renderer -type f)" ] && { echo DERLENMEDI; exit 1; }; export D
one(){ s=$(date +%s%N); timeout 60 bash still.sh $1 $D/$(printf %05.2f $1).png 0.5 >/dev/null 2>$D/$1.err; echo -n "$1:$?:$((($(date +%s%N)-s)/1000000))ms "; }; export -f one; printf '%s\n' 1.2 2.4 3.1 5.0 7.5 11.8 13.3 13.8 16 19 22 23.5 | timeout 95 xargs -P4 -I{} bash -c 'one {}'; montage $D/??.??.png -tile 6x -geometry +4+4 $D/s.jpg
