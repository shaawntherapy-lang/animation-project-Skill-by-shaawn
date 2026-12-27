#!/usr/bin/env bash
# Müzik + damla + 8 katman damlası (her katmanda biraz daha tiz) + şişe dalışı; -14 LUFS, sonda ses söner. sessiz.mp4 -> $1
set -e; OUT=$(realpath -m "$1"); cd "$(dirname "$0")/../../outputs/bevira/sekiz"; A="aresample=48000,aformat=channel_layouts=stereo"
F="[0]$A,volume='if(lt(t,2.2),4.5+9*max(0,1.1-t),1)':eval=frame,adelay=360:all=1[m];[1]$A,volume=3dB,adelay=2530:all=1[d];[2]$A,highpass=f=60,volume=-1dB,adelay=13330:all=1[s];[3]$A,asplit=8$(for i in 0 1 2 3 4 5 6 7; do printf "[k$i]"; done);"; M="[m][d][s]"
for i in 0 1 2 3 4 5 6 7; do r=$(python3 -c "print(2**([0,2,4,7,9,12,14,16][$i]/12)*.8)"); ms=$(python3 -c "print(round((5.9+.75+.68*$i-.23/$r)*1000))"); F+="[k$i]asetrate=48000*$r,aresample=48000,volume=-3dB,adelay=$ms:all=1[p$i];"; M+="[p$i]"; done
ffmpeg -v error -y -i ses/muzik.mp3 -i ses/damla1.mp3 -i ses/dalis1.mp3 -i ses/damla1.mp3 -filter_complex "$F${M}amix=inputs=11:normalize=0:duration=longest,apad,atrim=0:25[o]" -map "[o]" -c:a pcm_f32le ses/ham.wav
I=$(ffmpeg -hide_banner -nostats -i ses/ham.wav -af ebur128=framelog=quiet -f null - 2>&1 | awk '/ I:/{v=$2} END{print v}'); echo "ham $I LUFS"
AF="volume=$(python3 -c "print(-13.9-($I))")dB,alimiter=limit=0.82:level=false:attack=3:release=80,afade=t=out:st=23.4:d=1.55:curve=hsin"
if [ -f sessiz.mp4 ]; then ffmpeg -v error -y -i sessiz.mp4 -i ses/ham.wav -map 0:v -map 1:a -af "$AF" -t 25 -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart "$OUT"; else ffmpeg -v error -y -i ses/ham.wav -af "$AF" ses/deneme.wav; OUT=ses/deneme.wav; fi
ffmpeg -hide_banner -nostats -i "$OUT" -vn -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | awk '/ I:/{i=$2}/Peak:/{p=$2}END{print i" LUFS, tepe "p}'
