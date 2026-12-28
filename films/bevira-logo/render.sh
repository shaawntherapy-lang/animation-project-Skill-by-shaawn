# 612 kare = 10,2 sn. İki parça yan yana (2'şer çekirdek)
for p in 0 1; do OMP_NUM_THREADS=2 ./logo $((p*306)) $((p*306+306)) | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -framerate 60 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset medium -crf 14 -color_primaries bt709 -color_trc bt709 -colorspace bt709 gec/p$p.mp4 & done; wait
printf "file p0.mp4\nfile p1.mp4\n" > gec/l.txt
ffmpeg -v error -y -f concat -i gec/l.txt -i ses/mix.wav -c:v copy -c:a aac -b:a 256k -movflags +faststart bevira-logo.mp4; echo bitti
