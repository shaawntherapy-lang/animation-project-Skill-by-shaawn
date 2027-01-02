# 4K 120 kare: 4 parca ayni anda (her biri tek cekirdek); sonda logoya yumusak gecis
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
R="-f rawvideo -pix_fmt rgb24 -s 2160x3840 -r 120"
X="-c:v libx265 -preset fast -crf 16 -x265-params log-level=error:open-gop=0:range=limited:keyint=120:min-keyint=1:pools=1:frame-threads=1:colorprim=bt709:transfer=bt709:colormatrix=bt709 -pix_fmt yuv420p"
export R X
par(){ a=$1; o=pc/$(printf %05d $a).mkv; [ -s $o ] && exit 0; ./film $a $((a+60)) 1 1 | ffmpeg -v error -y $R -i - -vf scale=out_color_matrix=bt709:out_range=tv -r 120 $X pc/g$a.mkv && mv pc/g$a.mkv $o && echo $a $(date +%T) >> log/ilerleme.txt; }
export -f par
seq 0 60 2640 | xargs -P4 -I{} bash -c 'par {}'
V=$PWD; export OMP_NUM_THREADS=2
ffmpeg -v error -y $R -i <(./film 2700 2880 1 1) $R -i <(cd /home/user/lg4; ./logo4k 0 180) -filter_complex "[0:v]format=gbrp,settb=1/120,setpts=N[a];[1:v]format=gbrp,settb=1/120,setpts=N[b];[a][b]xfade=transition=fade:duration=1.35:offset=0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map "[v]" -frames:v 180 -r 120 ${X/pools=1/pools=4} pc/g.mkv && mv pc/g.mkv pc/02700.mkv
echo BITTI $(date +%T) >> log/ilerleme.txt
