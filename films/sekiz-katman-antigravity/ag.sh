#!/bin/bash
# ag.sh <no> <mesaj> [ek bayrak]: Gemini'ye bir tur; yalnız dosya yazma izni var
export PATH=$HOME/.local/bin:$PATH; cd /home/user/ecobe-antigravity; n=$1; m=$2; shift 2
timeout 1700 agy --mode accept-edits --model gemini-4-neon-xhigh --print-timeout 1650s --output-format json "$@" -p "$m

IMPORTANT: never call a terminal/command tool in this session, it is denied and ends the turn. Use only your file view, search and write/edit tools." </dev/null > log/$n.json 2> log/$n.err; echo "bitti $?" >> log/$n.err; cat log/$n.err; head -c 3500 log/$n.json; ls -la
