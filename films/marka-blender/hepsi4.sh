cd /home/user/marka3d; until grep -q "KAYIT TAMAM" log/hepsi.txt; do sleep 3; done
bir(){ for d in 1 2 3; do rm -f f/$1/log.json; bash cek.sh $1 1; [ -s f/$1/log.json ] && return; echo "TEKRAR $1"; done; }
export SURE=1500 LP=1 ARA=.8
(bir b4; bir b7) & (bir b6; bir b5) & wait; echo KAYIT4 TAMAM
