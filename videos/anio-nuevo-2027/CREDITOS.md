# Video "2026 -> 2027" (Blender)

20 s, 1080x1920, 30 fps. Render final hecho: 1080×1920, 30 fps, 20 s (16 muestras).

## Credito obligatorio (ponerlo en la descripcion al publicar)
Modelo de caballo: "Final Character" de IdinhaEVolta, licencia CC BY 4.0,
https://sketchfab.com/3d-models/31e839cf0ec2485c80d495767d4ca3d9
(modificado: color negro, sin cuerno, pesos y animacion nuevos).

El modelo no esta en el repositorio. Se descarga del conjunto Objaverse:
https://huggingface.co/datasets/allenai/objaverse (uid 31e839cf0ec2485c80d495767d4ca3d9).

## Como generar (Python 3.13 con bpy==5.3.1 y ffmpeg)
    python scene.py --glb caballo.glb --out frames --samples 16
    python audio.py audio.wav
    ./montar.sh frames audio.wav video.mp4
El render omite los fotogramas que ya existen, asi que se puede reanudar.
