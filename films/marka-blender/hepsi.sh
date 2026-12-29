cd /home/user/marka3d
bir(){ for d in 1 2 3; do rm -f f/$1/log.json; bash cek.sh $1 1; [ -s f/$1/log.json ] && return; echo "TEKRAR $1"; done; }
export SURE=1500 LP=2
(for b in b1 b3 b5 b7; do bir $b; done) & (for b in b2 b4 b6 b8; do bir $b; done) & wait; echo KAYIT TAMAM
