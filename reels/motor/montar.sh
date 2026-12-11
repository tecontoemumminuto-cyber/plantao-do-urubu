#!/bin/bash
# uso: montar.sh NN slug [so-audio]  -> ../fila/NN_slug.mp4
# voz normalizada em -16 LUFS; trilha (-7.6 LUFS) baixada 24.4 dB = -32 LUFS, 16 dB abaixo da voz; H.264 1080x1920 30 fps
set -e
N=$1; SLUG=$2; R=$(cd "$(dirname "$0")/.." && pwd); TMP=${TMPDIR:-/tmp}
V=$TMP/v${N}_noaudio.mp4
[ "$3" = "so-audio" ] || python3 "$R/motor/render$N.py" "$V"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
ffmpeg -y -loglevel error -i "$V" -i "$R/audios/brutos/$N.mp3" -stream_loop -1 -i "$R/audios/trilha.mp3" -filter_complex \
 "[1:a]aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,apad[v];[2:a]aresample=48000,volume=-24.4dB,atrim=0:$D,afade=t=out:st=$(echo "$D-2" | bc):d=2[m];[v][m]amix=inputs=2:duration=first:normalize=0,atrim=0:$D[a]" \
 -map 0:v -map "[a]" -c:v libx264 -preset veryfast -crf 22 -maxrate 4M -bufsize 8M -pix_fmt yuv420p -r 30 \
 -c:a aac -b:a 128k -ar 48000 -movflags +faststart "$R/fila/${N}_${SLUG}.mp4"
ls -la "$R/fila/${N}_${SLUG}.mp4"
