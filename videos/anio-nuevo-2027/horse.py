"""Caballo: importa el modelo, lo tine de negro y lo posa por codigo (galope, salto, encabritado)."""
import math
import bpy
from mathutils import Matrix, Vector

TAU = math.tau
# Claves (fase, [brazo, antebrazo, cana, cuartilla]) en radianes respecto a la pose de reposo; + = hacia delante
FRONT = [(0, [.25, .45, .45, .3]), (.15, [0, 0, 0, -.25]), (.35, [-.25, -.55, -.65, -.8]),
         (.5, [-.1, -.35, -1.7, -2.1]), (.68, [.4, .3, -1.6, -1.9]), (.85, [.5, .75, .45, .3])]
HIND = [(0, [.35, .4, .45, .3]), (.17, [0, -.05, -.05, -.25]), (.35, [-.45, -.6, -.5, -.9]),
        (.52, [-.2, -.8, -.2, -1.2]), (.7, [.45, -.2, .6, -.3]), (.86, [.55, .4, .65, .2])]
LEGS = {  # pata: (huesos, desfase, claves)
    'HL': (['Thigh_L_029', 'Knee_L_030', 'Hock_L_031', 'Pastern_L_032', 'Hoof_L_033'], 0.00, HIND),
    'HR': (['Thigh_R_035', 'Knee_R_036', 'Hock_R_037', 'Pastern_R_038', 'Hoof_R_039'], 0.12, HIND),
    'FL': (['Shoulder_L_011', 'Elbow_L_012', 'Knee_L_013', 'Pastern_L_014', 'Hoof_L_015'], 0.45, FRONT),
    'FR': (['Shoulder_R_017', 'Elbow_R_018', 'Knee_R_019', 'Pastern_R_020', 'Hoof_R_021'], 0.57, FRONT),
}


def periodic(keys, u):
    """Catmull-Rom periodico sobre claves (t, lista)."""
    u %= 1.0
    n = len(keys)
    i = max(k for k in range(n) if keys[k][0] <= u)
    t0, t1 = keys[i][0], keys[(i + 1) % n][0] + (1 if i == n - 1 else 0)
    s = (u - t0) / (t1 - t0)
    p = [keys[(i + d) % n][1] for d in (-1, 0, 1, 2)]
    return [0.5 * (2 * b + (-a + c) * s + (2 * a - 5 * b + 4 * c - d) * s * s + (-a + 3 * b - 3 * c + d) * s ** 3)
            for a, b, c, d in zip(*p)]


def gallop(u):
    s, c = math.sin(TAU * u), math.cos(TAU * u)
    pose = {k: periodic(v[2], u - v[1]) for k, v in LEGS.items()}
    pose.update(pitch=.09 * math.sin(TAU * (u - .1)), neck=-.08 * math.sin(TAU * (u - .2)) - .05,
                head=.06 * c, tail=.35 + .12 * s, wave=u, lift=.22 * max(0, math.sin(TAU * (u - .55))))
    return pose


def keypose(pitch, neck, head, tail, hind, front, hind2=None, front2=None, lift=0, wave=0):
    return dict(pitch=pitch, neck=neck, head=head, tail=tail, lift=lift, wave=wave,
                HL=hind, HR=hind2 or hind, FL=front, FR=front2 or front)


LEAP = [  # (progreso 0..1, pose)
    (0.0, keypose(.45, .05, -.1, .1, [.35, -.2, .5, .1], [.6, .9, -1.5, -1.8])),
    (0.22, keypose(.35, -.1, 0, .45, [-.5, -.75, -.6, -.9], [.6, .7, -1.7, -2.0], front2=[.45, .5, -1.6, -1.9])),
    (0.5, keypose(.03, -.15, .05, .6, [-.65, -.9, -.7, -1.0], [.65, .9, -.7, -.9], [-.5, -.8, -.5, -.9], [.5, .6, -1.1, -1.3])),
    (0.78, keypose(-.22, .05, .05, .7, [-.2, -.9, 0, -.6], [.45, .6, .5, .35], front2=[.3, .35, -.3, -.6])),
    (1.0, keypose(-.12, .12, 0, .4, [.45, .1, .6, .1], [.1, .1, .1, -.3], front2=[.25, .4, .4, .2])),
]


