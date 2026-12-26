#!/usr/bin/env bash
# ses2.sh <çıktı.wav>   ElevenLabs müziği (telli çalgı) + doğa sesleri + damlalar, 25.58 sn
cd "$(dirname "$0")/../../outputs/bevira/ses"; A="aresample=48000,aformat=channel_layouts=stereo"
ffmpeg -v error -y -i muzik-2.mp3 -i isparta.mp3 -i jeju.mp3 -i kus.mp3 -i damla1.mp3 -i damla2.mp3 -filter_complex "
[0]$A,atrim=1.9:27,asetpts=PTS-STARTPTS,afade=t=in:d=0.5,afade=t=out:st=23:d=2,volume=3dB[m];
[1]$A,atrim=0:9.4,volume=17dB,afade=t=in:d=1,afade=t=out:st=8:d=1.4,adelay=2700:all=1[a];
[2]$A,atrim=0:9.6,volume=14dB,afade=t=in:d=1,afade=t=out:st=8.2:d=1.4,adelay=11000:all=1[b];
[3]$A,volume=8dB,afade=t=in:d=0.3,afade=t=out:st=2:d=1,asplit[k0][k1];[k0]adelay=7000:all=1[k];[k1]volume=-3dB,adelay=12300:all=1[kk];
[4]$A,volume=3dB,adelay=2350:all=1[d1];[5]$A,volume=3dB,adelay=19800:all=1[d2];
[m][a][b][k][kk][d1][d2]amix=inputs=7:normalize=0:duration=longest,apad,atrim=0:25.58[o]" -map "[o]" -c:a pcm_f32le /tmp/_h.wav
I=$(ffmpeg -hide_banner -nostats -i /tmp/_h.wav -af ebur128=framelog=quiet -f null - 2>&1 | awk '/ I:/{v=$2} END{print v}')
ffmpeg -v error -y -i /tmp/_h.wav -af "volume=$(python3 -c "print(-14.5-($I))")dB,alimiter=limit=0.8:level=false:attack=3:release=80" -ar 48000 "$1"; rm /tmp/_h.wav
