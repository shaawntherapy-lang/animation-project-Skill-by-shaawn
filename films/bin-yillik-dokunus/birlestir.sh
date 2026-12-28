#!/bin/bash
cd /home/user/bugday; R=/home/user/animation-project-skill-by-shaawn; for i in $(seq -w 0 43); do echo "file $i.mp4"; done > p/l.txt
ffmpeg -v error -y -f concat -i p/l.txt -i ses/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t 36.4 -movflags +faststart film.mp4 && bash $R/films/bevira-logo/ekle.sh film.mp4 $R/outputs/bevira/bin-yillik-dokunus.mp4 && echo BITTI $(date +%T)
