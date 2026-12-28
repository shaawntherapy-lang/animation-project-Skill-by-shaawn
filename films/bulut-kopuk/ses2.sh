#!/bin/bash
# anlatım (kullanıcının kendi sesi) + müzik + efekt -> ses/mix3.wav
cd /home/user/kopuk/ses
S(){ echo "[v$1]atrim=$2:$3,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print($3-$2-0.12)"):d=0.12,adelay=$(python3 -c "print(int(($2+$4)*1000))"):all=1[s$1];"; }
ffmpeg -v error -y -i v2/muzik.mp3 -i ruzgar.mp3 -i kopuk.mp3 -i su.mp3 -i esinti.mp3 -i v2/anlatim.mp3 -i v2/sl2.mp3 -filter_complex "
[5]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=75,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=4500:t=q:w=1:g=1.5,acompressor=threshold=-36dB:ratio=2.6:attack=8:release=220,volume=16dB,asplit=5[v1][v2][v3][v4][v5];
$(S 1 0.05 6.0 .84)$(S 2 6.75 11.3 2.02)$(S 3 11.8 16.9 5.38)$(S 4 17.2 19.6 5.54)$(S 5 20.05 23.8 6.06)
[6]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=75,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=4500:t=q:w=1:g=1.5,acompressor=threshold=-36dB:ratio=2.6:attack=8:release=220,volume=14.5dB,atrim=0.1:3.2,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=3.0:d=0.1,adelay=30800:all=1[s6];
[s1]volume=1.5dB[s1b];[s6]volume=3dB[s6b];[s5]volume=3.5dB[s5b];[s3]volume=1.5dB[s3b];[s1b][s2][s3b][s4][s5b][s6b]amix=inputs=6:normalize=0,apad,atrim=0:36.2,asplit=2[va][vk0];[va]asplit=2[vkuru][vy];[vy]aecho=0.6:0.5:47|83:0.16|0.10,volume=-9dB[vyan];
[0]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:36.2,dynaudnorm=f=700:g=9:p=0.45:m=16:r=0.055:b=1,acompressor=threshold=-27dB:ratio=3:attack=40:release=500,volume='1.55*(1-0.25*min(1,max(0,(t-16.2)/1.2))*min(1,max(0,(29.6-t)/1.2)))':eval=frame[m0];[m0][vk0]sidechaincompress=threshold=0.02:ratio=4.5:attack=120:release=700:makeup=1[m];
[1]aformat=sample_rates=48000:channel_layouts=stereo,aloop=loop=-1:size=1100000,atrim=0:36.2,volume=13dB,afade=t=in:d=1[r];
[2]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=300,asplit=3[k1][k2][k3];
[k1]atrim=0:4.6,volume=10dB,afade=t=in:d=0.8,afade=t=out:st=3.6:d=1,adelay=8300:all=1[a1];[k2]atrim=5:9.2,asetpts=PTS-STARTPTS,volume=0dB,afade=t=in:d=0.6,afade=t=out:st=3.2:d=1,adelay=21900:all=1[a2];[k3]atrim=9:13,asetpts=PTS-STARTPTS,volume=12dB,afade=t=in:d=0.6,afade=t=out:st=2.6:d=1.4,adelay=30200:all=1[a3];
[3]aformat=sample_rates=48000:channel_layouts=stereo,asplit=3[w1][w2][w3];[w1]volume=2dB,afade=t=in:d=0.3,adelay=25900:all=1[b1];[w2]volume=9dB,adelay=29250:all=1[b2];[w3]volume=4dB,atrim=0:1.2,adelay=17800:all=1[b3];
[4]aformat=sample_rates=48000:channel_layouts=stereo,asplit=3[e1][e2][e3];[e1]atempo=0.5,volume=11dB,adelay=6000:all=1[c1];[e2]atempo=0.6,volume=10dB,adelay=12600:all=1[c2];[e3]atempo=0.6,volume=9dB,adelay=29200:all=1[c3];
[vkuru][vyan][m][r][a1][a2][a3][b1][b2][b3][c1][c2][c3]amix=inputs=13:normalize=0,apad,atrim=0:36.2[o];[o]asplit=1[oo]" -map "[oo]" -c:a pcm_s24le ham3.wav
I=$(ffmpeg -hide_banner -nostats -i ham3.wav -af ebur128=framelog=quiet -f null - 2>&1 | awk '/ I:/{i=$2}END{print i}'); D=$(python3 -c "print(-14-($I))"); echo ham $I
ffmpeg -v error -y -i ham3.wav -af "volume=${D}dB,alimiter=limit=0.82:level=false:attack=3:release=80,afade=t=out:st=35.2:d=0.8:curve=hsin" -ar 48000 -c:a pcm_s24le mix3.wav
ffmpeg -hide_banner -nostats -i mix3.wav -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E ' I:|LRA:|Peak:'
for a in "1 2.3" "3.3 5.9" "9 9.6" "13 16" "17.4 21" "23 24.5" "26.4 29" "31.6 33.8"; do set -- $a; echo "$1-$2 $(ffmpeg -hide_banner -nostats -ss $1 -to $2 -i mix3.wav -af volumedetect -f null - 2>&1 | grep -o 'mean_volume.*')"; done
