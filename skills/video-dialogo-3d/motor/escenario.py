"""Escenarios y objetos 3D con Blender (paquete bpy). Uso: PYTHON_CON_BPY escenario.py CARPETA/imagenes [nombre ...]
Fondos: cuarto, calle, plaza (cuadrados, sirven para vertical y horizontal). Objetos con fondo transparente: moneda, sobre.
Nunca modelar aqui a Elena ni a Jesus: su diseno sale siempre de duo.png."""
import bpy,math,sys,random,os
from mathutils import Vector
OUT=os.path.abspath(sys.argv[1]); os.makedirs(OUT,exist_ok=True); PIDE=sys.argv[2:]; pi=math.pi
def nuevo(rx,ry,fondo=(.02,.03,.09),fuerza=.6,trans=False,n=20):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True; b=s.world.node_tree.nodes['Background'].inputs; b[0].default_value=(*fondo,1); b[1].default_value=fuerza
    r=s.render; r.engine='CYCLES'; s.cycles.samples=n; s.cycles.max_bounces=4; s.cycles.adaptive_threshold=.05
    try: s.cycles.use_denoising=True
    except Exception: pass
    r.film_transparent=trans; r.resolution_x=rx; r.resolution_y=ry; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA' if trans else 'RGB'; s.view_settings.view_transform='Standard'; return s
