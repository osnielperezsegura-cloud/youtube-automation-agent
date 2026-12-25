# Casa 3D a partir del plano

- `casa.js`: geometria (coordenadas en pixeles del plano, 100 px = 1 m; escala supuesta).
- `visor.js` + `build.mjs`: visor web para girar la casa y caminar por dentro.
- `exportar.mjs`: `salida/casa.glb`. `blender_casa.py`: escena, animacion, camaras y render. `montar.py`: recorrido completo con rotulos. `reel.py`: Reel de 30 s con musica original.

```
npm i three esbuild playwright && pip install bpy pillow
node build.mjs && node exportar.mjs
python blender_casa.py blend
ESCALA=75 python blender_casa.py video && python montar.py
python reel.py plano.jpg
```
