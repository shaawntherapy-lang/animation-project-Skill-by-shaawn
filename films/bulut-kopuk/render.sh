#!/bin/bash
cd /home/user/kopuk; mkdir -p p; rm -f p/*.mp4
seq 0 29 | xargs -P4 -I{} sh -c './film $(({}*50)) 50 | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset medium -crf 15 -threads 1 $(printf p/%02d {}).mp4'
for i in $(seq -w 0 29); do echo "file $i.mp4"; done > p/l.txt
O=/home/user/animation-project-skill-by-shaawn/outputs/bevira/bulut-kopuk.mp4
ffmpeg -v error -y -f concat -i p/l.txt -i ses/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t 25 -movflags +faststart $O
ffprobe -v error -count_packets -show_entries stream=codec_type,width,height,r_frame_rate,nb_read_packets -show_entries format=duration,size -of csv $O
