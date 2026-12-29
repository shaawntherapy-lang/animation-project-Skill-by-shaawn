cd /home/user/isblender
/home/user/animation-project-skill-by-shaawn/outputs/bevira/v2/venv/bin/python kurgu.py || exit 1
O=/home/user/animation-project-skill-by-shaawn/outputs/bevira/bevira-un-blender-30sn.mp4
ffmpeg -v error -y -i k.mp4 -i ses/mix.wav -map 0:v -map 1:a -c:v copy -af volume=-0.3dB -c:a aac -b:a 256k -t 30 -movflags +faststart $O && ls -la $O
