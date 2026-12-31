cd /home/user/ozet; export H=index4.html K=0 N=2 D=k6
for tur in 1 2 3; do eks=(); for i in $(seq 1860 60 2220); do n=$(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 k6/$i.mkv 2>/dev/null); [ "$n" = 60 ] || eks+=($i); done; [ ${#eks[@]} = 0 ] && break; printf '%s\n' "${eks[@]}" | xargs -P3 -I{} sh -c 'node cek4v4.js film {} $(({}+60)) || echo HATA {}'; done
rm -f *v5_yok; bash son4v5.sh && echo V5_BITTI
