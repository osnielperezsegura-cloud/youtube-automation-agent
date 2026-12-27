"""Video "2026 -> 2027": construye la escena, anima los 600 fotogramas y los renderiza.

python scene.py --glb caballo.glb --out frames [--frames 1-600 | 45,200] [--scale 100] [--samples 32]
"""
import argparse
import math
import os
import random
import sys

import bpy
from mathutils import Vector, noise

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import horse as H  # noqa: E402
import world as W  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--glb', required=True)
ap.add_argument('--out', required=True)
ap.add_argument('--frames', default='1-600')
ap.add_argument('--scale', type=int, default=100)
ap.add_argument('--samples', type=int, default=32)
ap.add_argument('--save')
args = ap.parse_args()

FPS, END = 30, 600
SHOTS = [(1, 90), (91, 165), (166, 234), (235, 300), (301, 375), (376, 465), (466, 510), (511, 600)]
CUTS = {b for _, b in SHOTS}
rnd = random.Random(7)


def shot_of(f):
    return next(i for i, (a, b) in enumerate(SHOTS) if a <= f <= b)


bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
scene = bpy.context.scene
scene.render.fps = FPS
scene.frame_start, scene.frame_end = 1, END


# ------------------------------------------------------------ 1. caballo (antes del entorno: posar es mas rapido)
def horse_state(f):
    """(pose, x, extra) del fotograma f."""
    s = shot_of(f)
    u = f / 14.0
    if s == 0:
        return H.gallop(u), -30 + (f - 1) * .23, {}
    if s == 1:
        return H.gallop(u), -37 + (f - 91) * .2, {}
    if s in (2, 3):
        return H.gallop(u), -35 + (f - 166) * .175, {}
    if s == 4:
        x = -19.5 + (f - 301) * .206
        pose = H.blend(H.gallop(u), H.leap(0), (f - 366) / 9)
        return pose, x, {}
    if s == 5:
        t = (f - 376) / 89
        p = t + .12 * math.sin(math.tau * t)             # camara lenta en lo alto del salto
        pose = H.blend(H.leap(p), H.gallop(u), (t - .93) / .07)
        return pose, -4.3 + 9.8 * p, {'arc': 3.1 * 4 * p * (1 - p)}
    if s == 6:
        return H.gallop(u), 5.5 + (f - 466) * .165, {}
    amount = min(1, max(0, (f - 514) / 20)) - .25 * min(1, max(0, (f - 585) / 15))
    return H.rear(amount, f / FPS), 13.0, {}


print('posando caballo...', flush=True)
horse = H.Horse(args.glb)
horse.apply(H.stand(0))
rest_low = horse.low_point() - horse.root.location.z
horse_x = {}
for f in range(1, END + 1):
    pose, x, extra = horse_state(f)
    horse_x[f] = x
    if 'arc' in extra:
        horse.key(f, pose, x, ground_lock=False, z=extra['arc'] - rest_low + .05)
    else:
        horse.key(f, pose, x)
horse_z = {}
for f in (376, 400, 420, 445, 465):
    t = (f - 376) / 89
    p = t + .12 * math.sin(math.tau * t)
    horse_z[f] = 3.1 * 4 * p * (1 - p)

# ------------------------------------------------------------ 2. entorno
print('construyendo entorno...', flush=True)
W.fog_group()
rock = W.pbr('roca', (.016, .016, .018), (.085, .075, .068), .45, .82, .9)
soil = W.pbr('suelo_oscuro', (.014, .013, .013), (.07, .06, .052), .5, .78, 1.0, 1.6, extra=W.lava_cracks)
cliff = W.pbr('pared', (.018, .015, .013), (.11, .085, .065), .3, .9, 1.0, 1.4, extra=W.strata)
meadow = W.pbr('prado', (.025, .06, .008), (.16, .17, .025), .35, .9, .8, 4)
blade = W.pbr('hierba', (.07, .17, .012), (.42, .34, .04), .6, .55, 0, fog=True)
flower, _ = W.emission('flor', (1.0, .52, .02), .9)
bark = W.pbr('corteza', (.012, .01, .008), (.05, .04, .03), 2, .9, .8)
W.build_side(-1, soil, cliff)
W.build_side(1, meadow, cliff)

