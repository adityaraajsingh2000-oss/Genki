#!/bin/bash
# contact sheet: tools/sheet.sh <comp> <outname> [every] [frames a-b] -> out/<outname>.jpg
cd "$(dirname "$0")/.."; C=$1; N=$2; E=${3:-30}; R=$4; rm -rf out/st_$N; mkdir -p out
npx remotion render src/index.ts $C out/st_$N --sequence --every-nth-frame=$E --scale=0.25 --image-format=jpeg --concurrency=4 --browser-executable=/opt/pw-browsers/chromium_headless_shell --log=error ${R:+--frames=$R} 2>&1 | tail -20
ffmpeg -v error -y -framerate 1 -pattern_type glob -i "out/st_$N/*.jpeg" -vf "scale=216:-1,tile=${5:-10}x${6:-6}:padding=4" -frames:v 1 out/$N.jpg
