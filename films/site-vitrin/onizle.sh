#!/bin/bash
# onizle.sh: bütün film, 1080x1920, 30 kare (4 parça aynı anda). Çıktı: $P/g.mkv
P=${P:-/home/user/sitefilm/p}; cd "$(dirname "$0")"; mkdir -p $P
node cek.js 0 7.8 30 1 $P/0.mkv & node cek.js 7.8 15.6 30 1 $P/1.mkv & node cek.js 15.6 23.4 30 1 $P/2.mkv & node cek.js 23.4 31.2 30 1 $P/3.mkv & wait
printf "file '%s'\n" $P/{0,1,2,3}.mkv > $P/l.txt; ffmpeg -v error -y -f concat -safe 0 -i $P/l.txt -c copy $P/g.mkv && echo tamam
