"""Entorno: cielo, niebla, terreno, numeros, vegetacion, polvo, cascadas, rayos y fuegos artificiales."""
import math
import os
import random

import bmesh
import bpy
from mathutils import Matrix, Vector, noise

rnd = random.Random(2027)


def link(obj):
    bpy.context.scene.collection.objects.link(obj)
    return obj


def mesh_obj(name, verts, faces, mat=None, smooth=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    if mat:
        me.materials.append(mat)
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    return link(bpy.data.objects.new(name, me))


class Tree:
    """Atajo para escribir arboles de nodos."""

    def __init__(self, nt):
        self.nt = nt

    def n(self, kind, inputs=None, **props):
        node = self.nt.nodes.new(kind)
        for k, v in props.items():
            setattr(node, k, v)
        for k, v in (inputs or {}).items():
            self.set(node.inputs[k], v)
        return node

    def set(self, socket, v):
        if isinstance(v, bpy.types.NodeSocket):
            self.nt.links.new(v, socket)
        else:
            socket.default_value = v

    def math(self, op, a, b=0.0, clamp=False):
        return self.n('ShaderNodeMath', {0: a, 1: b}, operation=op, use_clamp=clamp).outputs[0]

    def range(self, v, a, b, c=0.0, d=1.0):
        return self.n('ShaderNodeMapRange', {'Value': v, 'From Min': a, 'From Max': b, 'To Min': c, 'To Max': d},
                      interpolation_type='SMOOTHSTEP').outputs['Result']

    def mix(self, f, a, b):
        node = self.n('ShaderNodeMix', data_type='RGBA')
        self.set(node.inputs[0], f)
        self.set(node.inputs[6], a)
        self.set(node.inputs[7], b)
        return node.outputs[2]

    def noise(self, vec, scale, detail=4, rough=.55, dist=0.0):
        inp = {'Scale': scale, 'Detail': detail, 'Roughness': rough, 'Distortion': dist}
        if vec is not None:
            inp['Vector'] = vec
        return self.n('ShaderNodeTexNoise', inp).outputs['Fac']

    def rgb(self, c):
        node = self.n('ShaderNodeRGB')
        node.outputs[0].default_value = (*c, 1)
        return node.outputs[0]

    def value(self, v):
        node = self.n('ShaderNodeValue')
        node.outputs[0].default_value = v
        return node.outputs[0]


def material(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.node_tree.nodes.clear()
    t = Tree(m.node_tree)
    out = t.n('ShaderNodeOutputMaterial')
    return m, t, out


# ---------------------------------------------------------------- niebla comun
FOG = {}


def fog_group():
    g = bpy.data.node_groups.new('niebla', 'ShaderNodeTree')
    g.interface.new_socket('Shader', in_out='INPUT', socket_type='NodeSocketShader')
    g.interface.new_socket('Shader', in_out='OUTPUT', socket_type='NodeSocketShader')
    t = Tree(g)
    gin, gout = t.n('NodeGroupInput'), t.n('NodeGroupOutput')
    cam = t.n('ShaderNodeCameraData')
    lp = t.n('ShaderNodeLightPath')
    pos = t.n('ShaderNodeSeparateXYZ', {0: t.n('ShaderNodeNewGeometry').outputs['Position']})
    color = t.rgb((.04, .05, .07))
    density = t.value(.006)
    dist = t.math('SUBTRACT', 1, t.math('POWER', 2.718, t.math('MULTIPLY', t.math('SUBTRACT', cam.outputs['View Distance'], 6, True) if False else
                  t.math('MAXIMUM', t.math('SUBTRACT', cam.outputs['View Distance'], 8), 0), t.math('MULTIPLY', density, -1))))
    depth = t.range(pos.outputs['Z'], -30, -2, .95, 0)          # el fondo del abismo se pierde en la bruma
    f = t.math('MULTIPLY', t.math('MAXIMUM', dist, depth), lp.outputs['Is Camera Ray'])
    em = t.n('ShaderNodeEmission', {'Color': color})
    mix = t.n('ShaderNodeMixShader', {0: f, 1: gin.outputs[0], 2: em.outputs[0]})
    g.links.new(mix.outputs[0], gout.inputs[0])
    FOG.update(group=g, color=color.node, density=density.node)


def fogged(t, out, shader):
    node = t.n('ShaderNodeGroup')
    node.node_tree = FOG['group']
    t.nt.links.new(shader, node.inputs[0])
    t.nt.links.new(node.outputs[0], out.inputs['Surface'])


def pbr(name, color_a, color_b, scale, rough, bump=.6, bump_scale=None, metal=0.0, fog=True, extra=None):
    m, t, out = material(name)
    pos = t.n('ShaderNodeNewGeometry').outputs['Position']
    col = t.mix(t.range(t.noise(pos, scale, 8, .65), .35, .65), (*color_a, 1), (*color_b, 1))
    b = t.n('ShaderNodeBsdfPrincipled', {'Base Color': col, 'Roughness': rough, 'Metallic': metal})
    height = t.noise(pos, bump_scale or scale * 4, 10, .7)
    normal = t.n('ShaderNodeBump', {'Height': height, 'Strength': bump, 'Distance': .25}).outputs['Normal']
    t.set(b.inputs['Normal'], normal)
    if extra:
        extra(t, pos, b)
    if fog:
        fogged(t, out, b.outputs[0])
    else:
        t.nt.links.new(b.outputs[0], out.inputs['Surface'])
    return m


def lava_cracks(t, pos, b):
    flat = t.n('ShaderNodeVectorMath', {0: pos, 1: (1, 1, .05)}, operation='MULTIPLY').outputs[0]
    warp = t.n('ShaderNodeVectorMath', {0: flat, 1: t.n('ShaderNodeTexNoise', {'Scale': .9, 'Vector': flat}).outputs['Color']}, operation='ADD').outputs[0]
    edge = t.n('ShaderNodeTexVoronoi', {'Vector': warp, 'Scale': .33}, feature='DISTANCE_TO_EDGE').outputs['Distance']
    crack = t.range(edge, .0, .022, 1, 0)
    where = t.range(t.noise(flat, .11, 2), .56, .68)
    dark = t.mix(t.range(edge, 0, .05, 1, 0), b.inputs['Base Color'].links[0].from_socket, (.001, .001, .001, 1))
    t.set(b.inputs['Base Color'], dark)
    t.set(b.inputs['Emission Color'], (1, .07, .005, 1))
    t.set(b.inputs['Emission Strength'], t.math('MULTIPLY', t.math('MULTIPLY', crack, where), 6))


def number_cracks(t, pos, b):
    warp = t.n('ShaderNodeVectorMath', {0: pos, 1: t.n('ShaderNodeTexNoise', {'Scale': 1.3, 'Vector': pos}).outputs['Color']}, operation='ADD').outputs[0]
    edge = t.n('ShaderNodeTexVoronoi', {'Vector': warp, 'Scale': .75}, feature='DISTANCE_TO_EDGE').outputs['Distance']
    t.set(b.inputs['Emission Color'], (1, .06, .004, 1))
    t.set(b.inputs['Emission Strength'], t.math('MULTIPLY', t.range(edge, 0, .007, 1, 0), 1.6))


def gold_glow(t, pos, b):
    t.set(b.inputs['Emission Color'], (1.0, .45, .04, 1))
    t.set(b.inputs['Emission Strength'], t.range(t.noise(pos, .3, 3), .3, .7, .1, .65))


def strata(t, pos, b):
    band = t.noise(t.n('ShaderNodeVectorMath', {0: pos, 1: (.04, .04, 1)}, operation='MULTIPLY').outputs[0], 1.1, 5)
    col = t.mix(t.range(band, .48, .56), b.inputs['Base Color'].links[0].from_socket, (.07, .035, .018, 1))
    t.set(b.inputs['Base Color'], col)


# ---------------------------------------------------------------- terreno
def fbm(x, y, z=0.0, o=4):
    return noise.fractal((x, y, z), 1.0, 2.0, o)


def edge_x(side, y):
    calm = min(1, max(0, (abs(y) - 2.5) / 5))
    return side * (3.9 + calm * (1.6 * fbm(y * .13, side * 7.1) + .5 * fbm(y * .7, side * 3.3)) + .12 * fbm(y * 2.3, side))


def ground_h(x, y, amp):
    calm = min(1, max(0, (abs(y) - 3) / 7))
    return calm * amp * (.5 + fbm(x * .09, y * .09)) + .05 * fbm(x * .9, y * .9)


def build_side(side, top_mat, wall_mat):
    ys = []
    y = -55.0
    while y < 120:
        ys.append(y)
        y += .35 if -25 < y < 35 else 1.3
    # meseta
    offs = [0, .15, .4, .8, 1.3, 2, 2.8, 3.7, 4.7, 5.8, 7, 8.5, 10, 12, 14, 16.5, 19, 22, 26, 31, 37, 45, 55, 68, 85]
    verts, faces = [], []
    for y in ys:
        ex = edge_x(side, y)
        for i, o in enumerate(offs):
            x = ex + side * o
            z = ground_h(x, y, 1.1 if side < 0 else .9) - (.12 if i == 0 else 0)
            verts.append((x, y, z))
    n = len(offs)
    for j in range(len(ys) - 1):
        for i in range(n - 1):
            a = j * n + i
            f = (a, a + 1, a + n + 1, a + n)
            faces.append(f if side > 0 else f[::-1])
    mesh_obj(f'meseta{side}', verts, faces, top_mat)
    # pared: columnas de roca y estratos hasta el fondo
    zs = [0, -.15, -.4, -.8, -1.3, -1.9, -2.6, -3.4, -4.3, -5.3, -6.4, -7.6, -9, -10.5, -12.2, -14, -16, -18.5, -21, -24, -28, -33, -40]
    verts, faces = [], []
    for y in ys:
        ex = edge_x(side, y)
        col = noise.noise((y * 1.4, side * 5.0, 0))
        for k, z in enumerate(zs):
            d = min(1, -z / 2.5)
            shelf = .45 * math.floor(noise.noise((y * .08, z * .55, side)) * 4) / 4
            x = ex + side * d * (col * .9 + shelf + .35 * fbm(y * .8, z * .8, side)) - side * .03 * z * .6
            top = ground_h(ex, y, 1.1 if side < 0 else .9) - .12
            verts.append((x, y + .1 * fbm(y, z), top if k == 0 else z))
    n = len(zs)
    for j in range(len(ys) - 1):
        for i in range(n - 1):
            a = j * n + i
            f = (a, a + n, a + n + 1, a + 1)
            faces.append(f if side > 0 else f[::-1])
    mesh_obj(f'pared{side}', verts, faces, wall_mat)


def rock_mesh(name, mat, seed, rough=.55, subdiv=3):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=1)
    r = random.Random(seed)
    planes = [Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))).normalized() for _ in range(9)]
    for v in bm.verts:
        for p in planes:                                     # caras planas tipo roca partida
            over = v.co.dot(p) - .72
            if over > 0:
                v.co -= p * over
        v.co *= 1 + rough * fbm(v.co.x * 1.7 + seed, v.co.y * 1.7, v.co.z * 1.7)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    return me


