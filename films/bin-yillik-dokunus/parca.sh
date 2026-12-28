#!/bin/bash
# parca.sh ilk son: 50 karelik parçaları üretir (toplam 2184 kare = 0..43)
cd /home/user/bugday; mkdir -p p
seq $1 $2 | xargs -P4 -I{} sh -c 'n=50; [ {} = 43 ] && n=34; ./film $(({}*50)) $n | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset medium -crf 15 -threads 1 $(printf p/%02d {}).mp4'
