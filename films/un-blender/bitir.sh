cd /home/user/isblender; bash bekle.sh; [ $(ls r/*[02468].png | wc -l) -ge 68 ] || { echo EKSIK; tail -3 log/k?.txt; exit 1; }
pkill -f "final.py -- [01] 2 2"
rm -rf dn son; mkdir dn son; i=0; for f in r/*[02468].png; do cp $f dn/$(printf %03d $i).png; i=$((i+1)); done; cp r/134.png dn/$(printf %03d $i).png
ffmpeg -v error -y -framerate 13.36 -i dn/%03d.png -vf "minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" son/%04d.png; ls son | wc -l
/home/user/animation-project-skill-by-shaawn/outputs/bevira/v2/venv/bin/python kurgu.py
O=/home/user/animation-project-skill-by-shaawn/outputs/bevira/bevira-un-blender-30sn.mp4
ffmpeg -v error -y -i k.mp4 -i ses/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t 30 -movflags +faststart $O; ls -la $O