def place(mesh, loc, scale, rot=None, name='roca'):
    o = bpy.data.objects.new(name, mesh)
    o.location = loc
    o.scale = scale if isinstance(scale, (tuple, list)) else (scale,) * 3
    o.rotation_euler = rot or (rnd.uniform(0, 6.3), rnd.uniform(0, 6.3), rnd.uniform(0, 6.3))
    return link(o)


def dead_tree(loc, mat, height):
    bm = bmesh.new()

    def branch(p, d, length, radius, depth):
        q = p + d * length
        ring = []
        side = d.orthogonal().normalized()
        for c, rad in ((p, radius), (q, radius * .55)):
            ring.append([bm.verts.new(c + (Matrix.Rotation(i * math.tau / 6, 3, d) @ side) * rad) for i in range(6)])
        for i in range(6):
            bm.faces.new((ring[0][i], ring[0][(i + 1) % 6], ring[1][(i + 1) % 6], ring[1][i]))
        if depth:
            for _ in range(3 if depth > 2 else 2):
                nd = (d + Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-.3, .8)))).normalized()
                branch(p + d * length * rnd.uniform(.55, 1), nd, length * rnd.uniform(.55, .75), radius * .5, depth - 1)

    branch(Vector((0, 0, -.2)), Vector((0, 0, 1)), height * .5, height * .07, 4)
    me = bpy.data.meshes.new('arbol')
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    o = link(bpy.data.objects.new('arbol', me))
    o.location = loc
    return o


