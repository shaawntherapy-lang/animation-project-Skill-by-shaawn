cd /home/user/marka3d
bir(){ for d in 1 2 3; do rm -f f/$1/log.json; bash cek.sh $1 1; [ -s f/$1/log.json ] && return; echo "TEKRAR $1"; done; }
export SURE=1500 LP=2 ARA=.8
(for b in b4 b5 b8; do bir $b; done) & (for b in b6 b7 b9; do bir $b; done) & wait; echo KAYIT TAMAM
