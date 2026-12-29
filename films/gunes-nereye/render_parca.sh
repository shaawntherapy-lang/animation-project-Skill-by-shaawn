#!/bin/bash
# render_parca.sh ilk son: yalnız bu 50'lik parçaları yeniden üretir, sonra birleştirir
cd /home/user/limon; R=/home/user/animation-project-skill-by-shaawn
seq $1 $2 | xargs -P4 -I{} sh -c 'n=50; [ {} = 43 ] && n=10; ./film $(({}*50)) $n | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset medium -crf 15 -threads 1 $(printf p/%02d {}).mp4'
ffmpeg -v error -y -f concat -i p/l.txt -i ses/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t 36 -movflags +faststart film.mp4 || exit 1
bash $R/films/bevira-logo/ekle.sh film.mp4 $R/outputs/bevira/gunes-nereye-erciyes.mp4 && echo BITTI
