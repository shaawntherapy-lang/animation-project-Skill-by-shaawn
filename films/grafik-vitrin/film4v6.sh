# v6: rafta logo/slogan yok, 30,0. saniyede gül tarlası + logo kapanışına 1,35 sn yumuşak geçiş (4K120) + Instagram kopyası (1080p60)
# önce: export H=index5.html K=0 N=2 D=k7; 3360..3720 arası parçalar cek4v4.js ile çekilir
cd /home/user/ozet; B=/home/user/animation-project-skill-by-shaawn/outputs/bevira/bevira-tum-urunler-v6
G=1.35; BS=30; N=4824; R="-f rawvideo -pix_fmt rgb24 -s 2160x3840 -r 120"
X="-c:v libx265 -preset fast -crf 16 -x265-params log-level=error:open-gop=0:range=limited:keyint=120:min-keyint=1:pools=4:frame-threads=2:colorprim=bt709:transfer=bt709:colormatrix=bt709 -pix_fmt yuv420p"
printf "file '../k7/3600.mkv'\nfile '../k7/3660.mkv'\nfile '../k7/3720.mkv'\n" > log/g.txt
(sed -e "/PAR,C(29)/s/; A(PAR,C(29),-15,.34)//" -e "s/ham3/ham4/g;s/son3/son4/g" ses/sesmix3.py > ses/sesmix4.py; grep -c 'PAR,C(29)' ses/sesmix4.py; cd ses; python3 sesmix4.py; cd ..
 ffmpeg -v error -y -i ses/son4.wav -i /home/user/logo/bevira-logo.mp4 -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:31.35,afade=t=out:st=$BS:d=$G[x];[1:a]aresample=48000,adelay=30000:all=1[y];[x][y]amix=2:normalize=0:duration=longest,alimiter=limit=0.84:level=0,apad,atrim=0:40.2[s]" -map "[s]" ses/v6.wav; echo SES) & 
ffmpeg -v error -y -r 120 -f concat -safe 0 -i log/g.txt $R -i <(cd /home/user/lg4; ./logo4k 0 180) -filter_complex "[0:v]scale=in_color_matrix=bt709:in_range=tv,format=gbrp,settb=1/120,setpts=N[a];[1:v]format=gbrp,settb=1/120,setpts=N[b];[a][b]xfade=transition=fade:duration=$G:offset=0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map "[v]" -frames:v 180 -r 120 $X k7/gecis.mkv || exit 1
wait; [ "$(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 k7/gecis.mkv)" = 180 ] || { echo GECIS_EKSIK; exit 1; }
{ ls /home/user/ozet/k6/*.mkv | head -56; for i in 3360 3420 3480 3540; do echo /home/user/ozet/k7/$i.mkv; done; echo /home/user/ozet/k7/gecis.mkv; ls /home/user/lg4/pc/*.mkv; } | sed "s/^/file '/;s/\$/'/" > log/l7.txt
ffmpeg -v error -y -r 120 -f concat -safe 0 -i log/l7.txt -i ses/v6.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -c:a aac -b:a 320k -movflags +faststart $B-4K-120fps.mp4 && echo 4K $(date +%T)
ffmpeg -v error -y -i $B-4K-120fps.mp4 -vf "scale=1080:1920:flags=area,tmix=frames=2,select='mod(n\,2)',setpts=N/60/TB" -r 60 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart $B-instagram.mp4 && echo OLDU $(date +%T)
