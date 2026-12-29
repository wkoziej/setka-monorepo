#!/bin/bash
# ABOUTME: Makes a sheet of an object with four views: out/<name>/arkusz.png, and out/<name>/<name>.blend.
# ABOUTME: Usage: podglad.sh <name> [size of one view]. Only one preview runs at a time; the next one waits.
cd "$(dirname "$0")" || exit 1
mkdir -p "out/$1"
log=out/$1/log.txt
flock out/lock "${BLENDER:-blender}" -b --factory-startup --python-exit-code 1 -P podglad.py -- "$@" > "$log" 2>&1 </dev/null ||
  { grep -vE "^(Fra|Saved)" "$log" | tail -25 >&2; exit 1; }
grep "^SIZE" "$log"
case $1 in swiat_*) echo "$PWD/out/$1/arkusz.png"; exit ;; esac
ffmpeg -v error -y -i "out/$1/000.png" -i "out/$1/035.png" -i "out/$1/090.png" -i "out/$1/180.png" \
  -filter_complex "hstack=inputs=4" "out/$1/arkusz.png" </dev/null && echo "$PWD/out/$1/arkusz.png"