def mat(c,rug=.55,metal=0,barniz=.15,emite=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF'].inputs; b['Base Color'].default_value=(*c,1); b['Roughness'].default_value=rug; b['Metallic'].default_value=metal; b['Coat Weight'].default_value=barniz
    if emite: b['Emission Color'].default_value=(*c,1); b['Emission Strength'].default_value=emite
    return m
def pon(o,m,bis=0):
    o.data.materials.append(m)
    if bis: q=o.modifiers.new('b','BEVEL'); q.width=bis; q.segments=4
    bpy.ops.object.shade_smooth_by_angle(angle=.6) if hasattr(bpy.ops.object,'shade_smooth_by_angle') else None
    return o
def caja(x,y,z,a,b,c,m,bis=.04,rz=0): bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(0,0,rz)); o=bpy.context.object; o.scale=(a,b,c); bpy.ops.object.transform_apply(location=False,rotation=False); return pon(o,m,bis)
def bola(x,y,z,r,m,k=(1,1,1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=40,ring_count=24); o=bpy.context.object; o.scale=k; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def cil(x,y,z,r,h,m,rot=(0,0,0),bis=0,v=48): bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=(x,y,z),rotation=rot,vertices=v); return pon(bpy.context.object,m,bis)
def luz(p,e,t=3,c=(1,1,1),a=(0,0,1)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=t; l.color=c; o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler(); o.visible_glossy=False
def cam(s,p,a,lente=35): c=bpy.data.cameras.new('c'); c.lens=lente; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler(); s.camera=o
def ver(s,n): s.render.filepath=f'{OUT}/{n}.png'; bpy.ops.render.render(write_still=True); print('listo',n,flush=True)
def cuarto():
    s=nuevo(1200,1200,(.03,.05,.16),.7); P=mat((.10,.13,.33),.8); caja(0,3,2.5,12,.2,7,P,0); caja(-5.2,0,2.5,.2,8,7,P,0); caja(0,0,-.1,12,8,.2,mat((.30,.14,.07),.35),0)
    for i in range(12): caja(-5.5+i,0,.005,.02,8,.02,mat((.12,.05,.03)),0)
    B=mat((.85,.80,.72)); caja(-1.6,2.85,3.1,2.5,.12,2.9,B,.05); caja(-1.6,2.78,3.1,2.2,.05,2.6,mat((.05,.12,.42),.2,0,0,1.0),0); bola(-1.1,2.72,3.7,.33,mat((1,.93,.7),.5,0,0,3.5),(1,.1,1))
    random.seed(2)
    for i in range(26): bola(-2.6+2*random.random(),2.74,1.95+2.3*random.random(),.018+.018*random.random(),mat((1,1,.9),.5,0,0,6),(1,.2,1))
    caja(-1.6,2.7,3.1,.09,.12,2.6,B,.02); caja(-1.6,2.7,3.1,2.2,.12,.09,B,.02)
    for d in(-1,1):
        for i in range(6): cil(-1.6+d*(1.35+i*.13),2.55,2.9,.1,3.7,mat((.62,.08,.14),.8))
    caja(2.6,1.6,.55,3.6,2.6,.5,mat((.35,.17,.08)),.08); caja(2.6,1.5,.95,3.4,2.5,.45,mat((.92,.88,.82),.9),.2); caja(2.6,1.0,1.1,3.5,1.7,.35,mat((.16,.30,.72),.9),.16); caja(2.6,2.8,1.6,3.7,.2,1.6,mat((.35,.17,.08)),.1); bola(1.9,2.3,1.35,.55,mat((1,.96,.9),.9),(1.1,.6,.45)); bola(3.3,2.3,1.35,.55,mat((.95,.55,.6),.9),(1.1,.6,.45))
    caja(.1,2.3,.6,.9,.8,1.2,mat((.42,.21,.1)),.06); cil(.1,2.3,1.5,.06,.6,mat((.8,.6,.25),.3,1)); bpy.ops.mesh.primitive_cone_add(radius1=.42,radius2=.24,depth=.5,location=(.1,2.3,1.95)); pon(bpy.context.object,mat((1,.62,.25),.8,0,0,3.2))
    caja(3.1,2.75,3.6,2.4,.4,.1,mat((.42,.21,.1)),.03)
    for i in range(9): caja(2.1+i*.2,2.7,3.98+.05*(i%3),.15,.3,.62+.1*(i%3),mat([(.8,.2,.2),(.95,.7,.2),(.2,.5,.8),(.3,.65,.4)][i%4]),.015)
    luz((.1,1.7,2.1),70,.6,(1,.62,.28),(.1,0,1)); luz((-1.6,1.9,4.2),160,2,(.5,.65,1),(0,-2,0)); luz((5,-5,6),260,4,(1,.72,.5)); cam(s,(0,-7.4,2.5),(0,2,2.35),32); ver(s,'cuarto')
def arbol(x,y,k=1,c=(.18,.48,.12)):
    cil(x,y,1.1*k,.16*k,2.2*k,mat((.28,.13,.06),.9)); random.seed(int(x*10)); h=mat(c,.85); h2=mat(tuple(v*1.5 for v in c),.85)
    for i in range(12): bola(x+(random.random()-.5)*1.9*k,y+(random.random()-.5)*1.3*k,(2.5+random.random()*1.5)*k,(.55+.35*random.random())*k,h if i%2 else h2)
def edificio(x,y,a,h,c,enc=.4):
    caja(x,y,h/2,a,2,h,mat(c,.8),.05); random.seed(int(x*7)); v=mat((1,.72,.35),.4,0,0,2.4); o=mat((.12,.2,.35),.15); b=mat((.93,.88,.8))
    for i in range(int(h/1.35)-1):
        for j in range(int(a/.95)):
            X=x-a/2+.55+j*.95; Z=1.9+i*1.35; caja(X,y-1.02,Z,.62,.1,.86,b,.02); caja(X,y-1.08,Z,.5,.06,.74,v if random.random()<enc else o,0); caja(X,y-1.12,Z-.5,.7,.2,.07,b,.02)
    caja(x,y-.1,h+.08,a+.2,2.2,.22,b,.04)
def farol(x,y): m=mat((.05,.06,.08),.3,.6); cil(x,y,1.7,.05,3.4,m); caja(x,y,3.55,.32,.32,.45,mat((1,.75,.35),.3,0,0,7),.04); caja(x,y,3.82,.42,.42,.08,m,.02)
def calle():
    s=nuevo(1200,1200,(.55,.28,.42),.8); caja(0,2,-.1,30,12,.2,mat((.36,.24,.24),.6),0); caja(0,-3.6,-.18,30,5,.2,mat((.09,.08,.12),.25),0); caja(0,-1.05,-.03,30,.25,.22,mat((.6,.52,.5)),.03)
    for x,a,h,c in((-8,4,7,(.75,.35,.2)),(-3.7,4,8.6,(.28,.45,.6)),(.5,4,6.6,(.86,.6,.28)),(4.7,4,9,(.62,.25,.28)),(8.9,4,7.4,(.4,.35,.62))): edificio(x,6,a,h,c,.55)
    for x in(-5.4,3.6): arbol(x,2.6,1.05,(.45,.22,.06))
    for x in(-2.6,6.2): farol(x,1.4)
    R=mat((.75,.05,.08),.35,0,.5); caja(1.1,2.9,1.3,.12,.12,2.6,R,.02); caja(1.1,2.8,2.6,.9,.1,.9,mat((1,.75,.1),.4),.1); caja(-.4,3,.5,2,.5,.12,mat((.5,.26,.12)),.03); caja(-1.2,3,.25,.12,.45,.5,R,.02); caja(.4,3,.25,.12,.45,.5,R,.02)
    luz((-9,-6,9),1500,4,(1,.55,.3),(0,4,2)); luz((8,-7,7),500,5,(.6,.45,1),(0,4,2)); cam(s,(0,-8.4,2.3),(0,4,2.7),30); ver(s,'calle')
def plaza():
    s=nuevo(1200,1200,(.36,.6,1),.8); caja(0,4,-.1,34,18,.2,mat((.82,.62,.42),.7),0)
    for i in range(15): caja(-14+i*2,4,.005,.04,18,.02,mat((.6,.42,.28)),0)
    for i in range(7): caja(0,-3+i*2,.005,34,.04,.02,mat((.6,.42,.28)),0)
    for x,a,h,c in((-9,4.4,6.4,(.95,.72,.42)),(-4.4,4.4,7.8,(.9,.5,.36)),(4.6,4.4,7.2,(.96,.8,.52)),(9.2,4.4,6.6,(.55,.72,.78))): edificio(x,10,a,h,c,.12)
    B=mat((.96,.9,.78),.7); caja(0,10.5,3.2,4.2,2,6.4,B,.05); bpy.ops.mesh.primitive_cone_add(radius1=2.4,radius2=0,depth=2,location=(0,10.5,7.3),vertices=4,rotation=(0,0,pi/4)); pon(bpy.context.object,mat((.72,.25,.14),.7)); caja(0,9.45,1.4,1.3,.1,2.8,mat((.36,.17,.07)),.1); cil(0,9.45,4.6,.75,.1,mat((.25,.5,.9),.2,0,0,.7),(pi/2,0,0)); caja(0,10.4,8.9,.12,.12,1.2,B,.02); caja(0,10.4,9.1,.7,.12,.12,B,.02)
    P=mat((.8,.76,.7),.5); cil(0,5.4,.3,1.9,.6,P,bis=.08); cil(0,5.4,.56,1.65,.1,mat((.2,.6,.85),.05,0,.6)); cil(0,5.4,1.1,.2,1.6,P); cil(0,5.4,1.8,.8,.16,P,bis=.06)
    for x,y in((-6.4,5.4),(6.4,5.4),(-3.4,7.8),(3.6,7.8)): arbol(x,y,1.05,(.13,.42,.08))
    for i in range(16): bola(-6.4+(i%4)*.4+(12 if i>7 else 0),4.1+.3*(i//4%2),.3,.2,mat([(.95,.2,.3),(1,.75,.15),(.95,.95,.95),(.75,.3,.8)][i%4],.7))
    luz((-10,-6,13),2700,3,(1,.82,.55),(0,6,1)); luz((9,-6,7),700,6,(.7,.8,1),(0,6,2)); cam(s,(0,-7,2.3),(0,6,3),32); ver(s,'plaza')
def moneda():
    s=nuevo(700,700,(.9,.8,.6),.8,True); O=mat((1,.62,.08),.22,1); cil(0,0,0,1.5,.26,O,(pi/2,0,0),.06,96); bpy.ops.mesh.primitive_torus_add(major_radius=1.3,minor_radius=.09,major_segments=96,location=(0,-.13,0),rotation=(pi/2,0,0)); pon(bpy.context.object,O)
    c=bpy.data.curves.new('h','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.09; c.bevel_depth=.06; c.bevel_resolution=5; N=60; q=c.splines.new('POLY'); q.points.add(N-1); q.use_cyclic_u=True   # corazon en relieve
    for i,v in enumerate(q.points): a=2*pi*i/N; v.co=(.05*16*math.sin(a)**3,.05*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))+.1,0,1)
    o=bpy.data.objects.new('h',c); bpy.context.collection.objects.link(o); o.location=(0,-.17,0); o.rotation_euler=(pi/2,0,0); c.materials.append(mat((1,.78,.25),.16,1))
    luz((-3,-5,4),500,3,(1,.95,.85),(0,0,0)); luz((4,-3,-1),160,2,(1,.6,.3),(0,0,0)); cam(s,(.9,-7,.8),(0,0,0),62); ver(s,'moneda')
def sobre():
    s=nuevo(900,700,(.8,.8,.95),.7,True); P=mat((.96,.86,.66),.85,0,0); caja(0,0,0,3.4,.14,2.2,P,.05)
    me=bpy.data.meshes.new('t'); me.from_pydata([(-1.68,-.09,1.08),(1.68,-.09,1.08),(0,-.2,-.25)],[],[(0,2,1)]); o=bpy.data.objects.new('t',me); bpy.context.collection.objects.link(o); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.05; me.materials.append(mat((.88,.74,.5),.85,0,0)); cil(0,-.2,-.12,.34,.14,mat((.72,.03,.07),.3,0,.6),(pi/2,0,0),.04)
    luz((-3,-5,4),420,3,(1,.95,.9),(0,0,0)); luz((4,-4,1),160,2,(1,.7,.5),(0,0,0)); cam(s,(-.8,-7.5,1.2),(0,0,0),58); ver(s,'sobre')
for n in PIDE or('cuarto','calle','plaza','moneda','sobre'): globals()[n]()