def mountain(loc, r, h, mat, seed):
    n, rings = 120, 40
    verts, faces = [], []
    for k in range(rings + 1):
        u = k / rings
        for i in range(n):
            a = i * math.tau / n
            rad = r * (1 - u) ** .8 * (1 + .45 * fbm(math.cos(a) * 2 + seed, math.sin(a) * 2, u * 3) + .2 * fbm(math.cos(a) * 9, math.sin(a) * 9 + seed, u * 12))
            z = h * u * (1 + .25 * fbm(math.cos(a) * 3, math.sin(a) * 3 + seed, u * 4) + .08 * fbm(math.cos(a) * 14, math.sin(a) * 14, u * 20)) - 2
            verts.append((loc[0] + rad * math.cos(a), loc[1] + rad * math.sin(a), z))
    for k in range(rings):
        for i in range(n):
            a, b = k * n + i, k * n + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    mesh_obj('monte', verts, faces, mat)


def scatter_on_points(name, points, child):
    me = bpy.data.meshes.new(name)
    me.from_pydata(points, [], [])
    parent = link(bpy.data.objects.new(name, me))
    parent.instance_type = 'VERTS'
    child.parent = parent
    return parent


def grass(green, flower):
    for variant in range(5):
        verts, faces = [], []
        for _ in range(70):
            x, y = rnd.gauss(0, .17), rnd.gauss(0, .17)
            h, w = rnd.uniform(.08, .27), .007
            lean = Vector((rnd.uniform(-.1, .1), rnd.uniform(-.1, .1), 0))
            a = rnd.uniform(0, 6.3)
            s = Vector((math.cos(a), math.sin(a), 0)) * w
            p = Vector((x, y, 0))
            mid = p + Vector((0, 0, h * .6)) + lean * .35
            i = len(verts)
            verts += [p - s, p + s, mid + s * .7, mid - s * .7, p + Vector((0, 0, h)) + lean]
            faces += [(i, i + 1, i + 2, i + 3), (i + 3, i + 2, i + 4)]
        tuft = mesh_obj(f'mata{variant}', verts, faces, green)
        pts = []
        for _ in range(3300):
            x = rnd.triangular(3.9, 34, 6)
            y = rnd.triangular(-22, 34, 0)
            if x > abs(edge_x(1, y)) + .25:
                pts.append((x, y, ground_h(x, y, .9) - .02))
        scatter_on_points(f'cesped{variant}', pts, tuft)
    verts, faces = [], []
    for k in range(5):
        c = Vector((rnd.uniform(-.15, .15), rnd.uniform(-.15, .15), rnd.uniform(.14, .26)))
        i = len(verts)
        verts += [c + Vector((math.cos(j * 1.0472), math.sin(j * 1.0472), 0)) * .019 for j in range(6)]
        faces.append(tuple(range(i, i + 6)))
    bloom = mesh_obj('flores', verts, faces, flower)
    pts = []
    for _ in range(1400):
        x, y = rnd.triangular(4.2, 30, 7), rnd.triangular(-20, 26, 0)
        if x > abs(edge_x(1, y)) + .3 and noise.noise((x * .3, y * .3, 0)) > -.1:
            pts.append((x, y, ground_h(x, y, .9)))
    scatter_on_points('flores_p', pts, bloom)


