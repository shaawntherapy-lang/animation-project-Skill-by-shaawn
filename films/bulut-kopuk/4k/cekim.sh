# tüm parçalar: iki film + logo kapanışı, 4K120 HEVC; parçalar birleşince yeniden sıkıştırma yok
cd /home/user; T=GOREV_KLASORU; V=/home/user/animation-project-skill-by-shaawn/outputs/bevira/v2/venv/bin/python
until grep -q HEPSI $T/biha27ja4.output && grep -q TAMIR_BITTI $T/bqvrif5ck.output; do sleep 5; done
(cd kk; $V hazirla4.py) & (cd ll; $V hazirla4.py) & wait; ls -la kk/veri ll/veri > kk/log/veri.txt; echo VERI_HAZIR $(date +%T)
mkdir -p kk/pc ll/pc lg4/pc
export X="-c:v libx265 -preset fast -crf 16 -x265-params log-level=error:open-gop=0:range=limited:keyint=120:min-keyint=1:pools=2:frame-threads=1:colorprim=bt709:transfer=bt709:colormatrix=bt709 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709:out_range=tv"
export R="-f rawvideo -pix_fmt rgb24 -s 2160x3840 -r 120"
bir(){ cd /home/user/$1; o=pc/$(printf %05d $2).mkv; say(){ ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $o 2>/dev/null; }; [ "$(say)" = $3 ] && return
 for d in 1 2; do if [ $1 = lg4 ]; then ./logo4k $2 $(($2+$3)); else ./film4h $2 $3 1 120; fi | ffmpeg -v error -y $R -i - $X $o; [ "$(say)" = $3 ] && break; echo TEKRAR $1 $2; done; }
# geçiş: film kareleri + logo kareleri çapraz erir
gecis(){ cd /home/user/$1; o=pc/$(printf %05d $2).mkv; ffmpeg -v error -y $R -i <(./film4h $2 $3 1 120) $R -i <(cd ../lg4; ./logo4k 0 180) -filter_complex "[0:v]format=gbrp,settb=1/120[a];[1:v]format=gbrp,settb=1/120[b];[a][b]xfade=transition=fade:duration=$4:offset=0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map "[v]" ${X% -vf*} $o; echo "gecis $1 $(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $o)"; }
export -f bir gecis
{ for i in $(seq 0 60 4061); do n=$((4062-i)); echo bir kk $i $((n<60?n:60)); done; echo gecis kk 4062 162 1.35
  for i in $(seq 0 60 4163); do n=$((4164-i)); echo bir ll $i $((n<60?n:60)); done; echo gecis ll 4164 156 1.3
  for i in $(seq 180 60 1223); do n=$((1224-i)); echo bir lg4 $i $((n<60?n:60)); done; } | xargs -P4 -I{} bash -c '{}'
echo CEKIM_BITTI $(date +%T)
