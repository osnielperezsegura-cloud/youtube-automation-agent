"""Arma en Blender la casa (salida/casa.glb): materiales, luces, animacion y camaras.
Uso (pip install bpy pillow):
  python blender_casa.py blend            guarda salida/casa.blend
  python blender_casa.py foto 30 45.5     fotogramas de prueba en esos segundos
  python blender_casa.py redes 77 26      fotos 1080x1350 para Facebook
  python blender_casa.py video [i n]      renderiza la parte i de n en salida/f/
"""
import bpy, math, os, sys
from mathutils import Vector
AQUI = os.path.dirname(os.path.abspath(__file__)); SAL = os.path.join(AQUI, 'salida')
FPS = 24
INT = 21.0      # segundo en que empieza el recorrido interior
X = lambda px: (px - 629) / 100
Y = lambda py: -(py - 816) / 100   # Blender: Z arriba, norte del plano = +Y

# (segundo, x, y, mira_x, mira_y) en pixeles del plano
RECORRIDO = [(0,-330,447,518,447),(2.5,40,447,518,430),(4.5,190,455,470,230),(6.5,270,430,470,190),(8.5,330,400,90,190),
 (10.5,410,440,720,430),(12.7,625,440,900,400),(14.5,640,430,880,210),(16.2,440,445,700,470),(17.8,440,480,320,640),
 (20,450,700,220,800),(22,440,850,130,960),(24,405,975,405,1200),(26,402,1165,210,1290),(28,402,1165,150,1330),
 (29.5,410,1000,500,1200),(31.5,639,1000,639,1300),(33.5,648,1170,560,1420),(35.2,642,1010,680,1250),(37,755,985,755,700),
 (39.2,740,790,890,590),(41,755,960,800,700),(42.5,950,975,975,1250),(44.7,945,1170,1100,1430),(46.5,964,1000,1040,1200),
 (48.3,1072,985,1072,650),(50.5,1072,850,1040,560),(53,1072,840,1130,680)]
FIN = INT + RECORRIDO[-1][0]       # aqui se quita el techo y se ve todo desde arriba
TOTAL = FIN + 6
ROTULOS = [(4.5,'Sala'),(10.8,'Cuarto 1'),(16.2,'Comedor'),(20,'Cocina'),(23.6,'Cuarto 3'),(29.8,'Cuarto 4'),
 (36,'Cuarto 2'),(41.6,'Cuarto 5'),(47.4,'Baño')]
# exterior: segundo, azimut, elevacion, distancia, altura del objetivo
ORBITA = [(0,0,89,45,0),(2,0,88,45,0),(5,-22,58,46,0),(10,14,54,44,0),(14,30,50,45,0),(17.5,-30,26,54,1),(19,-55,20,50,1)]
NOMBRES = [('Sala',250,385),('Cocina',300,800),('Cuarto 1',700,330),('Cuarto 2',700,720),('Lavadora',1075,300),('Baño',1075,630),
 ('Pasillo',760,988),('Cuarto 3',300,1200),('Cuarto 4',640,1230),('Cuarto 5',965,1230)]

suave = lambda p: (lambda p: p*p*(3-2*p))(min(1, max(0, p)))
cuadro = lambda s: s * FPS + 1

def clave(o, ruta, idx, puntos, interp='BEZIER'):
    """puntos: [(segundo, valor)]"""
    v = getattr(o, ruta)
    for s, val in puntos:
        v[idx] = val; o.keyframe_insert(ruta, index=idx, frame=cuadro(s))
def fcurvas(o):
    ad = o.animation_data
    if not ad or not ad.action: return []
    from bpy_extras import anim_utils
    return anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves
def aparece(o, s):
    for i in range(3):
        clave(o, 'scale', i, [(0, 0.0001), (s, 1)])
    for fc in fcurvas(o):
        if fc.data_path == 'scale':
            for k in fc.keyframe_points: k.interpolation = 'CONSTANT'

