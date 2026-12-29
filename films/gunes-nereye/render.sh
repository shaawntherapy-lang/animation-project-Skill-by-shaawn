#!/bin/bash
# büyütmeleri bekle -> dokular -> 2160 kare -> ses -> logo kapanışı
cd /home/user/limon; R=/home/user/animation-project-skill-by-shaawn; P=$R/outputs/bevira/v2/venv/bin/python
for i in $(seq 200); do [ "$(ls b/{a1,a2,b1,b2,c1,e1,e2,g1,k_kole}.png 2>/dev/null | wc -l)" = 9 ] && ! pgrep -f buyut.py >/dev/null && break; sleep 10; done
$P hazirla.py > log/hazir.txt 2>&1 || { echo HAZIRLA HATA; exit 1; }
grep -q gecici log/hazir.txt && { echo EKSIK BUYUTME; cat log/hazir.txt; exit 1; }
echo dokular tamam $(date +%T); mkdir -p p; rm -f p/*.mp4
seq 0 43 | xargs -P4 -I{} sh -c 'n=50; [ {} = 43 ] && n=10; ./film $(({}*50)) $n | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset medium -crf 15 -threads 1 $(printf p/%02d {}).mp4'
for i in $(seq -w 0 43); do echo "file $i.mp4"; done > p/l.txt
ffmpeg -v error -y -f concat -i p/l.txt -i ses/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t 36 -movflags +faststart film.mp4 || exit 1
bash $R/films/bevira-logo/ekle.sh film.mp4 $R/outputs/bevira/gunes-nereye-erciyes.mp4 && echo BITTI $(date +%T)
