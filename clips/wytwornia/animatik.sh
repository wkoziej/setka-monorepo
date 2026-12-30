#!/bin/bash
# ABOUTME: Quick film for a check of the story: each fourth picture, small, to <film>/out/<name>/film.mp4 at 6 pictures per second.
# ABOUTME: Usage: [JOBS=2] animatik.sh <film folder> <name> [shot ...]. Without shots it makes the whole film. It makes all its pictures again.
cd "$(dirname "$0")" || exit 1
export film=$(cd "../$1" && pwd) || exit 1
export out=$film/out/${2:?name of the folder in out/}; shift 2
mkdir -p "$out/log" "$out/kadry"
plan() { python3 -c "import runpy, rozklad as z; s = runpy.run_path('$film/fabula.py')['SHOTS']; $1"; }
shot() {
  read -r name first last <<< "$1"
  for i in $(seq -f %04g "$first" "$last"); do rm -f "$out/kadry/$i.png"; done
  frames=$(seq -s, 1 4 $((last - first + 1)))
  # the graphics driver can lose the card, so each shot may start three times
  for try in 1 2 3; do
    blender -b --factory-startup --python-exit-code 1 -P kadry.py -- "$film" "$name" --scale 25 --samples 4 \
      --frames "$frames" --out "$out/kadry" > "$out/log/$name.log" 2>&1 </dev/null
    [ -s "$out/kadry/$(printf %04d $((first + (last - first) / 4 * 4))).png" ] && return 0
    grep -q "Error" "$out/log/$name.log" && grep -qv DEVICE_LOST "$out/log/$name.log" && grep -E "line [0-9]+, in|Error" "$out/log/$name.log" | tail -4 && return 1
    sleep 3
  done
  echo "$name failed, see $out/log/$name.log" >&2; return 1
}
export -f shot
plan "[print(n, *z.spans(s)[n]) for n in ('$*'.split() or s)]" | xargs -P "${JOBS:-2}" -d '\n' -I{} bash -c 'shot "{}"' || exit 1
# pictures of a longer version must not get into the film
last=$(plan "print(z.frames(s))")
for picture in "$out"/kadry/[0-9]*.png; do
  number=$(basename "$picture" .png)
  [ "$((10#$number))" -le "$last" ] || rm "$picture"
done
ffmpeg -v error -y -framerate 6 -pattern_type glob -i "$out/kadry/[0-9]*.png" -c:v libx264 -crf 18 -r 24 -pix_fmt yuv420p \
  -movflags +faststart "$out/film.mp4" </dev/null && echo "$out/film.mp4 $(ls "$out/kadry" | wc -l) pictures"
