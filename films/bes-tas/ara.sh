#!/bin/bash
# ara.sh PLAN FPS: seyrek kareleri büyütür, 60 fps'e tamamlar
cd /home/user/krem; mkdir -p ara/$1; V=/home/user/animation-project-skill-by-shaawn/outputs/bevira/v2/venv/bin/python
nice -n 6 $V buyut2.py $1 && ffmpeg -v error -y -framerate $2 -pattern_type glob -i "ara/$1/*.png" -vf "minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" -threads 2 -c:v libx264 -preset veryfast -crf 8 -g 30 -pix_fmt yuv420p ara/$1.mp4 && echo "ARA $1"
