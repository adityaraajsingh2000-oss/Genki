#!/bin/bash
# tools/render.sh <BoyGray|BoyColor|GrayFilm|Windmill> <scale: 0.5 or 1> <out.mp4>
set -e; cd "$(dirname "$0")/.."; mkdir -p out assets
case $1 in Boy*) python3 tools/mix_boy.py;; *) python3 tools/mix.py;; esac
npx remotion render src/index.ts $1 out/_v.mp4 --scale=$2 --concurrency=4 --crf=18 --browser-executable=/opt/pw-browsers/chromium_headless_shell --log=error
ffmpeg -v error -y -i out/_v.mp4 -i assets/mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart $3
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height -of compact $3
