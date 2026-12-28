# ses.sh -> ses/mix.wav (10,2 sn). SESSIZ=1: konuşmasız ölçüm sürümü
V=1.0; [ -n "$SESSIZ" ] && V=0; O=${1:-ses/mix.wav}
ffmpeg -v error -y -i ses/muz2.mp3 -i ses/en2.mp3 -i ses/fil1.mp3 -i ses/damla.mp3 -i ses/slogan.mp3 -filter_complex "
[4]aformat=channel_layouts=stereo:sample_rates=48000,atrim=0.1:1.85,asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st=1.55:d=0.2,adelay=6400|6400,apad=whole_dur=10.2[s0];[1]aformat=channel_layouts=stereo:sample_rates=48000,adelay=3780|3780,apad=whole_dur=10.2[b0];
[b0][s0]amix=2:normalize=0,highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-24dB:ratio=2.6:attack=6:release=120:makeup=6,apad=whole_dur=10.2,asplit[v][k];
[v]volume=1.25*$V[v1];[v1]asplit[v2][v3];[v3]aecho=0.8:0.5:90|170|260:0.22|0.14|0.08,highpass=f=300,volume=0.30[vr];
[0]asplit[m1][m2];[m2]aformat=channel_layouts=stereo:sample_rates=48000,atrim=5.45:10,asetpts=PTS-STARTPTS,highpass=f=700,volume=0.42,afade=t=in:d=0.06,adelay=7950|7950,apad=whole_dur=10.2[can];[m1]atrim=0.40,asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo:sample_rates=48000,volume='if(lt(t,3.7),2.6-1.6*clip((t-2.6)/1.1,0,1),1+1.6*clip((t-5.9)/1.6,0,1))':eval=frame,equalizer=f=1800:t=q:w=1:g=-3,volume=0.80,apad=whole_dur=10.2[m];
[m][k]sidechaincompress=threshold=0.07:ratio=2.6:attack=25:release=420[md];
[2]aformat=channel_layouts=stereo:sample_rates=48000,highpass=f=180,volume=17dB,afade=t=in:d=0.3,afade=t=out:st=3.4:d=1.2,apad=whole_dur=10.2[f];
[3]aformat=channel_layouts=stereo:sample_rates=48000,volume=10dB,adelay=4540|4540,apad=whole_dur=10.2[d];
[v2][vr][md][f][d][can]amix=6:normalize=0,atrim=0:10.2,afade=t=in:d=0.25,afade=t=out:st=9.0:d=1.2,volume=${KAZ:-0}dB,alimiter=limit=0.82:level=0,aresample=48000[o]" -map [o] $O
