cd /home/user/ozet; S=$(date +%s)
r(){ for x in "$@"; do node cek.js film ${x/-/ } || echo HATA $x; done; }
r 0-120 480-600 960-1080 & r 120-240 600-720 1080-1200 & r 240-360 720-840 1200-1350 & r 360-480 840-960 1350-1500 & wait; echo BITTI $(( $(date +%s)-S ))
