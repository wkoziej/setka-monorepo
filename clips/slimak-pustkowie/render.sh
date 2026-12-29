#!/bin/bash
# ABOUTME: Renders the film: all shots to pictures, then one mp4. A stopped render goes on.
# ABOUTME: Usage: render.sh [folder name in out/] [film.py options, for example --scale 50 --samples 16]
cd "$(dirname "$0")" || exit 1
name=${1:-film}; shift
out=$PWD/out/$name; mkdir -p "$out"
export out options="$*" BLENDER=${BLENDER:-blender}
shot() {
  # the graphics driver can lose the card, so each shot may start three times
  for try in 1 2 3; do
    "$BLENDER" -b --factory-startup --python-exit-code 1 -P film.py -- "$1" --out "$out" $options \
      >> "$out/$1.log" 2>&1 && { echo "$(date +%T) $1 done"; return 0; }
    echo "$(date +%T) $1 stopped (try $try), see $out/$1.log" >&2
    sleep 5
  done
  return 1
}
export -f shot
printf '%s\n' jajo odjazd wyscig szron morze swiatynia korowod powrot okno jazda |
  xargs -P "${JOBS:-2}" -I{} bash -c 'shot {}' || exit 1
count=$(find "$out" -name '[0-9][0-9][0-9][0-9].png' | wc -l)
[ "$count" = 1920 ] || { echo "Only $count of 1920 pictures" >&2; exit 1; }
ffmpeg -v error -y -framerate 24 -i "$out/%04d.png" -c:v libx264 -crf 16 -preset slow \
  -pix_fmt yuv420p -movflags +faststart "out/$name.mp4" && echo "out/$name.mp4"
