cd /home/user/senfoni; for k in r1 r2 r3 d1 d2 j1 z1; do f=b/$k.png; [ -f $f ] || f=kare/$k.png; convert $f -filter Lanczos -resize 1512x2688! -quality 95 film/assets/img/$k.jpg; done
