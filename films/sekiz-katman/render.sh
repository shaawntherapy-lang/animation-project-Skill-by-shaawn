#!/bin/bash
# 1500 kareyi 20 parça halinde çizer; yarıda kalırsa biten parçaları atlar. Kullanım: render.sh <çalışma klasörü>
cd "$1" || exit 1; mkdir -p parca
p(){ o=parca/$(printf %04d $1).mkv; [ -f $o ] && exit 0; set -o pipefail; ./film tex 1080 1920 $1 75 | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -framerate 60 -i - -c:v libx264 -preset veryfast -crf 6 -pix_fmt yuv444p -threads 1 $o.tmp.mkv && mv $o.tmp.mkv $o; }
export -f p; seq 0 75 1425 | xargs -P4 -I{} bash -c 'p {}'; ls parca | wc -l
