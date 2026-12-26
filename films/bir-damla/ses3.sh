#!/usr/bin/env bash
# ses3.sh <şarkı.wav> <çıktı.mp4>   v2 filmine müşterinin şarkısı: baştan başlar, doğa sesleri altta çok hafif, sonda ses ve görüntü birlikte söner
set -e; S=$(realpath "$1"); OUT=$(realpath -m "$2"); cd "$(dirname "$0")/../../outputs/bevira"; A="aresample=48000,aformat=channel_layouts=stereo"; T=$(mktemp -d)
ffmpeg -v error -y -i "$S" -i ses/isparta.mp3 -i ses/jeju.mp3 -i ses/damla1.mp3 -i ses/damla2.mp3 -filter_complex "
[0]$A,atrim=0:25.58,asetpts=PTS-STARTPTS,afade=t=in:d=0.05[m];
[1]$A,atrim=0:9.4,volume=7dB,afade=t=in:d=1,afade=t=out:st=8:d=1.4,adelay=2700:all=1[a];
[2]$A,atrim=0:9.6,volume=4dB,afade=t=in:d=1,afade=t=out:st=8.2:d=1.4,adelay=11000:all=1[b];
[3]$A,volume=-1dB,adelay=2350:all=1[d1];[4]$A,volume=-1dB,adelay=19800:all=1[d2];
[m][a][b][d1][d2]amix=inputs=5:normalize=0:duration=longest,apad,atrim=0:25.58[o]" -map "[o]" -c:a pcm_f32le $T/h.wav
I=$(ffmpeg -hide_banner -nostats -i $T/h.wav -af ebur128=framelog=quiet -f null - 2>&1 | awk '/ I:/{v=$2} END{print v}')
ffmpeg -v error -y -i bir-damla-iki-toprak-1080p60.mp4 -i $T/h.wav -filter_complex "[0:v]fade=t=out:st=24.6:d=0.95[v];[1:a]volume=$(python3 -c "print(-14.2-($I))")dB,alimiter=limit=0.8:level=false:attack=3:release=80,afade=t=out:st=21.7:d=3.75:curve=hsin[a]" -map "[v]" -map "[a]" -t 25.583 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 320k -ar 48000 -movflags +faststart "$OUT"; rm -r $T
