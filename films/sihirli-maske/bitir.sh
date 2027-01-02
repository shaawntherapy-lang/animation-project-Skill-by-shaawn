cd "$(dirname "$0")"; B=../bevira-sihirli-maske-video
[ "$(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 pc/02700.mkv)" = 180 ] || { echo GECIS_EKSIK; exit 1; }
{ ls $PWD/pc/0*.mkv; ls /home/user/lg4/pc/*.mkv; } | sed "s/^/file '/;s/\$/'/" > log/l.txt
ffmpeg -v error -y -r 120 -f concat -safe 0 -i log/l.txt -i log/ses.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -c:a aac -b:a 320k -movflags +faststart $B-4K-120fps.mp4 && echo 4K
ffmpeg -v error -y -i $B-4K-120fps.mp4 -vf "scale=1080:1920:flags=area,tmix=frames=2,select='mod(n\,2)',setpts=N/60/TB" -r 60 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart $B-instagram.mp4 && echo OLDU
for f in $B-*.mp4; do ls -la $f; ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_packets,duration -of csv=p=0 $f; done
