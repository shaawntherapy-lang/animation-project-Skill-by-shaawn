# muzik + kumas/su sesleri (earshot) + logo sesi -> log/ses.wav (32,7 sn)
D=/tmp/claude-0/s/398439586086/scratchpad/ses; BS=22.5; TS=32.7
A="aresample=48000,aformat=channel_layouts=stereo"
f="[0:a]$A,atrim=0:23.95,volume='pow(10,(7.5+6*(1-clip((t-4.5)/3.5,0,1)))/20)':eval=frame,afade=t=in:d=0.3,afade=t=out:st=$BS:d=1.35[m];"
n=1; mix="[m]"; inp=""
ek(){ inp="$inp -i $D/$1.wav"; f="$f[$n:a]asetrate=48000*$4,$A,$5,volume=$3dB,adelay=$2:all=1[s$n];"; mix="$mix[s$n]"; n=$((n+1)); }
ek k1 5080 -14  .62 "lowpass=3400,highpass=180,afade=t=in:d=0.3"
ek k1 5950 -20 .52 "lowpass=4200,highpass=180,afade=t=in:d=0.1"
ek p1 11180 -6 .85 "lowpass=6500"
ek s2 11330 -15 .80 "lowpass=5000"
ek p2 18400 -8 1.0 "lowpass=6500,pan=stereo|c0=c0|c1=0.6*c1"
ek p3 18600 -8 1.08 "lowpass=6500,pan=stereo|c0=0.6*c0|c1=c1"
ek p1 18800 -8 .92 "lowpass=6500,pan=stereo|c0=c0|c1=0.6*c1"
if [ "$FOTO" = 1 ]; then f=$(echo "$f" | sed 's/volume=-14dB,adelay/volume=-90dB,adelay/;s/volume=-20dB,adelay/volume=-90dB,adelay/'); ffmpeg -v error -y -i muzik.mp3 $inp -filter_complex "$f$mix amix=$n:normalize=0:duration=longest,atrim=5.2:23.85,asetpts=PTS-STARTPTS,afade=t=in:d=0.5,alimiter=limit=0.84:level=0,apad,atrim=0:18.65[o]" -map "[o]" log/ses-foto.wav; exit; fi
if [ "$OUTRO" = 0 ]; then ffmpeg -v error -y -i muzik.mp3 $inp -filter_complex "$f$mix amix=$n:normalize=0:duration=longest,alimiter=limit=0.84:level=0,apad,atrim=0:23.85[o]" -map "[o]" log/ses-outrosuz.wav; exit; fi
ffmpeg -v error -y -i muzik.mp3 $inp -i /home/user/logo/bevira-logo.mp4 -filter_complex "$f[$n:a]aresample=48000,adelay=22500:all=1[lg];$mix amix=$n:normalize=0:duration=longest[f0];[f0][lg]amix=2:normalize=0:duration=longest,alimiter=limit=0.84:level=0,apad,atrim=0:$TS[o]" -map "[o]" log/ses.wav
