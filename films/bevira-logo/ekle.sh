#!/bin/bash
# ekle.sh film.mp4 cikis.mp4 [gecis_sn=1.3] [film_bitis_sn] [uzat_sn=0]: Bevira logo kapanışını filmin sonuna yumuşak geçişle ekler (1080x1920, 60 fps)
# uzat_sn: son kareyi geçiş sırasında bu kadar bekletir (yazı okunabilsin diye)
set -e; U=${5:-0}; F=$1; O=$2; G=${3:-1.3}; L=${LOGO:-$(dirname "$0")/bevira-logo.mp4}
D=${4:-$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "$F")}
B=$(python3 -c "print(round($D+$U-$G,3))"); MS=$(python3 -c "print(int(($D+$U-$G)*1000))")
ffmpeg -v error -y -i "$F" -i "$L" -filter_complex "[0:v]trim=0:$D,setpts=PTS-STARTPTS,fps=60,scale=1080:1920,format=yuv420p,tpad=stop_mode=clone:stop_duration=$U,settb=1/60[a];[1:v]fps=60,format=yuv420p,settb=1/60[b];[a][b]xfade=transition=fade:duration=$G:offset=$B[v];[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:$(python3 -c "print($D+$U)"),afade=t=out:st=$B:d=$G[x];[1:a]aresample=48000,adelay=$MS:all=1[y];[x][y]amix=2:normalize=0:duration=longest,alimiter=limit=0.84:level=0[s]" -map "[v]" -map "[s]" -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart "$O"
