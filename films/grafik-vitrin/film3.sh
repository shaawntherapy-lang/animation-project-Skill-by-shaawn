cd /home/user/ozet; export N=8 D=r H=index2.html K=2; mkdir -p r; rm -f r/*; S=$(date +%s)
node cek2.js film 0 78 & node cek2.js film 78 160 & node cek2.js film 160 242 & node cek2.js film 242 308 & wait; echo BITTI $(( $(date +%s)-S ))
