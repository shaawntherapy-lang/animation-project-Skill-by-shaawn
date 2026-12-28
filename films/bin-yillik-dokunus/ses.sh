cd /home/user/bugday; /home/user/animation-project-skill-by-shaawn/outputs/bevira/v2/venv/bin/python ses.py
L(){ ffmpeg -hide_banner -nostats -i $1 -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E ' I:|LRA:|Peak:' | tr '\n' ' '; echo; }
I=$(L ses/ham.wav | awk '{print $2}'); D=$(python3 -c "print(-14-($I))"); echo ham $I
ffmpeg -v error -y -i ses/ham.wav -af "volume=${D}dB,alimiter=limit=0.80:level=false:attack=3:release=80" -ar 48000 -c:a pcm_s24le ses/mix.wav; L ses/mix.wav
