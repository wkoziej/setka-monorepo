#!/bin/sh
# Render the film: four processes, then mp4. Optional: render.sh <first> <last> renders only this part again.
cd "$(dirname "$0")" || exit 1
B=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
a=${1:-1}; b=${2:-1920}; mkdir -p out/frames
for k in 0 1 2 3; do
  "$B" -b out/slimak3d.blend -s $((a + k)) -e "$b" -j 4 -a > "out/render_$k.log" 2>&1 &
done
wait
n=$(ls out/frames/f_*.png | wc -l | tr -d ' ')
echo "frames: $n"; [ "$n" = 1920 ] || exit 1
ffmpeg -loglevel error -y -framerate 24 -i out/frames/f_%04d.png -c:v libx264 -crf 15 -preset slow -pix_fmt yuv420p -movflags +faststart out/slimak3d.mp4
