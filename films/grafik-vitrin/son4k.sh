# 4K120 parçaları ekle; Instagram için 1080p60 kopyayı 4K'dan küçült
cd /home/user/ozet; B=/home/user/animation-project-skill-by-shaawn/outputs/bevira/bevira-tum-urunler-grafik-vitrin
bash film4k.sh | tee log/4k.txt; grep -q HATA log/4k.txt && exit 1
ls k4/*.mkv | sed "s#^#file '../#;s#\$#'#" > log/l4.txt
ffmpeg -v error -y -r 120 -f concat -safe 0 -i log/l4.txt -i ses/son2.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -c:a aac -b:a 320k -movflags +faststart -t 27 $B-4K-120fps.mp4 || exit 1
ffmpeg -v error -y -i $B-4K-120fps.mp4 -vf "scale=1080:1920:flags=area,tmix=frames=2,select='mod(n\,2)',setpts=N/60/TB" -r 60 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart $B-v3-instagram.mp4 && echo OLDU