def mix(a, b, t):
    if isinstance(a, list):
        return [x + (y - x) * t for x, y in zip(a, b)]
    return a + (b - a) * t


def blend(p, q, t):
    t = min(1, max(0, t))
    t = t * t * (3 - 2 * t)
    return {k: mix(p[k], q[k], t) for k in p}


def leap(s):
    s = min(1, max(0, s))
    for (a, p), (b, q) in zip(LEAP, LEAP[1:]):
        if s <= b:
            return blend(p, q, (s - a) / (b - a))
    return LEAP[-1][1]


def stand(t):
    b = math.sin(t * 2.2)
    return keypose(0, .02 * b, .02 * b, .15 + .15 * b, [0, 0, 0, 0], [0, 0, 0, 0], wave=t * .5)


def rear(amount, t):
    k = math.sin(t * 6.5)
    up = keypose(.82, -.25, -.25, -.05, [.35, -.25, .15, -.1], [.95 + .15 * k, 1.5 + .2 * k, -.9 - .3 * k, -1.3],
                 [.28, -.3, .1, -.15], [.8 - .15 * k, 1.2 - .2 * k, -1.2 + .3 * k, -1.5], wave=t * .7)
    return blend(stand(t), up, amount)


def black_material(mat, base, rough, coat):
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    for name in ('Base Color', 'Emission Color', 'Metallic', 'Roughness', 'Emission Strength'):
        for link in list(bsdf.inputs[name].links):
            nt.links.remove(link)
    noise = nt.nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 90
    ramp = nt.nodes.new('ShaderNodeMapRange')
    ramp.inputs['To Min'].default_value = rough * .8
    ramp.inputs['To Max'].default_value = rough * 1.2
    coord = nt.nodes.new('ShaderNodeTexCoord')
    nt.links.new(coord.outputs['Object'], noise.inputs['Vector'])
    nt.links.new(noise.outputs['Fac'], ramp.inputs['Value'])
    nt.links.new(ramp.outputs['Result'], bsdf.inputs['Roughness'])
    bsdf.inputs['Base Color'].default_value = (*base, 1)
    bsdf.inputs['Metallic'].default_value = 0
    bsdf.inputs['Emission Strength'].default_value = 0
    bsdf.inputs['Coat Weight'].default_value = coat
    bsdf.inputs['Coat Roughness'].default_value = .3


def fix_belly(obj):
    """El modelo original ata la barriga a las patas; pasa esos pesos a la columna."""
    spine = {'Pelvis_01': .0, 'Back1_02': .03, 'Back2_03': .07, 'Back3_04': .11}
    limb = ('Shoulder', 'Elbow', 'Thigh', 'Knee_L_030', 'Knee_R_036', 'Hip')
    names = [g.name for g in obj.vertex_groups]
    for v in obj.data.vertices:
        co = obj.matrix_world @ v.co
        k = min((co.x + .025) / .055, (.15 - co.x) / .05, (co.z + .125) / .03, 1)
        if k <= 0:
            continue
        moved = 0
        for index, weight in [(e.group, e.weight) for e in v.groups]:
            if names[index].startswith(limb):
                obj.vertex_groups[index].add([v.index], weight * (1 - k), 'REPLACE')
                moved += weight * k
        if moved:
            near = sorted(spine, key=lambda n: abs(spine[n] - co.x))[:2]
            d = [1 / (abs(spine[n] - co.x) + .005) for n in near]
            for n, w in zip(near, d):
                if n in names:
                    obj.vertex_groups[n].add([v.index], moved * w / sum(d), 'ADD')