rocks = [W.rock_mesh(f'roca{i}', rock, i) for i in range(6)]
mossy = [W.rock_mesh(f'piedra{i}', cliff, 20 + i) for i in range(3)]
for _ in range(520):                                              # piedras del lado oscuro
    x, y = -rnd.triangular(4.5, 60, 6), rnd.triangular(-40, 80, 6)
    size = rnd.paretovariate(2.2) * .09
    if abs(y) < 3.5:
        size = min(size, .11)
    elif -26 < y < -3 or abs(y) < 8:
        size = min(size, .4)
    if x < W.edge_x(-1, y) - size:
        W.place(rnd.choice(rocks), (x, y, W.ground_h(x, y, 1.1) + size * .2), (size, size, size * .7))
for _ in range(200):                                              # losas y escombro del sendero
    x, y = -rnd.uniform(4.3, 40), rnd.uniform(-2.8, 2.8)
    s = rnd.uniform(.03, .16)
    W.place(rnd.choice(rocks), (x, y, .02), (s * 1.6, s * 1.3, s * .45), (0, 0, rnd.uniform(0, 6.3)))
for _ in range(120):
    x, y = rnd.uniform(4.2, 36), rnd.uniform(-20, 30)
    s = rnd.paretovariate(2.5) * .08
    if abs(y) < 3:
        s = min(s, .1)
    if x > W.edge_x(1, y) + s:
        W.place(rnd.choice(mossy), (x, y, W.ground_h(x, y, .9)), (s * 1.4, s, s * .6), (0, 0, rnd.uniform(0, 6.3)))
for x, y, h in [(-13, 9, 4), (-25, 12, 5), (-19, 19, 3.5), (-9, 31, 5), (-30, 24, 6), (-16, 42, 5), (-41, 9, 5),
                (-7, 16, 2.6), (-23, 31, 4)]:
    W.dead_tree((x, y, W.ground_h(x, y, 1.1)), bark, h)
for i in range(26):                                               # montanas
    if i < 16:
        W.mountain((-rnd.uniform(12, 90), rnd.uniform(52, 118)), rnd.uniform(6, 14), rnd.uniform(7, 24), rock, i)
    else:
        W.mountain((rnd.uniform(20, 90), rnd.uniform(70, 118)), rnd.uniform(9, 16), rnd.uniform(4, 11), cliff, i)
for i, (x, y) in enumerate([(-78, -5), (-85, 25), (-70, 45), (95, 40), (90, -15)]):
    W.mountain((x, y), 18, 22 if x < 0 else 10, rock if x < 0 else cliff, 40 + i)
W.grass(blade, flower)

stone = W.pbr('piedra_2026', (.008, .008, .01), (.07, .055, .055), .7, .45, 1.0, 3, fog=False, extra=W.number_cracks)
gold = W.pbr('oro', (1.0, .5, .08), (.55, .26, .02), 1.4, .18, .35, 5, metal=1.0, fog=False, extra=W.gold_glow)
mesh26 = W.number_mesh('2026', 1.0, .11, stone)
mesh27 = W.number_mesh('2027', 1.0, .11, gold)
chunks = []
for i, (center, verts, faces) in enumerate(W.shatter(mesh26)):
    o = W.mesh_obj(f'trozo{i}', verts, faces, stone)
    chunks.append((o, center, rnd.uniform(0, 1), Vector((rnd.uniform(-1, 1), rnd.uniform(-1, .2), rnd.uniform(-.2, .6))),
                   Vector((rnd.uniform(-3, 3), rnd.uniform(-3, 3), rnd.uniform(-3, 3)))))
whole26 = W.link(bpy.data.objects.new('n2026', mesh26))
n27 = W.link(bpy.data.objects.new('n2027', mesh27))

# (posicion, giro, escala) por plano
P26 = {0: ((-10, 12, .9), .22, 5.6), 1: ((-31, 8, .5), 0, 4.6)}
P27 = {0: ((9.6, 16, 1.2), -.22, 5.3), 1: ((12, 30, .8), 0, 5), 2: ((40, 40, .8), -.9, 6), 3: ((34, 40, .8), -.6, 6),
       4: ((27, 4, 1.0), -math.pi / 2, 9), 5: ((34, 30, .8), -.8, 7), 6: ((22, 20, 1.0), -.35, 6.5), 7: ((13, 11, 1.4), 0, 6.0)}
BREAK = 108
for f in range(1, END + 1):
    s = shot_of(f)
    pos, rz, sc = P27[s]
    n27.location, n27.rotation_euler, n27.scale = pos, (0, 0, rz), (sc,) * 3
    for k in ('location', 'rotation_euler', 'scale'):
        n27.keyframe_insert(k, frame=f)
    if s in P26:
        p6, r6, s6 = P26[s]
        whole26.location, whole26.scale, whole26.rotation_euler = p6, (s6,) * 3, (0, 0, r6)
        whole26.keyframe_insert('rotation_euler', frame=f)
        whole26.keyframe_insert('location', frame=f)
        whole26.keyframe_insert('scale', frame=f)
