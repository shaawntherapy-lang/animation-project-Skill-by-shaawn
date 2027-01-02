# story onizlemesi: 1080x1920, 30 kare; sabit fotograf + urunler, outro'suz
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 FOTO=1; mkdir -p on
p(){ ./film $1 $2 4 2 | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p on/$1.mkv; }
p 624 860 & p 860 1092 & p 1092 1272 & p 1272 1440 & wait
[ -s on/1440.mkv ] || { p 1440 2160 & p 2160 2864 & wait; }
for a in 624 860 1092 1272 1440 2160; do echo "file '$PWD/on/$a.mkv'"; done > on/l.txt
ffmpeg -v error -y -f concat -safe 0 -i on/l.txt -i log/ses-foto.wav -vf "fade=t=out:st=17.85:d=0.8:color=0xFAF6F1" -t 18.65 -c:v libx264 -preset fast -crf 18 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart ../bevira-sihirli-maske-story-v2-onizleme.mp4