class Horse:
    SCALE = 4.6

    def __init__(self, path):
        before = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=path)
        new = [o for o in bpy.data.objects if o not in before]
        for o in [o for o in new if o.name.startswith('Icosphere')]:
            new.remove(o)
            bpy.data.objects.remove(o)
        self.arm = next(o for o in new if o.type == 'ARMATURE')
        self.arm.animation_data_clear()
        for pb in self.arm.pose.bones:
            pb.matrix_basis.identity()
            pb.rotation_mode = 'QUATERNION'
        for o in new:
            if o.type != 'MESH':
                continue
            for m in o.data.materials:
                if m.name.startswith('Horn'):
                    bpy.data.objects.remove(o)
                    break
                style = {'Body': ((.011, .009, .008), .42, .25), 'Ears': ((.011, .009, .008), .45, .2),
                         'Hair': ((.006, .005, .005), .38, .1), 'Hooves': ((.015, .012, .01), .3, .3),
                         'Eyes': ((.004, .002, .001), .06, 1.0)}
                black_material(m, *style[m.name.split('.')[0]])
        for o in [o for o in bpy.data.objects if o not in before and o.type == 'MESH']:
            fix_belly(o)
        self.root = bpy.data.objects.new('horse_root', None)
        bpy.context.scene.collection.objects.link(self.root)
        for o in [o for o in bpy.data.objects if o not in before and o.parent is None and o != self.root]:
            o.parent = self.root
        self.root.scale = (self.SCALE,) * 3
        bpy.context.view_layer.update()
        inv = self.arm.matrix_world.to_3x3().inverted()
        self.fwd = (inv @ Vector((1, 0, 0))).normalized()
        self.up = (inv @ Vector((0, 0, 1))).normalized()
        self.names = [b.name for b in self.arm.data.bones]
        self.rest = {}

    def bone(self, key):
        hits = [n for n in self.names if n.startswith(key)]
        assert len(hits) >= 1, key
        return self.arm.pose.bones[hits[0]]

    def angle(self, v):
        return math.atan2(v.dot(self.up), v.dot(self.fwd))

    def turn(self, pb, diff):
        """Gira el hueso en el plano lateral (diff > 0 lleva +X hacia arriba)."""
        head = pb.matrix.translation.copy()
        rot = Matrix.Rotation(diff, 4, self.fwd.cross(self.up).normalized())
        pb.matrix = Matrix.Translation(head) @ rot @ Matrix.Translation(-head) @ pb.matrix
        bpy.context.view_layer.update()

    def apply(self, pose):
        for pb in self.arm.pose.bones:
            pb.matrix_basis.identity()
        bpy.context.view_layer.update()
        if not self.rest:
            for keys, _, _ in LEGS.values():
                for a, b in zip(keys, keys[1:]):
                    self.rest[self.bone(a).name] = self.angle(self.bone(b).head - self.bone(a).head)
        self.turn(self.bone('Pelvis'), pose['pitch'])
        self.turn(self.bone('Neck1_'), pose['neck'] * .7 - pose['pitch'] * .25)
        self.turn(self.bone('Neck3'), pose['neck'] * .5)
        self.turn(self.bone('Head'), pose['head'])
        # cola: angulo hacia arriba = giro negativo, con onda
        for i, key in enumerate(['Tailroot', 'Tail1_', 'Tail2_', 'Tail3_']):
            amt = [.25, .1, .05, .03][i] * pose['tail'] + .07 * math.sin(TAU * (pose['wave'] * 1.3 - i * .18))
            self.turn(self.bone(key), -amt)
        for leg, (keys, _, _) in LEGS.items():
            for (a, b), delta in zip(zip(keys, keys[1:]), pose[leg]):
                pa = self.bone(a)
                cur = self.angle(self.bone(b).head - pa.head)
                diff = (self.rest[pa.name] + delta - cur + math.pi) % TAU - math.pi
                self.turn(pa, diff)

    def low_point(self):
        w = self.arm.matrix_world
        return min((w @ pb.head).z for pb in self.arm.pose.bones if pb.name.startswith('Hoof'))

    def key(self, frame, pose, x, y=0.0, ground=0.0, heading=0.0, ground_lock=True, z=0.0):
        self.root.location = (0, 0, 0)
        self.root.rotation_euler = (0, 0, 0)
        bpy.context.view_layer.update()
        self.apply(pose)
        low = self.low_point()
        zz = ground - low + pose['lift'] + .05 if ground_lock else z
        self.root.location = (x, y, zz)
        self.root.rotation_euler = (0, 0, heading)
        self.root.keyframe_insert('location', frame=frame)
        self.root.keyframe_insert('rotation_euler', frame=frame)
        for pb in self.arm.pose.bones:
            pb.keyframe_insert('rotation_quaternion', frame=frame)
            pb.keyframe_insert('location', frame=frame)
