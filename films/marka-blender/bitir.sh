cd /home/user/marka3d; V=/home/user/animation-project-skill-by-shaawn/outputs/bevira/v2/venv/bin/python; O=/home/user/animation-project-skill-by-shaawn/outputs/bevira/bevira-marka-blender-32sn.mp4
if [ ! -d dn ] || [ $(ls dn | wc -l) -lt 17 ]; then for i in 0 1 2 3; do $V buyut.py $i & done; wait; fi
rm -rf son; mkdir -p son r; cp dn/000.png r/000.png
for p in 0 1 2 3; do mkdir -p sp$p; rm -f sp$p/*; done
ara(){ ffmpeg -v error -y -framerate 2.7 -start_number $2 -i dn/%03d.png -frames:v 400 -vf "trim=end_frame=$3,minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" sp$1/%04d.png; }
ara 0 0 9 & ara 1 4 9 & ara 2 8 9 & wait; $V dik.py; ls son | wc -l
$V sesyap.py && $V kurgu.py && ffmpeg -v error -y -i k.mp4 -i ses/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -shortest -movflags +faststart $O; ls -la $O; echo BITIR TAMAM
