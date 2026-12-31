# birleştir + ses (film sesi söner, logo sesi girer) + Instagram kopyası
cd /home/user; B=/home/user/animation-project-skill-by-shaawn/outputs/bevira
yap(){ d=$1; ad=$2; ses=$3; D=$4; G=$5; N=$6; BS=$(python3 -c "print(round($D-$G,3))"); MS=$(python3 -c "print(int(round(($D-$G)*1000)))"); TS=$(python3 -c "print($N/120)")
 { ls /home/user/$d/pc/*.mkv; ls /home/user/lg4/pc/*.mkv; } | sed "s/^/file '/;s/\$/'/" > $d/log/l.txt
 ffmpeg -v error -y -i $ses -i /home/user/logo/bevira-logo.mp4 -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:$D,afade=t=out:st=$BS:d=$G[x];[1:a]aresample=48000,adelay=$MS:all=1[y];[x][y]amix=2:normalize=0:duration=longest,alimiter=limit=0.84:level=0,apad,atrim=0:$TS[s]" -map "[s]" $d/log/ses.wav
 ffmpeg -v error -y -r 120 -f concat -safe 0 -i $d/log/l.txt -i $d/log/ses.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -c:a aac -b:a 320k -movflags +faststart $B/$ad-4K-120fps.mp4
 ffmpeg -v error -y -i $B/$ad-4K-120fps.mp4 -vf "scale=1080:1920:flags=area,tmix=frames=2,select='mod(n\,2)',setpts=N/60/TB" -r 60 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart $B/$ad-instagram.mp4; echo OLDU $ad $(date +%T); }
yap kk bulut-kopuk-karakter /home/user/kopuk/ses/mix3.wav 35.2 1.35 5286 & yap ll gunes-nereye-karakter /home/user/limon/ses/mix.wav 36 1.3 5388 & wait
