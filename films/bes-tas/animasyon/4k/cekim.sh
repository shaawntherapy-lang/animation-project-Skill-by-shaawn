# Kış filmi (Beş Taş, kızılgerdan) 4K 120 kare: film 0-26,5 sn + logo kapanışına 1,3 sn geçiş + Instagram kopyası
cd /home/user/tas4; A=/home/user/animation-project-skill-by-shaawn; export PYTHONPATH=$PWD NUMEXPR_NUM_THREADS=1 NUMEXPR_MAX_THREADS=1 PY=$A/outputs/bevira/v2/venv/bin/python
say(){ ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $1 2>/dev/null; }; export -f say
for tur in 1 2; do seq 0 60 3120 | xargs -P4 -I{} bash -c '[ "$(say pc/$(printf %05d {}).mkv)" = 60 ] || $PY film4.py x {} 60; echo {} $(date +%T)'; done
for i in $(seq 0 60 3120); do [ "$(say pc/$(printf %05d $i).mkv)" = 60 ] || { echo EKSIK $i; exit 1; }; done
echo FILM $(date +%T)
for i in 02940 03000 03060 03120; do echo "file 'pc/$i.mkv'"; done > g.txt
# geçiş: 3000-3024 film, 3024'ten sonra 156 karelik erime, logo 180. kareye kadar
ffmpeg -v error -y -r 120 -f concat -safe 0 -i g.txt -f rawvideo -pix_fmt rgb24 -s 2160x3840 -r 120 -i <(cd /home/user/lg4; ./logo4k 0 180) -filter_complex "[0:v]scale=in_color_matrix=bt709:in_range=tv,format=gbrp,settb=1/120,setpts=N,trim=start_frame=60,setpts=N[a];[1:v]format=gbrp,settb=1/120,setpts=N[b];[a][b]xfade=transition=fade:duration=1.3:offset=0.2,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map "[v]" -frames:v 204 -r 120 -c:v libx265 -preset fast -crf 16 -x265-params log-level=error:open-gop=0:range=limited:keyint=120:min-keyint=1:pools=4:frame-threads=2:colorprim=bt709:transfer=bt709:colormatrix=bt709 -pix_fmt yuv420p gecis.mkv
[ "$(say gecis.mkv)" = 204 ] || { echo GECIS_EKSIK; exit 1; }
{ for i in $(seq 0 60 2940); do echo "file '$PWD/pc/$(printf %05d $i).mkv'"; done; echo "file '$PWD/gecis.mkv'"; ls /home/user/lg4/pc/*.mkv | sed "s/^/file '/;s/\$/'/"; } > l.txt
B=$A/outputs/bevira/bevira-kis-bes-tas
ffmpeg -v error -y -r 120 -f concat -safe 0 -i l.txt -i /home/user/tas2/ses/son.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -c:a aac -b:a 320k -movflags +faststart $B-4K-120fps.mp4 || exit 1
echo 4K $(date +%T)
ffmpeg -v error -y -i $B-4K-120fps.mp4 -vf "scale=1080:1920:flags=area,tmix=frames=2,select='mod(n\,2)',setpts=N/60/TB" -r 60 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart $B-instagram.mp4 && echo OLDU $(date +%T)
