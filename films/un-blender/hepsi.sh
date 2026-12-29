cd /home/user/isblender; export SURE=1500
(for b in b1 b2 b3; do LP=2 bash cek.sh $b; done) & (for b in b6 b8 b5 b4; do LP=2 bash cek.sh $b; done) & wait
LP=1 bash cek.sh b7; LP=1 bash cek.sh b9; echo TAMAM
