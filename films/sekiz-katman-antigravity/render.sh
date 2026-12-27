#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

if [ ! -x build/renderer ] || [ ! -f build/assets/manifest.txt ]; then
  bash build.sh
fi

TOTAL_FRAMES=1500
CHUNK_SIZE=25
NUM_CHUNKS=$(( TOTAL_FRAMES / CHUNK_SIZE ))
WORKERS=4
CHUNK_DIR="build/chunks"
mkdir -p "$CHUNK_DIR"

render_chunk() {
  set -euo pipefail
  local idx="$1"
  local start=$(( idx * CHUNK_SIZE ))
  local count="$CHUNK_SIZE"
  local tag
  tag=$(printf "%03d" "$idx")
  local out_mp4="${CHUNK_DIR}/chunk_${tag}.mp4"
  local tmp_mp4="${CHUNK_DIR}/chunk_${tag}.tmp.mp4"

  if [ -s "$out_mp4" ]; then
    echo "[chunk ${tag}] already done, skipping."
    return 0
  fi

  local t0
  t0=$(date +%s)
  rm -f "$tmp_mp4"

  ./build/renderer --start "$start" --count "$count" --width 1080 --height 1920 --pipe \
    | ffmpeg -y -hide_banner -loglevel error \
        -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - \
        -c:v libx264 -preset fast -crf 10 -pix_fmt yuv420p \
        -g "$CHUNK_SIZE" -keyint_min "$CHUNK_SIZE" -sc_threshold 0 \
        "$tmp_mp4"

  mv "$tmp_mp4" "$out_mp4"
  local t1
  t1=$(date +%s)
  echo "[chunk ${tag}] frames ${start}..$((start + count - 1)) done in $((t1 - t0))s"
}

export -f render_chunk
export CHUNK_SIZE CHUNK_DIR

echo "[render] Rendering ${TOTAL_FRAMES} frames (${NUM_CHUNKS} chunks of ${CHUNK_SIZE}) with ${WORKERS} workers..."
T_ALL_START=$(date +%s)

seq 0 $(( NUM_CHUNKS - 1 )) | xargs -n 1 -P "$WORKERS" -I {} bash -c 'render_chunk "$@"' _ {}

CONCAT_LIST="${CHUNK_DIR}/concat.txt"
: > "$CONCAT_LIST"
for idx in $(seq 0 $(( NUM_CHUNKS - 1 ))); do
  tag=$(printf "%03d" "$idx")
  chunk_file="${CHUNK_DIR}/chunk_${tag}.mp4"
  if [ ! -s "$chunk_file" ]; then
    echo "[render] ERROR: missing chunk ${chunk_file}" >&2
    exit 1
  fi
  echo "file 'chunk_${tag}.mp4'" >> "$CONCAT_LIST"
done

echo "[render] Assembling final film.mp4 with assets/audio.wav..."
ffmpeg -y -hide_banner -loglevel warning \
  -f concat -safe 0 -i "$CONCAT_LIST" \
  -i assets/audio.wav \
  -map 0:v:0 -map 1:a:0 \
  -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -r 60 \
  -c:a aac -b:a 192k -movflags +faststart \
  -frames:v "$TOTAL_FRAMES" -t 25.000 \
  film.mp4

T_ALL_END=$(date +%s)
echo "[render] Completed film.mp4 (1080x1920 @ 60fps, 1500 frames) in $((T_ALL_END - T_ALL_START))s"
