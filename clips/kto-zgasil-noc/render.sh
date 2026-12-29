#!/bin/bash
# ABOUTME: Renders the film "Kto zgasił noc?" to mp4. A stopped render goes on from its last picture.
# ABOUTME: Usage: render.sh [folder in out/] [kadry_nocy.py options, for example --scale 25 --samples 6]
cd "$(dirname "$0")" || exit 1
name=${1:-film}; shift
export out=$PWD/out/$name options="$*" BLENDER=${BLENDER:-blender} LOCK=$PWD/../obiekty/out/lock
mkdir -p "$out/log" "$out/kadry"
# pictures of other scenes or of another size must not get into the film
modules=$(sed -nE 's/^import (\w+).*/\1.py/p' noc.py)
stamp=$({ echo "$options"; cat ./*.py; for m in $modules; do find .. -maxdepth 3 -name "$m" -not -path '*/out/*' | sort | xargs -r cat; done; } | sha256sum)
[ -e "$out/stamp" ] || echo "$stamp" > "$out/stamp"
[ "$stamp" = "$(cat "$out/stamp")" ] || { echo "$out has pictures of other scenes or options; take a new folder" >&2; exit 1; }
shot() {
  # QUEUE=1: wait for the queue of previews, when another render uses the graphics card
  queue=(); [ -n "$QUEUE" ] && queue=(flock "$LOCK")
  # the graphics driver can lose the card, so each shot may start three times
  for try in 1 2 3; do
    "${queue[@]}" "$BLENDER" -b --factory-startup --python-exit-code 1 -P kadry_nocy.py -- "$1" --out "$out/kadry" $options \
      >> "$out/log/$1.log" 2>&1 </dev/null && { echo "$(date +%T) $1 done"; return 0; }
    echo "$(date +%T) $1 stopped (try $try), see $out/log/$1.log" >&2
    sleep 5
  done
  return 1
}
export -f shot
python3 -c "import plan_nocy as p; print(*p.SHOTS, sep='\n')" | xargs -P "${JOBS:-1}" -I{} bash -c 'shot {}' || exit 1
last=$(python3 -c "import plan_nocy as p; print(p.BAR * sum(p.SHOTS.values()))")
for i in $(seq -f %04g "$last"); do
  [ -s "$out/kadry/$i.png" ] || { echo "Picture $i is missing" >&2; exit 1; }
done
ffmpeg -v error -y -framerate 24 -i "$out/kadry/%04d.png" -c:v libx264 -crf 16 -preset slow \
  -pix_fmt yuv420p -movflags +faststart "$out/film.mp4" </dev/null || exit 1
echo "$(date +%T) $out/film.mp4"
(cd .. && uv run python galeria_filmow.py)
