#!/bin/bash
# Arma el video largo horizontal 1920x1080 con los 7 capítulos (sin los "Comenta... para el Capítulo N" intermedios).
# Uso: armar.sh <carpeta con cap01.mp4..cap07.mp4 y titulo1..7.png> <salida.mp4>
set -e
D=$1; OUT=$2
# fin de cada capítulo en segundos (inicio de la tarjeta "Comenta..."); el Cap. 7 va completo
CUT=(81.70 50.80 106.95 97.10 90.20 93.13 0)
rm -f $D/lista.txt
for i in 1 2 3 4 5 6 7; do
  f=$D/cap0$i.mp4; c=${CUT[$((i-1))]}
  echo "file seg$i.mkv" >> $D/lista.txt
  [ -s $D/seg$i.ok ] && continue
  [ "$c" = "0" ] && c=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
  ffmpeg -y -loglevel error -i $f -loop 1 -framerate 30 -t $c -i $D/titulo$i.png -filter_complex "\
[0:v]fps=30,trim=0:$c,setpts=PTS-STARTPTS,split[a][b];\
[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:2,eq=brightness=-0.10[bg];\
[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0[v1];\
[1:v]format=rgba,fade=in:st=0.2:d=0.4:alpha=1,fade=out:st=4.2:d=0.5:alpha=1[t];\
[v1][t]overlay=0:0:enable='lt(t,5)',format=yuv420p[v];\
[0:a]atrim=0:$c,asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,afade=t=out:st=$(python3 -c "print($c-0.5)"):d=0.5[a]" \
   -map "[v]" -map "[a]" -c:v libx264 -crf 16 -preset veryfast -c:a pcm_s16le $D/seg$i.mkv
  echo ok > $D/seg$i.ok
done
ffmpeg -y -loglevel error -f concat -safe 0 -i $D/lista.txt -c copy $D/todo.mkv
ffmpeg -y -loglevel error -i $D/todo.mkv -c:v libx264 -b:v 1000k -preset medium -pass 1 -passlogfile $D/p -an -f null /dev/null
ffmpeg -y -loglevel error -i $D/todo.mkv -c:v libx264 -b:v 1000k -preset medium -pass 2 -passlogfile $D/p -c:a aac -b:a 128k -movflags +faststart $OUT