# ---------------------------------------------------------------- numeros
def font():
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',
              '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',
              '/usr/share/fonts/truetype/liberation2/LiberationSerif-Bold.ttf'):
        if os.path.isfile(p):
            return bpy.data.fonts.load(p)
    return None


def number_mesh(text, size, depth, mat):
    cu = bpy.data.curves.new(text, 'FONT')
    cu.body = text
    f = font()
    if f:
        cu.font = f
    cu.align_x = 'CENTER'
    cu.size = size
    cu.extrude = depth
    cu.bevel_depth = size * .012
    cu.bevel_resolution = 3
    o = link(bpy.data.objects.new(text, cu))
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    me.materials.clear()
    me.materials.append(mat)
    me.transform(Matrix.Rotation(math.pi / 2, 4, 'X'))       # de pie, mirando a -Y
    return me


def shatter(mesh, pieces=46):
    """Parte los numeros en trozos (celdas alrededor de semillas) para el derrumbe."""
    xs = [v.co.x for v in mesh.vertices]
    zs = [v.co.z for v in mesh.vertices]
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.001)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    for _ in range(3):
        long = [e for e in bm.edges if e.calc_length() > .45]
        bmesh.ops.subdivide_edges(bm, edges=long, cuts=1)
        bmesh.ops.triangulate(bm, faces=bm.faces)
    seeds = [Vector((rnd.uniform(min(xs), max(xs)), 0, rnd.uniform(min(zs), max(zs)))) for _ in range(pieces)]
    bm.verts.ensure_lookup_table()
    groups = [[] for _ in seeds]
    for face in bm.faces:
        c = face.calc_center_median()
        c.y = 0
        groups[min(range(pieces), key=lambda i: (seeds[i] - c).length_squared)].append(face)
    out = []
    for faces in groups:
        if not faces:
            continue
        verts, index, polys = [], {}, []
        for f in faces:
            poly = []
            for v in f.verts:
                if v.index not in index:
                    index[v.index] = len(verts)
                    verts.append(v.co.copy())
                poly.append(index[v.index])
            polys.append(poly)
        c = sum(verts, Vector()) / len(verts)
        out.append((c, [v - c for v in verts], polys))
    bm.free()
    return out


