cd /home/user/tas2; while [ ! -s b/e0.png ]; do sleep 2; done; sleep 2
seq 0 31 | xargs -P4 -I{} sh -c '[ -s ara/s$(printf %03d {}).mp4 ] || /home/user/animation-project-skill-by-shaawn/outputs/bevira/v2/venv/bin/python film.py x {} 32'; echo BITTI