for o, hidden in ((whole26, [(1, False), (BREAK, True)]),):
    for f, h in hidden:
        o.hide_render = h
        o.keyframe_insert('hide_render', frame=f)
for o, center, delay, vel, spin in chunks:
    for f, h in ((1, True), (BREAK, False), (166, True)):
        o.hide_render = h
        o.keyframe_insert('hide_render', frame=f)
    base, sc = Vector(P26[1][0]), P26[1][2]
    height = center.z / .8
    start = BREAK + (1 - height) * 22 + delay * 10               # cae primero lo de arriba
    for f in range(BREAK, 166):
        t = max(0, f - start) / FPS
        p = base + center * sc + vel * t * 2.2 + Vector((0, 0, -4.9 * t * t * 1.2))
        p.z = max(p.z, .25 + delay * .3)
        o.location, o.scale = p, (sc,) * 3
        o.rotation_euler = spin * min(t, 1.1) * .8
        for k in ('location', 'rotation_euler', 'scale'):
            o.keyframe_insert(k, frame=f)

# ------------------------------------------------------------ 3. camaras
camd = bpy.data.cameras.new('cam')
cam = W.link(bpy.data.objects.new('cam', camd))
scene.camera = cam
camd.sensor_fit = 'VERTICAL'
camd.sensor_height = 36
camd.clip_end = 600


