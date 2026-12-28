#!/bin/sh
cd "$(dirname "$0")" || exit 1
mkdir -p out
"${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup --python-exit-code 1 -P build.py -- "$@" > out/build.log 2>&1
r=$?; grep -E "Error|OBJECTS|line [0-9]+, in" out/build.log; exit $r
