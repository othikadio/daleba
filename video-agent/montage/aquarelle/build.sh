#!/bin/sh
# Film « Anatomie d'une natte » (Watercolor Brush, Lemo-Opuscar) : timing → bruitages → image → mix → master
set -e
HERE=$(cd "$(dirname "$0")" && pwd); LIB=/home/user/daleba/outils/lemo-opuscar; OUT=$HERE/../../exports/kadio-aquarelle-nattes.mp4
cd "$HERE"; python3 timing.py; python3 cues.py
DUR=$(python3 -c "import json;print(json.load(open('timing.json'))['dur'])")
sed -i "s|<!-- dur .* -->||" index.html; echo "<!-- dur data-composition-id=\"main\" data-start=\"0\" data-duration=\"$DUR\" -->" >> index.html
mkdir -p out
(cd "$LIB" && PATH=/opt/ffmpeg7/bin:$PATH node core/render/video.mjs "$HERE" --size 1080x1920 --fps 30 --workers 3 --out "$HERE/out/video.mp4")
python3 -I ../serie10/mix.py "$HERE" "$HERE/vo" "$HERE/sfx" ../premium/music/m184.mp3 0 "$HERE/out/mix.wav"
ffmpeg -v error -y -i out/video.mp4 -i out/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -af "loudnorm=I=-14:TP=-1.5:LRA=11" -movflags +faststart -shortest "$OUT"
echo "FILM $OUT"
