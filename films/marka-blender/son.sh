cd /home/user/marka3d
until grep -q "KAYIT TAMAM" log/hepsi.txt; do sleep 4; done
for d in 1 2 3; do nice -n 2 /root/blender/blender -b --python son.py -- 0 1 3 > log/son.txt 2>&1; [ $(ls r1/*.png | wc -l) -ge 31 ] && break; done; echo SON TAMAM
