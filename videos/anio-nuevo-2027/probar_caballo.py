"""Vista lateral de las poses: python probar_caballo.py modelo.glb carpeta"""
import sys, math, bpy, mathutils
sys.path.insert(0, sys.path[0] if sys.path[0] else '.')
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import horse
glb, out = sys.argv[-2:]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
h = horse.Horse(glb)
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = 4.2
co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co
co.location = (0, -10, 1.3); co.rotation_euler = (math.pi / 2, 0, 0)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .55, .65, 1)
su = bpy.data.lights.new('s', 'SUN'); su.energy = 4
so = bpy.data.objects.new('s', su); sc.collection.objects.link(so); so.rotation_euler = (.8, .2, .3)
sc.render.engine = 'CYCLES'; sc.cycles.samples = 12; sc.cycles.use_denoising = True
sc.render.resolution_x = sc.render.resolution_y = 360
poses = [horse.gallop(i / 8) for i in range(8)] + [horse.leap(i / 4) for i in range(5)] + [horse.rear(a, .3) for a in (0, .5, 1)]
for i, p in enumerate(poses):
    h.key(i + 1, p, 0)
    sc.frame_set(i + 1)
    sc.render.filepath = f'{out}/p{i:02d}.png'
    bpy.ops.render.render(write_still=True)
