#!/bin/bash
# müzik + efekt miksi -> ses/mix.wav (-14 LUFS)
cd /home/user/kopuk/ses
ffmpeg -v error -y -i muzik.mp3 -i ruzgar.mp3 -i kopuk.mp3 -i su.mp3 -i esinti.mp3 -filter_complex "
[0]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:25[m];
[1]aformat=sample_rates=48000:channel_layouts=stereo,volume=15dB,afade=t=in:d=0.5,atrim=0:25,volume='if(between(t,10,12.5),.45,1)':eval=frame[r];
[2]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=300,asplit=3[k1][k2][k3];
[k1]atrim=0:2.6,volume=17dB,afade=t=in:d=0.4,afade=t=out:st=2:d=0.6,adelay=4900:all=1[a1];[k2]atrim=4:6.7,asetpts=PTS-STARTPTS,volume=15dB,afade=t=in:d=0.3,afade=t=out:st=2.1:d=0.6,adelay=12450:all=1[a2];[k3]atrim=8:12,asetpts=PTS-STARTPTS,volume=15dB,afade=t=in:d=0.4,afade=t=out:st=2.8:d=1.2,adelay=18300:all=1[a3];
[3]aformat=sample_rates=48000:channel_layouts=stereo,asplit=3[w1][w2][w3];[w1]volume=11dB,adelay=14950:all=1[b1];[w2]volume=12dB,adelay=17150:all=1[b2];[w3]volume=6dB,atrim=0:1.2,adelay=11200:all=1[b3];
[4]aformat=sample_rates=48000:channel_layouts=stereo,asplit=3[e1][e2][e3];[e1]atempo=0.6,volume=15dB,adelay=3500:all=1[c1];[e2]volume=14dB,adelay=6950:all=1[c2];[e3]volume=12dB,adelay=17200:all=1[c3];
[m][r][a1][a2][a3][b1][b2][b3][c1][c2][c3]amix=inputs=11:normalize=0:duration=first,apad,atrim=0:25[o]" -map "[o]" -c:a pcm_s24le ham.wav
I=$(ffmpeg -hide_banner -nostats -i ham.wav -af ebur128=framelog=quiet -f null - 2>&1 | awk '/ I:/{i=$2}END{print i}'); D=$(python3 -c "print(-13.8-($I))"); echo ham $I
ffmpeg -v error -y -i ham.wav -af "volume=${D}dB,alimiter=limit=0.82:level=false:attack=3:release=80,afade=t=out:st=23.3:d=1.65:curve=hsin" -ar 48000 -c:a pcm_s24le mix.wav
ffmpeg -hide_banner -nostats -i mix.wav -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E ' I:|Peak:'
