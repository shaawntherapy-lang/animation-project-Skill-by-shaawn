#!/bin/bash
# ara.sh PLAN FPS: büyütülmüş kareleri 60 fps'e tamamlar
cd /home/user/krem
ffmpeg -v error -y -framerate $2 -pattern_type glob -i "ara/$1/*.png" -vf "minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" -threads 2 -c:v libx264 -preset veryfast -crf 8 -g 30 -pix_fmt yuv420p ara/$1.mp4 && echo "ARA $1"
