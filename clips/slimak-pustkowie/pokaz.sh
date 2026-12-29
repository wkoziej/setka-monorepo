#!/bin/sh
# ABOUTME: Opens test frames in Blender windows, each with a rendered camera view.
# ABOUTME: Usage: pokaz.sh <name> [name...]   (names: olbrzym jezdziec dziecko, or a shot from plan.py)
cd "$(dirname "$0")" || exit 1
for name in "$@"; do
  [ -f "out/$name.blend" ] || { echo "Missing out/$name.blend: run podglad.sh $name" >&2; exit 1; }
  setsid nohup "${BLENDER:-blender}" --factory-startup "$PWD/out/$name.blend" -P "$PWD/pokaz.py" \
    > "out/okno_$name.log" 2>&1 < /dev/null &
done