# ---------------------------------------------------------------- efectos
def puff_material():
    """Humo/polvo: tarjeta con borde suave; color y opacidad vienen de object.color."""
    m, t, out = material('polvo')
    uv = t.n('ShaderNodeTexCoord').outputs['UV']
    info = t.n('ShaderNodeObjectInfo')
    off = t.n('ShaderNodeVectorMath', {0: uv, 1: (.5, .5, 0)}, operation='SUBTRACT').outputs[0]
    radius = t.n('ShaderNodeVectorMath', {0: off}, operation='LENGTH').outputs['Value']
    moved = t.n('ShaderNodeVectorMath', {0: uv, 1: t.n('ShaderNodeVectorMath', {0: info.outputs['Location'], 1: (.7, .7, .7)}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0]
    n = t.noise(moved, 3.5, 6, .65)
    alpha = t.math('MULTIPLY', t.range(radius, .12, .5, 1, 0), t.range(n, .38, .72))
    alpha = t.math('MULTIPLY', alpha, info.outputs['Alpha'], True)
    em = t.n('ShaderNodeEmission', {'Color': info.outputs['Color']})
    tr = t.n('ShaderNodeBsdfTransparent')
    mix = t.n('ShaderNodeMixShader', {0: alpha, 1: tr.outputs[0], 2: em.outputs[0]})
    t.nt.links.new(mix.outputs[0], out.inputs['Surface'])
    return m


def card(name, w, h, mat):
    o = mesh_obj(name, [(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [(0, 1, 2, 3)], mat)
    uv = o.data.uv_layers.new()
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[i].uv = c
    o.visible_shadow = False
    return o


def water_material():
    m, t, out = material('cascada')
    uv = t.n('ShaderNodeTexCoord').outputs['UV']
    scroll = t.n('ShaderNodeCombineXYZ')
    phase = t.value(0)
    t.set(scroll.inputs['Y'], phase)
    moved = t.n('ShaderNodeVectorMath', {0: uv, 1: scroll.outputs[0]}, operation='ADD').outputs[0]
    stretched = t.n('ShaderNodeVectorMath', {0: moved, 1: (9, 3.5, 1)}, operation='MULTIPLY').outputs[0]
    n = t.noise(stretched, 1, 6, .7)
    sep = t.n('ShaderNodeSeparateXYZ', {0: uv})
    side = t.math('MULTIPLY', t.range(sep.outputs['X'], 0, .3), t.range(sep.outputs['X'], 1, .7))
    alpha = t.math('MULTIPLY', t.math('MULTIPLY', t.range(n, .42, .75), side), t.range(sep.outputs['Y'], 0, .7, .1, .95))
    em = t.n('ShaderNodeEmission', {'Color': (.45, .53, .65, 1), 'Strength': .55})
    tr = t.n('ShaderNodeBsdfTransparent')
    mix = t.n('ShaderNodeMixShader', {0: alpha, 1: tr.outputs[0], 2: em.outputs[0]})
    t.nt.links.new(mix.outputs[0], out.inputs['Surface'])
    return m, phase.node


def emission(name, color, strength):
    m, t, out = material(name)
    em = t.n('ShaderNodeEmission', {'Color': (*color, 1), 'Strength': strength})
    t.nt.links.new(em.outputs[0], out.inputs['Surface'])
    return m, em


def glow(name, color, strength):
    """Luz aditiva: al apagarse se vuelve invisible (no queda en negro)."""
    m, t, out = material(name)
    em = t.n('ShaderNodeEmission', {'Color': (*color, 1), 'Strength': strength})
    add = t.n('ShaderNodeAddShader', {0: t.n('ShaderNodeBsdfTransparent').outputs[0], 1: em.outputs[0]})
    t.nt.links.new(add.outputs[0], out.inputs['Surface'])
    return m, em


def tube(verts, faces, pts, r0, r1):
    for (a, b, ra, rb) in ((pts[i], pts[i + 1], r0 + (r1 - r0) * i / (len(pts) - 1),
                            r0 + (r1 - r0) * (i + 1) / (len(pts) - 1)) for i in range(len(pts) - 1)):
        d = (b - a).normalized()
        s = d.orthogonal().normalized()
        u = d.cross(s)
        i = len(verts)
        verts += [a + s * ra, a + u * ra, a - s * ra, a - u * ra, b + s * rb, b + u * rb, b - s * rb, b - u * rb]
        faces += [(i + k, i + (k + 1) % 4, i + 4 + (k + 1) % 4, i + 4 + k) for k in range(4)]


def bolt(top, bottom, mat):
    pts = [Vector(top)]
    for k in range(1, 13):
        p = Vector(top).lerp(Vector(bottom), k / 12)
        pts.append(p + Vector((rnd.uniform(-2.2, 2.2), rnd.uniform(-1, 1), rnd.uniform(-1, 1))) * (1 if k < 12 else 0))
    verts, faces = [], []
    tube(verts, faces, pts, .16, .05)
    for k in (3, 6):
        fork = [pts[k]]
        for j in range(1, 5):
            fork.append(fork[-1] + Vector((rnd.uniform(-2.5, 2.5), 0, rnd.uniform(-2.4, -1))))
        tube(verts, faces, fork, .07, .02)
    return mesh_obj('rayo', verts, faces, mat)


def burst(center, radius, color, idx):
    mat, em = glow(f'fuego{idx}', color, 4)
    verts, faces = [], []
    for k in range(170):
        z = 1 - 2 * (k + .5) / 170
        a = k * 2.399963
        d = Vector((math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z))
        d += Vector((rnd.uniform(-.06, .06), rnd.uniform(-.06, .06), rnd.uniform(-.06, .06)))
        length = rnd.uniform(.82, 1.08)
        pts = [d * (length * u) + Vector((0, 0, -.16 * u * u)) for u in (.38, .6, .8, 1.0)]
        tube(verts, faces, pts, .0008, .0055)
    o = mesh_obj(f'fuego{idx}', verts, faces, mat)
    o.location = center
    o.scale = (radius,) * 3
    o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
    return o, em


# ---------------------------------------------------------------- cielo
def sky():
    w = bpy.data.worlds.new('cielo')
    bpy.context.scene.world = w
    w.use_nodes = True
    w.node_tree.nodes.clear()
    t = Tree(w.node_tree)
    out = t.n('ShaderNodeOutputWorld')
    d = t.n('ShaderNodeTexCoord').outputs['Generated']
    sep = t.n('ShaderNodeSeparateXYZ', {0: d})
    z = sep.outputs['Z']
    sun_x, sun_y = t.value(1), t.value(.5)
    gold, flash = t.value(1), t.value(0)
    toward = t.math('ADD', t.math('MULTIPLY', sep.outputs['X'], sun_x), t.math('MULTIPLY', sep.outputs['Y'], sun_y))
    warm = t.math('MULTIPLY', t.range(toward, -.1, .85), gold)
    # nubes en un plano sobre el horizonte
    inv = t.math('DIVIDE', 1, t.math('ADD', t.math('MAXIMUM', z, 0), .16))
    plane = t.n('ShaderNodeVectorMath', {0: d}, operation='SCALE')
    t.set(plane.inputs['Scale'], inv)
    cloud = t.noise(plane.outputs[0], 1.25, 12, .62, .35)
    fine = t.noise(plane.outputs[0], 4.0, 8, .6)
    cover = t.math('ADD', cloud, t.math('MULTIPLY', t.math('SUBTRACT', fine, .5), .35))
    mask = t.math('MULTIPLY', t.range(cover, .45, .66), t.range(z, .0, .12))
    height = t.range(z, 0, .55)
    storm = t.mix(height, (.13, .16, .21, 1), (.012, .018, .032, 1))
    storm = t.mix(mask, storm, t.mix(t.range(cover, .55, .8), (.11, .13, .17, 1), (.012, .015, .023, 1)))
    sunset = t.mix(t.range(z, -.02, .2), (1.25, .5, .16, 1), t.mix(t.range(z, .12, .6), (.5, .36, .33, 1), (.018, .045, .14, 1)))
    lit = t.mix(t.range(cover, .5, .75), (1.3, .55, .22, 1), (.12, .075, .09, 1))
    sunset = t.mix(t.math('MULTIPLY', mask, .9), sunset, lit)
    color = t.mix(warm, storm, sunset)
    glow = t.math('MULTIPLY', t.math('POWER', t.math('MAXIMUM', t.math('MULTIPLY', toward, t.range(z, -.2, .55, 1.05, .2)), 0), 9), gold)
    add = t.n('ShaderNodeMix', data_type='RGBA', blend_type='ADD')
    t.set(add.inputs[0], t.math('MULTIPLY', glow, 1.4))
    t.set(add.inputs[6], color)
    t.set(add.inputs[7], (2.2, 1.15, .42, 1))
    strength = t.math('MULTIPLY', t.math('ADD', 1, t.math('MULTIPLY', flash, t.math('ADD', mask, .4))), t.range(z, -.3, .0, .12, 1))
    bg = t.n('ShaderNodeBackground', {'Color': add.outputs[2], 'Strength': strength})
    t.nt.links.new(bg.outputs[0], out.inputs['Surface'])
    return dict(sun_x=sun_x.node, sun_y=sun_y.node, gold=gold.node, flash=flash.node, tree=w.node_tree)
