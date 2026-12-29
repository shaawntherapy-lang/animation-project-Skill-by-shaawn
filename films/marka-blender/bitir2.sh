cd /home/user/marka3d; until grep -q "BİTTİ" log/kurgu2.txt; do sleep 2; done
O=/home/user/animation-project-skill-by-shaawn/outputs/bevira/bevira-marka-blender-v2.mp4; S=/tmp/claude-0/s/398439586086/scratchpad
ffmpeg -v error -y -i k.mp4 -i ses/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -shortest -movflags +faststart $O; ffprobe -v error -show_entries stream=width,height,r_frame_rate,nb_frames,duration -of csv=p=0 $O
ffmpeg -v error -y -ss 34.9 -i $O -vf "select='not(mod(n,10))',scale=250:-1,tile=8x2" -frames:v 1 -update 1 $S/t.jpg &
ffmpeg -hide_banner -nostats -i $O -vf "scale=270:-1,blackdetect=d=0.03:pic_th=0.95,freezedetect=n=0.0003:d=0.8" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_|freeze_|I:  |Peak:" | tail -8; wait; echo HAZIR
