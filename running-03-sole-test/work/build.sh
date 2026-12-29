#!/usr/bin/env bash
# 본편 v2를 다시 만든다. 필요한 재료는 ../README.md 참고.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p os of ps pq
Z="hflip,zscale=t=linear:npl=290,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=mobius:desat=0:param=0.5:peak=4,zscale=t=bt709:m=bt709:r=full,format=rgb24"
ffmpeg -v error -y -ss 27.4 -t 6.4 -i src/111713.mp4 -vf "$Z,crop=900:1600:150:320" os/%03d.png
ffmpeg -v error -y -ss 15.0 -t 6.8 -i src/111713.mp4 -vf "$Z,crop=900:1600:100:320" of/%03d.png
python3 work/prep2.py
python3 work/snd.py
python3 work/main.py
ffmpeg -v error -y -i work/v.mp4 -i work/a.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p \
  -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -ac 2 -c:a aac -b:a 160k -movflags +faststart output/rebuild.mp4
