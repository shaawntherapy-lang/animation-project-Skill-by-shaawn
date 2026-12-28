# test.sh saniyeler... -> t.png
i=0; rm -f gec/t*.png; for s in "$@"; do f=$(python3 -c "print(int($s*60))"); ./logo $f $((f+1)) | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -i - gec/t$(printf %02d $i).png; i=$((i+1)); done; montage gec/t*.png -tile ${T:-4}x -geometry ${G:-480x}+3+3 t.png
