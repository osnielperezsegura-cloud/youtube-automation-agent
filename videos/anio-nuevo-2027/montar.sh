#!/bin/sh
# Une los fotogramas con el audio y aplica brillo, color y vineta. Uso: montar.sh carpeta_fotogramas audio.wav salida.mp4
set -e
ffmpeg -v error -y -framerate 30 -i "$1/f%04d.png" -i "$2" -filter_complex "
[0:v]format=gbrp,split[base][b];
[b]scale=iw/4:-2,curves=all='0/0 0.62/0 1/1',gblur=sigma=9,scale=iw*4:ih*4:flags=bicubic[bloom];
[base][bloom]blend=all_mode=screen:all_opacity=0.55:shortest=1,
eq=contrast=1.04:saturation=1.10,vignette=PI/5,unsharp=5:5:0.45,
fade=t=in:st=0:d=0.3,format=yuv420p[v]" -map "[v]" -map 1:a -c:v libx264 -preset slow -crf 16 -c:a aac -b:a 256k -shortest -movflags +faststart "$3"
