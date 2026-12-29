#!/bin/sh
# ABOUTME: Builds the given shots or studies and renders one frame of each; the full log of each frame goes to out/<name>.log.
# ABOUTME: Usage: podglad.sh "<name> [name...]" [kadry.py options, for example --scale 50 --samples 32]
cd "$(dirname "$0")" || exit 1
mkdir -p out
names=$1; shift
for name in $names; do
  "${BLENDER:-blender}" -b --factory-startup --python-exit-code 1 -P kadry.py -- "$name" "$@" > "out/$name.log" 2>&1
  r=$?
  grep -E "Error|RENDER|line [0-9]+, in" "out/$name.log"
  [ $r = 0 ] || exit $r
done
