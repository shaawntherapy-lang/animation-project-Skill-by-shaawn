cd /home/user/senfoni
while pgrep -f buyut.py >/dev/null || pgrep -f "hyperframes.mjs check|hyperframes check" >/dev/null; do sleep 4; done
bash plaka.sh; cd film; ../hf render --fps 60 --crf 12 --workers 3 --output ../log/film.mp4 --quiet > ../log/render.txt 2>&1; echo BITTI $? >> ../log/render.txt
