until [ $(ls /home/user/isblender/r/*[02468].png | wc -l) -ge 68 ] || ! pgrep -f final.py >/dev/null; do sleep 10; done; ls /home/user/isblender/r | wc -l
