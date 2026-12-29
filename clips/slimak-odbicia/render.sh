#!/bin/bash
# ABOUTME: Renders one clip or all three to mp4. A stopped render goes on from its last picture.
# ABOUTME: Usage: render.sh ["film..."] [folder in out/] [zdjecia.py options, for example --scale 25 --samples 6]
cd "$(dirname "$0")" || exit 1
films=${1:-okulary nadajnik jezdziec}; name=${2:-film}; shift; shift
export out=$PWD/out/$name options="$*" BLENDER=${BLENDER:-blender}
py() { uv run --no-project --with opencv-python-headless --with numpy python "$@"; }
mkdir -p "$out/log"
# pictures of other scenes or of another size must not get into the film
stamp=$({ echo "$options"; ls *.py ../slimak-pustkowie/*.py | grep -v test_ | xargs cat; } | sha256sum)
[ -e "$out/stamp" ] || echo "$stamp" > "$out/stamp"
[ "$stamp" = "$(cat "$out/stamp")" ] || { echo "$out has pictures of other scenes or options; take a new folder" >&2; exit 1; }
shot() {
  # the graphics driver can lose the card, so each shot may start three times
  for try in 1 2 3; do
    "$BLENDER" -b --factory-startup --python-exit-code 1 -P zdjecia.py -- "$1" "$2" --out "$out/$1" $options \
      >> "$out/log/$1_$2.log" 2>&1 && { echo "$(date +%T) $1 $2 done"; return 0; }
    echo "$(date +%T) $1 $2 stopped (try $try), see $out/log/$1_$2.log" >&2
    sleep 5
  done
  return 1
}
export -f shot
for film in $films; do
  python3 -c "import filmy; print(*('$film ' + s for s in filmy.shots('$film')), sep='\n')" |
    xargs -P "${JOBS:-2}" -L1 bash -c 'shot $0 $1' || exit 1
  pictures=$out/$film
  if [ "$film" = okulary ]; then
    pictures=$out/okulary_razem
    py skladanie.py "$out/okulary" "$pictures" || exit 1
  fi
  for i in $(seq -f %04g 1920); do
    [ -s "$pictures/$i.png" ] || { echo "Picture $i of $film is missing" >&2; exit 1; }
  done
  ffmpeg -v error -y -framerate 24 -i "$pictures/%04d.png" -c:v libx264 -crf 16 -preset slow \
    -pix_fmt yuv420p -movflags +faststart "$out/$film.mp4" </dev/null || exit 1
  echo "$(date +%T) $out/$film.mp4"
done
(cd .. && uv run python galeria_filmow.py)
