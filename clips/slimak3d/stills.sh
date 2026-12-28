#!/bin/sh
# Contact sheet: stills.sh <name> <percent> <frame> [frame...]. Four processes.
cd "$(dirname "$0")" || exit 1
B=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
name=$1; pct=$2; shift 2
d=out/stills/$name; rm -rf "$d"; mkdir -p "$d"
for k in 0 1 2 3; do
  "$B" -b out/slimak3d.blend --python-exit-code 1 --python-expr "
import bpy
sc = bpy.context.scene
sc.render.resolution_percentage = $pct
for i, f in enumerate('$*'.split()):
    if i % 4 == $k:
        sc.frame_set(int(f))
        sc.render.filepath = '//stills/$name/%03d.png' % i
        bpy.ops.render.render(write_still=True)
" > "$d/$k.log" 2>&1 &
done
wait
grep -h "Error" "$d"/*.log
cols=${COLS:-6}
ffmpeg -loglevel error -y -i "$d/%03d.png" -vf "tile=${cols}x$(( ($# + cols - 1) / cols )):padding=4" -frames:v 1 "out/stills/$name.png"
