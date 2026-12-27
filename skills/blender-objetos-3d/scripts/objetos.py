import bpy,math,sys
from mathutils import Vector
OUT=sys.argv[-1]
def nuevo(rx,ry):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True
    s.world.node_tree.nodes['Background'].inputs[0].default_value=(.75,.82,1,1); s.world.node_tree.nodes['Background'].inputs[1].default_value=.55
    r=s.render; r.engine='CYCLES'; s.cycles.samples=48; s.cycles.use_denoising=False; r.film_transparent=True; r.resolution_x=rx; r.resolution_y=ry; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; s.view_settings.view_transform='Standard'; return s
def mat(c,rough=.4,metal=0,coat=.3):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF'].inputs; b['Base Color'].default_value=(*c,1); b['Roughness'].default_value=rough; b['Metallic'].default_value=metal; b['Coat Weight'].default_value=coat; return m
def tubo(pts,r,m,cyc=False,flat=1):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=8; c.resolution_u=24; c.use_fill_caps=True
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); s.use_cyclic_u=cyc
    for p,q in zip(s.bezier_points,pts): p.co=q; p.handle_left_type=p.handle_right_type='AUTO'
    o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.data.materials.append(m); return o
def luz(loc,e,size=3,c=(1,1,1)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=c; o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def cam(s,loc,at,lens):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); s.camera=o
def ver(s,n): s.render.filepath=OUT+'/'+n; bpy.ops.render.render(write_still=True)
# --- chancla: suela con forma de pie (2 capas) y tira en V
s=nuevo(700,1200)
P=[(0,2.35),(.62,2.12),(.93,1.35),(.82,.45),(.62,-.55),(.66,-1.45),(.5,-2.1),(0,-2.35),(-.5,-2.1),(-.66,-1.45),(-.6,-.55),(-.72,.45),(-.86,1.35),(-.58,2.12)]
def suela(z,h,k,m):
    c=bpy.data.curves.new('s','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=h; c.bevel_depth=.05; c.bevel_resolution=5; c.resolution_u=24
    q=c.splines.new('BEZIER'); q.bezier_points.add(len(P)-1); q.use_cyclic_u=True
    for a,(x,y) in zip(q.bezier_points,P): a.co=(x*k,y*k,0); a.handle_left_type=a.handle_right_type='AUTO'
    o=bpy.data.objects.new('s',c); bpy.context.collection.objects.link(o); o.location.z=z; o.data.materials.append(m)
suela(0,.13,1,mat((.75,.02,.16))); suela(.24,.05,.99,mat((1,.16,.36),.55)); 
t=mat((1,.62,.02),.3)
for d in (-1,1):
    o=tubo([(0,1.35,.28),(d*.2,1.02,.62),(d*.6,.3,.68),(d*.72,-.42,.25)],.105,t)
tubo([(0,1.35,.2),(0,1.35,.5)],.1,t); bpy.ops.mesh.primitive_uv_sphere_add(radius=.15,location=(0,1.3,.47)); b=bpy.context.object; b.data.materials.append(t); bpy.ops.object.shade_smooth()
luz((-4,3,7),620); luz((5,-3,4),260,3,(1,.85,.7)); cam(s,(1.3,-4.2,11),(0,0,.1),78); ver(s,'chancla.png')
# --- lentes redondos
def lentes(plegar):
    a=mat((.10,.035,.012),.22,0,.8); g=mat((.95,.62,.15),.2,1)
    for d in (-1,1):
        bpy.ops.mesh.primitive_torus_add(major_radius=.8,minor_radius=.085,major_segments=96,minor_segments=20,location=(d*1,0,.85),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(a); bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.1,location=(d*1.8,.02,1.05)); bpy.context.object.data.materials.append(g)
        if plegar: tubo([(d*1.82,.05,1.05),(d*1.86,1.2,1.05),(d*1.84,2.1,1.0),(d*1.8,2.6,.62)],.06,a)
    tubo([(-.24,0,1.02),(0,-.03,1.18),(.24,0,1.02)],.075,g)
s=nuevo(1100,760); lentes(1); luz((-4,-4,6),520); luz((4,-2,3),220,2,(1,.8,.55)); cam(s,(-1.6,-7.2,3.3),(0,.7,.8),70); ver(s,'lentes_mesa.png')
s=nuevo(1200,600); lentes(0); luz((-3,-5,5),480); luz((4,-3,2),200,2,(1,.8,.55)); cam(s,(0,-9,.85),(0,0,.85),78); ver(s,'lentes_frente.png')
