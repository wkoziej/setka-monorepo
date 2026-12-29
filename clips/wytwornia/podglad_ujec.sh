#!/bin/bash
# ABOUTME: Makes one sheet of small pictures: a row for each shot. Each shot waits in the queue of the object previews.
# ABOUTME: Usage: podglad_ujec.sh <film folder> <sheet.png> "<shot> 1,60,120" ...
cd "$(dirname "$0")" || exit 1
export film=$(cd "../$1" && pwd) dir=$(mktemp -d); sheet=$2; shift 2
shot() {
  mkdir -p "$dir/$1"
  flock "$PWD/../obiekty/out/lock" blender -b --factory-startup --python-exit-code 1 -P kadry.py -- "$film" "$2" --scale 33 --samples 8 \
    --frames "$3" --out "$dir/$1" > "$dir/$1.log" 2>&1 </dev/null
  grep -hE "BUILT|Error|line [0-9]+, in" "$dir/$1.log" | tail -5
}
export -f shot
n=0; for x in "$@"; do printf '%02d %s\n' $((n++)) "$x"; done | xargs -L1 bash -c 'shot $0 $1 $2'
uv run --no-project --with pillow python - "$dir" "$sheet" <<'P'
import pathlib, sys
from PIL import Image, ImageDraw
rows = [q for q in sorted(pathlib.Path(sys.argv[1]).iterdir()) if q.is_dir()]
wide = max(len(list(q.glob("[0-9]*.png"))) for q in rows)
sheet = Image.new("RGB", (wide * 480, len(rows) * 272))
for r, q in enumerate(rows):
    for c, p in enumerate(sorted(q.glob("[0-9]*.png"))):
        im = Image.open(p).convert("RGB").resize((476, 268))
        ImageDraw.Draw(im).text((6, 6), p.stem, fill="white")
        sheet.paste(im, (c * 480, r * 272))
sheet.save(sys.argv[2])
P
