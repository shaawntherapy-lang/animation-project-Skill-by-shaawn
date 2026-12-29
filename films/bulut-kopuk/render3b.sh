#!/bin/bash
# yalnız son bölüm (30,8 sn sonrası) + logo kapanışı -> bulut-kopuk-v6.mp4
cd /home/user/kopuk; R=/home/user/animation-project-skill-by-shaawn
seq 37 42 | xargs -P4 -I{} sh -c './film3 $(({}*50)) 50 | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset medium -crf 15 -threads 1 $(printf p2/%02d {})b.mp4'
(for i in $(seq -w 0 36); do echo "file $i.mp4"; done; for i in 37 38 39 40 41 42; do echo "file ${i}b.mp4"; done) > p2/l3.txt
ffmpeg -v error -y -f concat -i p2/l3.txt -i ses/mix3.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t 35.3 p2/film3.mp4
bash $R/films/bevira-logo/ekle.sh p2/film3.mp4 $R/outputs/bevira/bulut-kopuk-erciyes.mp4 1.35 35.2; echo son
