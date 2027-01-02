# hizli onizleme: 1080x1920, 30 kare, logo ve ses dahil
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1; mkdir -p on; rm -f on/*
p(){ ./film $1 $2 4 2 | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p on/$1.mkv; }
for a in 0 720 1440 2160; do p $a $((a==2160?2864:a+720)) & done; wait
for a in 0 720 1440 2160; do echo "file '$PWD/on/$a.mkv'"; done > on/l.txt
ffmpeg -v error -y -f concat -safe 0 -i on/l.txt -i /home/user/logo/bevira-logo.mp4 -i log/ses.wav -filter_complex "[0:v]fps=30,settb=1/30,format=yuv420p[a];[1:v]fps=30,scale=1080:1920,settb=1/30,format=yuv420p[b];[a][b]xfade=transition=fade:duration=1.35:offset=22.5[v]" -map "[v]" -map 2:a -t 32.7 -c:v libx264 -preset veryfast -crf 19 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart ../bevira-sihirli-maske-onizleme.mp4
