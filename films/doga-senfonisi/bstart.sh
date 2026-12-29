#!/bin/bash
V=/home/user/animation-project-skill-by-shaawn/outputs/bevira/v2/venv/bin/python; B=/home/user/animation-project-skill-by-shaawn/films/bin-yillik-dokunus/buyut.py
ls kare/{r1,r2,r3,d1,d2,j1,z1,p1}.png | xargs -P4 -I{} sh -c 'f=$(basename {} .png); [ -f b/$f.png ] || '"$V $B"' {} b/$f.png 1 2 && echo $f $(date +%T)'