def materiales():
    def nodos(nombre):
        for m in bpy.data.materials:
            if m.name.split('.')[0] == nombre: yield m, m.node_tree, next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    def ladrillo(nombre, w, h, junta, var, rough, giro=0, offset=0.5):
        for m, t, b in nodos(nombre):
            c = [*b.inputs['Base Color'].default_value]
            geo = t.nodes.new('ShaderNodeNewGeometry'); mp = t.nodes.new('ShaderNodeMapping'); br = t.nodes.new('ShaderNodeTexBrick')
            mp.inputs['Rotation'].default_value[2] = giro
            br.offset = offset
            br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = w; br.inputs['Row Height'].default_value = h
            br.inputs['Mortar Size'].default_value = 0.004
            br.inputs['Color1'].default_value = c; br.inputs['Color2'].default_value = [v * var for v in c[:3]] + [1]
            br.inputs['Mortar'].default_value = [v * junta for v in c[:3]] + [1]
            t.links.new(geo.outputs['Position'], mp.inputs['Vector']); t.links.new(mp.outputs['Vector'], br.inputs['Vector'])
            t.links.new(br.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    for n in ('m_c89b6d', 'm_d8b48a', 'm_bd8f62'): ladrillo(n, 1.3, 0.16, 0.45, 0.72, 0.4)
    ladrillo('m_d9d2c3', 0.6, 0.6, 0.55, 0.93, 0.25, offset=0); ladrillo('m_aecbd3', 0.3, 0.3, 0.6, 0.9, 0.2, offset=0)
    ladrillo('m_bfc3c6', 0.4, 0.4, 0.6, 0.93, 0.35, offset=0)
    for n in ('m_c9d0d5', 'm_d5dbe0', 'm_bfc5ca', 'm_e0c374', 'm_d9b44a'):
        for m, t, b in nodos(n): b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = 0.25
    for m, t, b in nodos('m_3f6f96'): b.inputs['Emission Color'].default_value = (0.1, 0.35, 0.7, 1); b.inputs['Emission Strength'].default_value = 0.8
    for m, t, b in nodos('m_a9cfe0'): b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = 0.03
    for m, t, b in nodos('m_ffe3a3'): b.inputs['Emission Color'].default_value = (1, 0.75, 0.4, 1); b.inputs['Emission Strength'].default_value = 3

def armar():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=os.path.join(SAL, 'casa.glb'))
    esc = bpy.context.scene; col = esc.collection
    esc.render.fps = FPS; esc.frame_start = 1; esc.frame_end = int(TOTAL * FPS)
    for o in bpy.data.objects:
        if o.type == 'EMPTY': o.empty_display_size = 0.01
    materiales()

    # --- construccion ---
    CAE = 0.6
    for o in list(bpy.data.objects):
        p = o.name.split('_')
        if p[0] not in ('piso', 'pared', 'dintel', 'cae') or len(p) < 3: continue
        t0 = int(p[2].split('.')[0]) / 1000
        if p[0] == 'pared':
            aparece(o, t0)
            fc = next(f for f in fcurvas(o) if f.data_path == 'scale' and f.array_index == 2)
            fc.keyframe_points[1].co[1] = 0.001; fc.keyframe_points[1].interpolation = 'BEZIER'
            fc.keyframe_points.insert(cuadro(t0 + 0.9), 1)
        elif p[0] == 'dintel': aparece(o, 15.9)
        else:
            aparece(o, t0); alto, z = (-0.5 if p[0] == 'piso' else 5), o.location.z
            puntos = [(t0, z + alto)] + [(t0 + CAE * k / 6, z + alto * (1 - (k / 6) ** 2)) for k in range(1, 7)]
            if p[0] == 'cae': puntos += [(t0 + CAE + 0.09, z + 0.12), (t0 + CAE + 0.18, z)]
            clave(o, 'location', 2, puntos)
            for fc in fcurvas(o):
                if fc.data_path == 'location':
                    for k in fc.keyframe_points: k.interpolation = 'LINEAR'
    par, techo = bpy.data.objects['paredes'], bpy.data.objects['techo']
    clave(par, 'scale', 2, [(0, .46), (14, .46), (16, 1), (FIN - 0.05, 1), (FIN, .46)])
    aparece(techo, 16)
    clave(techo, 'location', 2, [(16, 8)] + [(16 + 1.2 * k / 6, 8 * (1 - (k / 6) ** 2)) for k in range(1, 7)] + [(FIN - 0.05, 0), (FIN, 60)])
    # dinteles: al final se ocultan junto con el corte de paredes
    for o in bpy.data.objects:
        if o.name.startswith('dintel_'):
            for fc in fcurvas(o):
                k = fc.keyframe_points.insert(cuadro(FIN), 0.0001); k.interpolation = 'CONSTANT'

    # --- luces ---
    bpy.data.objects['terreno'].scale = (12, 12, 1)
    w = bpy.data.worlds.new('Cielo'); esc.world = w
    f = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
    f.inputs[0].default_value = (0.42, 0.62, 0.9, 1); f.inputs[1].default_value = 0.75
    sol = bpy.data.lights.new('Sol', 'SUN'); sol.energy = 3.2; sol.angle = 0.03; sol.color = (1, 0.93, 0.8)
    so = bpy.data.objects.new('Sol', sol); so.rotation_euler = (math.radians(38), math.radians(-22), math.radians(-25)); col.objects.link(so)
    for n, x, y, pot in [('Sala',295,330,75),('Comedor',290,640,60),('Cocina',330,900,65),('C1',720,320,75),('C2',720,700,70),('Lav',1090,260,40),
                         ('Bano',1075,690,55),('Pas1',640,988,35),('Pas2',1000,988,35),('C3',290,1250,70),('C4',650,1260,60),('C5',960,1250,65)]:
        l = bpy.data.lights.new('Luz ' + n, 'AREA'); l.shape = 'DISK'; l.size = 0.5; l.color = (1, 0.95, 0.88)
        o = bpy.data.objects.new('Luz ' + n, l); o.location = (X(x), Y(y), 2.5); col.objects.link(o)
        for s, e in [(0, 0), (16.9, 0), (17.2, pot), (FIN - 0.05, pot), (FIN, 0)]:
            l.energy = e; l.keyframe_insert('energy', frame=cuadro(s))

    # --- nombres para la vista final ---
    mt = bpy.data.materials.new('Texto')
    b = next(n for n in mt.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (0.01, 0.015, 0.03, 1)
    mp = bpy.data.materials.new('Placa')
    b = next(n for n in mp.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Emission Color'].default_value = (1, 1, 1, 1); b.inputs['Emission Strength'].default_value = 0.5
    for n, x, y in NOMBRES:
        c = bpy.data.curves.new('Nombre ' + n, 'FONT'); c.body = n; c.size = 0.5; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.offset = 0.008
        c.materials.append(mt); o = bpy.data.objects.new('Nombre ' + n, c); o.location = (X(x), Y(y), 1.72); col.objects.link(o)
        me = bpy.data.meshes.new('Placa ' + n); a, h = 0.16 * len(n) + 0.2, 0.34
        me.from_pydata([(-a, -h, 0), (a, -h, 0), (a, h, 0), (-a, h, 0)], [], [(0, 1, 2, 3)]); me.materials.append(mp)
        q = bpy.data.objects.new('Placa ' + n, me); q.location = (X(x), Y(y), 1.7); col.objects.link(q)
        aparece(o, FIN); aparece(q, FIN)

    # --- camaras ---
    def camara(nombre, fov):
        d = bpy.data.cameras.new(nombre); d.sensor_fit = 'VERTICAL'; d.angle = math.radians(fov); d.clip_start = 0.05; d.clip_end = 300
        o = bpy.data.objects.new(nombre, d); col.objects.link(o); return o
    def mirar(o, pos, obj):
        o.location = pos; o.rotation_euler = (Vector(obj) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    ext = camara('Camara 1 - Construccion y recorrido', 32)
    def orbita(s):
        i = max(k for k in range(len(ORBITA) - 1) if s >= ORBITA[k][0]) if s < ORBITA[-1][0] else len(ORBITA) - 2
        a, b = ORBITA[i], ORBITA[i + 1]; p = suave((s - a[0]) / (b[0] - a[0]))
        az, el, d, h = [u + (v - u) * p for u, v in zip(a[1:], b[1:])]; az, el = math.radians(az), math.radians(el)
        return Vector((d * math.cos(el) * math.sin(az), -d * math.cos(el) * math.cos(az), h + d * math.sin(el))), Vector((0, 0, h))
    # recorrido suavizado: posicion y direccion de mirada
    rumbos = []
    for s, x, y, mx, my in RECORRIDO:
        a = math.atan2(-(my - y), mx - x)
        if rumbos: a = rumbos[-1] + math.remainder(a - rumbos[-1], 2 * math.pi)
        rumbos.append(a)
    def crudo(s):
        s = max(0, min(RECORRIDO[-1][0], s))
        i = max(k for k in range(len(RECORRIDO) - 1) if s >= RECORRIDO[k][0])
        a, b = RECORRIDO[i], RECORRIDO[i + 1]; p = (s - a[0]) / (b[0] - a[0])
        return a[1] + (b[1] - a[1]) * p, a[2] + (b[2] - a[2]) * p, rumbos[i] + (rumbos[i + 1] - rumbos[i]) * suave(p)
    def interior(s):
        n = [crudo(s + k * 0.05) for k in range(-7, 8)]
        x, y, a = [sum(v) / len(n) for v in zip(*n)]
        pos = Vector((X(x), Y(y), 1.6)); return pos, pos + Vector((math.cos(a), math.sin(a), -0.16))
    ult = None
    for f in range(1, int(FIN * FPS) + 2):
        s = (f - 1) / FPS; fov = 32
        if s < 19: pos, obj = orbita(s)
        elif s < INT:   # bajada hasta la puerta principal
            p = suave((s - 19) / (INT - 19)); a, ao = orbita(19); b, bo = interior(0)
            pos, obj = a.lerp(b, p), ao.lerp(bo, p); fov = 32 + 46 * p
        else: (pos, obj), fov = interior(s - INT), 78
        mirar(ext, pos, obj)
        if ult: ext.rotation_euler.make_compatible(ult)
        ult = ext.rotation_euler.copy()
        ext.data.angle = math.radians(fov)
        ext.keyframe_insert('location', frame=f); ext.keyframe_insert('rotation_euler', frame=f); ext.data.keyframe_insert('lens', frame=f)
    fin = camara('Camara 2 - Vista final', 32)
    for s, az in ((FIN, -10), (TOTAL, 8)):
        a, e = math.radians(az), math.radians(66)
        mirar(fin, Vector((44 * math.cos(e) * math.sin(a), -44 * math.cos(e) * math.cos(a), 44 * math.sin(e))), (0, 0, 0))
        fin.keyframe_insert('location', frame=cuadro(s)); fin.keyframe_insert('rotation_euler', frame=cuadro(s))
    # camaras fijas por cuarto, para explorar en Blender (Ctrl+Numpad 0 las activa)
    for n, x, y, mx, my in [('Sala',180,480,440,200),('Cocina',450,720,180,960),('Cuarto 1',570,440,900,220),('Cuarto 2',600,790,880,590),
        ('Cuarto 3',400,1150,170,1300),('Cuarto 4',650,1140,550,1430),('Cuarto 5',930,1140,1110,1430),('Bano',1080,870,1060,550),('Lavadora',1150,370,1000,170)]:
        mirar(camara('Interior - ' + n, 78), (X(x), Y(y), 1.6), (X(mx), Y(my), 0.9))
    for n, f, c in (('Construccion', 1, ext), ('Interior', int(cuadro(INT)), ext), ('Final', int(cuadro(FIN)), fin)):
        esc.timeline_markers.new(n, frame=f).camera = c
    esc.camera = ext

    # --- render ---
    r = esc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = 720, 1280
    c = esc.cycles; c.device = 'CPU'; c.samples = int(os.environ.get('MUESTRAS', 4)); c.use_adaptive_sampling = False
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'FAST'; c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transparent_max_bounces = 6
    c.sample_clamp_indirect = 3; c.caustics_reflective = c.caustics_refractive = False
    c.use_fast_gi = True; c.fast_gi_method = 'ADD'; c.ao_bounces_render = 1   # luz indirecta aproximada: mucho mas rapido
    w.light_settings.ao_factor = 0.25; w.light_settings.distance = 1.5
    r.resolution_percentage = int(os.environ.get('ESCALA', 100))
    r.use_persistent_data = True; esc.view_settings.view_transform = 'AgX'; esc.view_settings.look = 'AgX - Medium High Contrast'
    r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95
    return esc

def dibujar(esc, f, ruta):
    esc.frame_set(f)   # cambia de camara segun los marcadores
    for m in sorted(esc.timeline_markers, key=lambda m: m.frame):
        if m.frame <= f and m.camera: esc.camera = m.camera
    esc.render.filepath = ruta; bpy.ops.render.render(write_still=True)

if __name__ == '__main__':
    modo = sys.argv[1]; esc = armar()
    if modo == 'blend':
        esc.frame_set(int(cuadro(18.5))); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(SAL, 'casa.blend'), compress=True)
    elif modo == 'foto':
        for s in sys.argv[2:]: dibujar(esc, int(cuadro(float(s))), os.path.join(SAL, f't_{s}.jpg'))
    elif modo == 'redes':   # fotos 4:5 para Facebook
        esc.render.resolution_x, esc.render.resolution_y = 1080, 1350; esc.cycles.samples = 24
        for n, s in enumerate(sys.argv[2:], 1): dibujar(esc, int(cuadro(float(s))), os.path.join(SAL, f'foto-{n}.jpg'))
    elif modo == 'video':
        i, n = map(int, sys.argv[2:4]) if len(sys.argv) > 3 else (0, 1)
        for f in range(1 + i, esc.frame_end + 1, n):
            ruta = os.path.join(SAL, 'f', f'{f:05d}.jpg')
            if not os.path.exists(ruta): dibujar(esc, f, ruta)
