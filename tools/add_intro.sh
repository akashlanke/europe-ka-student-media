#!/bin/bash
# Prepend a 1.6 s zoom-in of the 3D cover (with silence) to a reel.
# Usage: tools/add_intro.sh cover.jpg reel.mp4 out.mp4
set -e
COVER="$1"; IN="$2"; OUT="$3"
ffmpeg -y -loglevel error -loop 1 -framerate 30 -i "$COVER" -i "$IN" -f lavfi -t 1.6 -i anullsrc=r=24000:cl=mono -filter_complex \
"[0:v]scale=2160:3840,zoompan=z='1+0.10*on/48':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=48:s=1080x1920:fps=30,trim=duration=1.6,setsar=1,format=yuv420p[iv];\
[1:v]setsar=1,format=yuv420p[mv];[1:a]aformat=sample_rates=24000:channel_layouts=mono[ma];\
[iv][2:a][mv][ma]concat=n=2:v=1:a=1[v][a]" \
-map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
