#!/bin/bash
# ABOUTME: Renders a film to <film>/out/<name>/film.mp4. A stopped render goes on from its last picture.
# ABOUTME: Usage: [JOBS=2] [LIMIT=30m] render.sh <film folder> <name> [kadry.py options, for example --scale 25 --samples 6]
cd "$(dirname "$0")" || exit 1
film=$(cd "../$1" && pwd) || exit 1
name=${2:?name of the folder in out/}; shift 2
export film out=$film/out/$name options="$*" BLENDER=${BLENDER:-blender} LIMIT=${LIMIT:-30m}
mkdir -p "$out/log" "$out/kadry"
# pictures of other scenes or of another size must not get into the film
modules=$(sed -nE 's/^import (\w+).*/\1.py/p' "$film/sceny.py")
stamp=$({ echo "$options"; cat ./*.py "$film"/*.py; for m in $modules; do find .. -maxdepth 3 -name "$m" -not -path '*/out/*' | sort | xargs -r cat; done; } | sha256sum)
[ -e "$out/stamp" ] || echo "$stamp" > "$out/stamp"
[ "$stamp" = "$(cat "$out/stamp")" ] || { echo "$out has pictures of other scenes or options; take a new folder" >&2; exit 1; }
shot() {
  # the graphics driver can lose the card or freeze, so each shot has a time limit (LIMIT=0: none, for full size)
  # and may start three times
  for try in 1 2 3; do
    timeout -k 10 "$LIMIT" "$BLENDER" -b --factory-startup --python-exit-code 1 -P kadry.py -- "$film" "$1" --out "$out/kadry" $options \
      >> "$out/log/$1.log" 2>&1 </dev/null && { echo "$(date +%T) $1 done"; return 0; }
    echo "$(date +%T) $1 stopped (try $try), see $out/log/$1.log" >&2
    sleep 5
  done
  return 1
}
export -f shot
plan() { python3 -c "import runpy, rozklad as z; s = runpy.run_path('$film/fabula.py')['SHOTS']; $1"; }
plan "print(*s, sep='\n')" | xargs -P "${JOBS:-2}" -I{} bash -c 'shot {}' || exit 1
last=$(plan "print(z.frames(s))")
for i in $(seq -f %04g "$last"); do
  [ -s "$out/kadry/$i.png" ] || { echo "Picture $i is missing" >&2; exit 1; }
done
ffmpeg -v error -y -framerate 24 -i "$out/kadry/%04d.png" -c:v libx264 -crf 16 -preset slow \
  -pix_fmt yuv420p -movflags +faststart "$out/film.mp4" </dev/null || exit 1
echo "$(date +%T) $out/film.mp4"
(cd .. && uv run python galeria_filmow.py)
