cd /home/user/ozet; export H=index2.html K=2 N=2 D=k4; S=$(date +%s)
(seq 0 60 540; seq 1140 60 3180) | xargs -P4 -I{} sh -c 'nice -n 5 node cek4k.js film {} $(({}+60)) || echo HATA {}'
echo BITTI $(( $(date +%s)-S ))
