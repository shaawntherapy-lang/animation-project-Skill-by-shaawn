#!/bin/bash
cd /home/user/krem; A=/home/user/animation-project-skill-by-shaawn; V=$A/outputs/bevira/v2/venv/bin/python; mkdir -p ara/{A,B,C,D,E}
for w in 0 1; do (for p in A B C D E; do $V buyut2.py $p $w 2 || echo HATA $p; done) & done; wait; echo BUYUTME
$V kontrol.py || { echo BOZUK; exit 1; }
(./ara.sh A 4; ./ara.sh E 1.5; ./ara.sh B 8) & (./ara.sh C 10; ./ara.sh D 4) & wait
for i in 0 1 2 3; do $V post.py yap $i 4 & done; wait; echo POST
for i in 0 1 2 3; do echo "file 'son$i.mp4'"; done > ara/l.txt; ffmpeg -v error -y -f concat -i ara/l.txt -c copy log/film.mp4
(cd ses && python3 sesmix.py)
ffmpeg -v error -y -i log/film.mp4 -i $A/films/bevira-logo/bevira-logo.mp4 -i ses/son.wav -filter_complex "[0:v]fps=60,format=yuv420p,settb=1/60[a];[1:v]fps=60,format=yuv420p,settb=1/60[b];[a][b]xfade=transition=fade:duration=1.3:offset=25.2[v]" -map "[v]" -map 2:a -t 35.4 -c:v libx264 -preset fast -crf 19 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart $A/outputs/bevira/bevira-bes-tas.mp4; echo TAMAM