def ease(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def camera_state(f):
    s = shot_of(f)
    a, b = SHOTS[s]
    t = (f - a) / (b - a)
    hx = horse_x[f]
    shake = Vector((noise.noise((f * .21, 0, 0)), 0, noise.noise((0, f * .27, 0))))
    fstop = 0
    if s == 0:
        e = ease(t)
        pos, look, lens = lerp((1.5, -46, 16), (-2.5, -30, 11), e), lerp((0, 16, 1), (-4, 16, 1.5), e), 32
    elif s == 1:
        pos = lerp((-25, -13, 1.3), (-27.5, -11, 2.0), ease(t)) + shake * .08
        look, lens = lerp((-30.5, 6, 3.6), (-29.5, 6, 2.6), ease(t)), 30
    elif s == 2:
        pos = Vector((hx + 1.8, -9.2, 1.5)) + shake * .12
        look, lens, fstop = Vector((hx + .35, 0, 1.65)), 42, 1.4
    elif s == 3:
        pos = Vector((hx + 8.5 - 2 * t, -5.2 + .8 * t, .65)) + shake * .14
        look, lens, fstop = Vector((hx + .2, 0, 1.6)), 40, 1.4
    elif s == 4:
        pos = Vector((hx - 9 + .8 * t, -2.6, 4.6 - .8 * t)) + shake * .12
        look, lens = Vector((hx + 9, .9, .9)), 30
    elif s == 5:
        z = 3.1 * 4 * (t + .12 * math.sin(math.tau * t)) * (1 - t - .12 * math.sin(math.tau * t))
        pos = Vector((-.8 + 2.6 * t, -9.4 + 1.0 * t, .7))
        look, lens = Vector((hx * .9 + .3, 0, 1.0 + z * .75)), 40
    elif s == 6:
        pos = Vector((hx + 3.8 - 1.2 * t, -9.0, 1.25)) + shake * .1
        look, lens, fstop = Vector((hx + .2, 0, 1.75)), 40, 1.4
    else:
        e = ease(t)
        pos = lerp((12.4, -8.2, 1.85), (13.3, -10.2, 1.7), e)
        look, lens = lerp((13, 0, 2.6), (13.2, 2, 4.4), e), 33
    return pos, look, lens, fstop


cam_pos = {}
for f in range(1, END + 1):
    pos, look, lens, fstop = camera_state(f)
    cam_pos[f] = pos
    cam.location = pos
    cam.rotation_euler = (look - pos).to_track_quat('-Z', 'Y').to_euler()
    camd.lens = lens
    camd.dof.use_dof = True
    camd.dof.focus_distance = max(2, (Vector((horse_x[f], 0, 1.6)) - pos).length)
    camd.dof.aperture_fstop = fstop or 22
    cam.keyframe_insert('location', frame=f)
    cam.keyframe_insert('rotation_euler', frame=f)
    camd.keyframe_insert('lens', frame=f)
    camd.dof.keyframe_insert('focus_distance', frame=f)
    camd.dof.keyframe_insert('aperture_fstop', frame=f)

# ------------------------------------------------------------ 4. cielo, luz, niebla
sky = W.sky()


def sun(name, angle):
    l = bpy.data.lights.new(name, 'SUN')
    l.angle = angle
    return W.link(bpy.data.objects.new(name, l))


key, rim, fill = sun('clave', .05), sun('contra', .03), sun('relleno', .5)
# por plano: (clave dir,color,energia) (contra ...) (relleno ...) (sol cielo, oro) (niebla color, densidad) exposicion
STORM_K = ((-.35, -.6, .7), (.62, .72, .9), 1.7)
STORM_R = ((.6, .55, .42), (.55, .72, 1.0), 4.2)
STORM_F = ((-.6, -.7, .2), (.45, .55, .75), .45)
LOOK = [
    (((.75, .25, .45), (1.0, .7, .42), 2.6), STORM_R, ((-.4, -.8, .5), (.55, .65, .9), 1.1), (1, -.05), 1.0, (.06, .07, .1), .0042, .3),
    (STORM_K, STORM_R, STORM_F, (1, .5), 0, (.04, .05, .075), .006, .35),
    (STORM_K, STORM_R, ((0, -1, .15), (.5, .6, .85), .7), (1, .5), 0, (.04, .05, .075), .007, .4),
    (((.55, -.65, .5), (.62, .72, .9), 2.0), STORM_R, STORM_F, (1, -.1), .12, (.045, .052, .075), .007, .4),
    (((.8, .15, .25), (1.0, .65, .32), 3.6), ((.7, -.5, .5), (.6, .7, 1.0), 1.2), STORM_F, (1, .1), 1.0, (.2, .14, .11), .0045, .1),
    (((.55, -.6, .42), (1.0, .66, .36), 2.6), ((.5, .75, .2), (1.0, .55, .2), 5.5), ((-.7, -.6, .2), (.4, .52, .85), .7), (.45, 1), .9, (.14, .11, .11), .0045, .15),
    (((.45, -.6, .45), (1.0, .7, .4), 3.0), ((.35, .8, .2), (1.0, .55, .18), 6.0), ((-.7, -.6, .3), (.45, .55, .85), .6), (.4, 1), 1.0, (.42, .24, .12), .005, 0),
    (((-.45, -.75, .4), (1.0, .72, .5), 1.1), ((.1, .9, .25), (1.0, .56, .2), 6.5), ((-.6, -.6, .3), (.42, .5, .85), .55), (.05, 1), .92, (.3, .18, .12), .0038, -.05),
]
for f in range(1, END + 1):
    s = shot_of(f)
    k, r, fi, sunxy, warm, fog, dens, expo = LOOK[s]
    for light, (d, color, energy) in ((key, k), (rim, r), (fill, fi)):
        light.rotation_euler = Vector(d).to_track_quat('Z', 'Y').to_euler()
        light.data.color, light.data.energy = color, energy
        if s == 7 and light != rim:
            light.data.energy = energy
        light.keyframe_insert('rotation_euler', frame=f)
        light.data.keyframe_insert('color', frame=f)
        light.data.keyframe_insert('energy', frame=f)
    v = Vector((*sunxy, 0)).normalized()
    for node, val in ((sky['sun_x'], v.x), (sky['sun_y'], v.y), (sky['gold'], warm)):
        node.outputs[0].default_value = val
        node.outputs[0].keyframe_insert('default_value', frame=f)
    W.FOG['color'].outputs[0].default_value = (*fog, 1)
    W.FOG['color'].outputs[0].keyframe_insert('default_value', frame=f)
    W.FOG['density'].outputs[0].default_value = dens
    W.FOG['density'].outputs[0].keyframe_insert('default_value', frame=f)
    scene.view_settings.exposure = expo
    scene.view_settings.keyframe_insert('exposure', frame=f)

# ------------------------------------------------------------ 5. efectos
boltmat, _ = W.emission('rayo', (.65, .75, 1.0), 30)
FLASH = {}
for start, pos in ((30, -34), (188, -26), (189, -26), (262, -38), (330, -12)):
    o = W.bolt((pos, 85, 42), (pos + rnd.uniform(-6, 6), 90, 2), boltmat)
    for f, h in ((1, True), (start, False), (start + 3, True)):
        o.hide_render = h
        o.keyframe_insert('hide_render', frame=f)
    FLASH.update({start: 1.6, start + 1: .4, start + 2: 1.0, start + 3: 0})
for f in range(1, END + 1):
    boom = 0
    if f >= 511:                                                 # destello de los fuegos en el cielo
        boom = .12 + .1 * math.sin(f * .7) * math.sin(f * .23)
    sky['flash'].outputs[0].default_value = FLASH.get(f, boom if boom else 0)
    sky['flash'].outputs[0].keyframe_insert('default_value', frame=f)

puffmat = W.puff_material()
puff_mesh = W.card('humo', 1, 1, puffmat)
puff_data = puff_mesh.data
bpy.data.objects.remove(puff_mesh)


def puff(birth, life, start, drift, size0, size1, color, alpha):
    o = W.link(bpy.data.objects.new('polvo', puff_data))
    o.visible_shadow = False
    for f, h in ((max(1, birth - 1), True), (birth, False), (min(END, birth + life), True)):
        o.hide_render = h
        o.keyframe_insert('hide_render', frame=f)
    shot_end = SHOTS[shot_of(birth)][1]
    roll = rnd.uniform(-.5, .5)
    for f in range(max(1, birth - 1), min(shot_end, birth + life) + 1):
        t = max(0, f - birth) / life
        p = Vector(start) + Vector(drift) * t
        to_cam = cam_pos[f] - p
        o.location = p
        o.rotation_euler = (0, roll, math.atan2(to_cam.x, -to_cam.y))
        o.scale = (size0 + (size1 - size0) * t ** .6,) * 3
        o.color = (*color, alpha * min(1, t * 5 + .25) * (1 - t))
        for k in ('location', 'rotation_euler', 'scale', 'color'):
            o.keyframe_insert(k, frame=f)


for a, b in (SHOTS[1], SHOTS[2], SHOTS[3], SHOTS[4], SHOTS[6]):   # polvo bajo los cascos
    s = shot_of(a)
    for f in range(a - 10, b, 2):
        f = max(a, f)
        warm = s == 6
        puff(f, 26, (horse_x[f] - rnd.uniform(.2, 1.3), rnd.uniform(-.7, .7), .15),
             (-rnd.uniform(.5, 2), rnd.uniform(-.8, .8), rnd.uniform(.3, 1.2)), .5, rnd.uniform(1.6, 3.0),
             (.55, .36, .16) if warm else (.1, .1, .11), .5 if warm else .75)
for f in range(BREAK, 164, 2):                                    # nube del derrumbe
    for _ in range(4):
        puff(f, 45, (P26[1][0][0] + rnd.uniform(-6, 6), 10 + rnd.uniform(-1.5, .5), rnd.uniform(.2, 2.5)),
             (rnd.uniform(-2, 2), -rnd.uniform(0, 2), rnd.uniform(.3, 2)), 1.2, rnd.uniform(3, 6), (.07, .065, .07), .8)
for a, b in SHOTS:                                                # bruma del abismo
    s = shot_of(a)
    color = (.15, .19, .28) if s < 4 else (.5, .36, .27)
    for i in range(22):
        y = -12 + i * 4 + rnd.uniform(-2, 2)
        puff(a, b - a + 1, (rnd.uniform(-2.5, 2.5), y, rnd.uniform(-19, -7)), (rnd.uniform(-.6, .6), 0, .8),
             rnd.uniform(6, 9), rnd.uniform(9, 12), color, .55)

debris = []


def stone_fall(birth, start, vel, size):
    o = W.place(rnd.choice(rocks), start, size)
    for f, h in ((max(1, birth - 1), True), (birth, False)):
        o.hide_render = h
        o.keyframe_insert('hide_render', frame=f)
    end = min(SHOTS[shot_of(birth)][1], birth + 45)
    o.hide_render = True
    o.keyframe_insert('hide_render', frame=min(END, end + 1))
    spin = Vector((rnd.uniform(-7, 7), rnd.uniform(-7, 7), rnd.uniform(-7, 7)))
    for f in range(max(1, birth - 1), end + 1):
        t = max(0, f - birth) / FPS
        o.location = Vector(start) + Vector(vel) * t + Vector((0, 0, -4.9 * t * t))
        o.rotation_euler = spin * t
        o.keyframe_insert('location', frame=f)
        o.keyframe_insert('rotation_euler', frame=f)


for f in range(172, 296, 3):                                      # el suelo salta tras el caballo
    for _ in range(3):
        stone_fall(f, (horse_x[f] - rnd.uniform(1.4, 3.5), rnd.uniform(-1.5, 1.5), .1),
                   (-rnd.uniform(0, 3), rnd.uniform(-2, 2), rnd.uniform(2, 5.5)), rnd.uniform(.05, .2))
for a, b, x in ((301, 375, -4.0), (376, 465, -4.1)):              # el borde se desprende
    for f in range(a, b - 8, 2):
        stone_fall(f, (x + rnd.uniform(-.5, .3), rnd.uniform(-3, 5), rnd.uniform(-1.5, 0)),
                   (rnd.uniform(.2, 2), rnd.uniform(-1, 1), rnd.uniform(-1, 1.5)), rnd.uniform(.07, .38))

water, phase = W.water_material()
for x, y, h in ((-4.6, 12, 22), (4.4, 7, 24), (-4.9, 27, 22), (4.7, 24, 20), (4.6, 42, 20), (-4.7, 48, 20), (4.5, -9, 24)):
    fall = W.card('cascada', rnd.uniform(1.2, 2.4), h, water)
    side = 1 if x > 0 else -1
    fall.location = (W.edge_x(side, y) - side * 1.1, y, -h / 2 - .1)
    fall.rotation_euler = (0, 0, side * -1.15)
for f in (1, END):
    phase.outputs[0].default_value = (f - 1) / FPS * .55
    phase.outputs[0].keyframe_insert('default_value', frame=f)

COLORS = [(1.0, .38, .03), (1.0, .6, .14), (1.0, .2, .03), (1.0, .72, .32)]
SPOTS = [(5, 42, 19), (21, 45, 24), (13, 50, 34), (-1, 48, 30), (27, 48, 36), (10, 40, 15), (19, 44, 14), (3, 50, 41), (24, 46, 17), (14, 47, 24)]
for i in range(20):
    birth = 494 + i * 5 if i < 8 else rnd.randint(528, 588)
    spot = Vector(SPOTS[i % len(SPOTS)]) + Vector((rnd.uniform(-3, 3), 0, rnd.uniform(-3, 3)))
    o, em = W.burst(spot, rnd.uniform(5, 8), COLORS[i % 4], i)
    for f, h in ((1, True), (birth, False), (birth + 38, True)):
        if f <= END:
            o.hide_render = h
            o.keyframe_insert('hide_render', frame=f)
    size = o.scale.x
    for f in range(birth, min(END, birth + 38) + 1):
        t = (f - birth) / 38
        o.scale = (size * (.08 + .92 * (1 - (1 - t) ** 3)),) * 3
        o.location = spot + Vector((0, 0, -2.2 * t * t))
        o.keyframe_insert('scale', frame=f)
        o.keyframe_insert('location', frame=f)
        em.inputs['Strength'].default_value = 7 * (1 - t) ** 1.6 * (1 if t < .6 else .6 + .4 * rnd.random())
        em.inputs['Strength'].keyframe_insert('default_value', frame=f)

# ------------------------------------------------------------ 6. cortes sin barrido y render
for action in bpy.data.actions:
    for layer in action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for fc in bag.fcurves:
                    for kp in fc.keyframe_points:
                        if round(kp.co.x) in CUTS:
                            kp.interpolation = 'CONSTANT'

r = scene.render
r.engine = 'CYCLES'
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, args.scale
r.use_persistent_data = True
r.use_motion_blur = True
r.motion_blur_shutter = .5
r.image_settings.file_format = 'PNG'
r.image_settings.compression = 40
c = scene.cycles
c.samples = args.samples
c.use_adaptive_sampling = True
c.adaptive_threshold = .025
c.use_denoising = True
c.denoiser = 'OPENIMAGEDENOISE'
c.max_bounces = 4
c.diffuse_bounces = 2
c.glossy_bounces = 3
c.transparent_max_bounces = 24
c.sample_clamp_indirect = 6
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'

if args.save:
    bpy.ops.wm.save_as_mainfile(filepath=args.save)
if '-' in args.frames:
    a, b = map(int, args.frames.split('-'))
    todo = range(a, b + 1)
else:
    todo = [int(x) for x in args.frames.split(',') if x]
os.makedirs(args.out, exist_ok=True)
for f in todo:
    path = os.path.join(args.out, f'f{f:04d}.png')
    if os.path.exists(path):
        continue
    scene.frame_set(f)
    r.filepath = path + '.tmp.png'
    bpy.ops.render.render(write_still=True)
    os.replace(r.filepath, path)
    print('OK', f, flush=True)
