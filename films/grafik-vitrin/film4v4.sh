cd /home/user/ozet; export H=index3.html K=0 N=2 D=k5; S=$(date +%s)
seq 0 60 3780 | xargs -P4 -I{} sh -c 'nice -n 5 node cek4v4.js film {} $(({}+60)) || echo HATA {}'
echo BITTI $(( $(date +%s)-S ))
