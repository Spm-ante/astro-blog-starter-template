# simple cut-away model of proposal 4, clean colours
import bpy, math
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mat(n,h,a=1):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; c=[(int(h[i:i+2],16)/255)**2.2 for i in (0,2,4)]
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.75; b.inputs['Alpha'].default_value=a; return m
M=dict(wall=mat('w','f4f1ea'),cut=mat('c','2c3a34'),floor=mat('f','d9c7a6'),hall=mat('h','c98a63'),stair=mat('s','d08a6c'),cold=mat('k','7fb4cf'),sage=mat('g','a9bd98'),top=mat('t','b98d5a'),white=mat('v','fbfaf7'),glass=mat('gl','bcdde6',.35),loft=mat('l','e9d9b8',.45),cloth=mat('cl','d9d3c4'),man=mat('m','4d5a55'))
def box(x,y,z,m,b=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x[0]+x[1])/2,(y[0]+y[1])/2,(z[0]+z[1])/2)); o=bpy.context.object; o.scale=(abs(x[1]-x[0]),abs(y[1]-y[0]),abs(z[1]-z[0])); bpy.ops.object.transform_apply(location=False,scale=True); o.data.materials.append(M[m])
    if b: q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=2
    return o
def prism(pts,z,m):
    me=bpy.data.meshes.new('p'); n=len(pts); me.from_pydata([(*p,z[0]) for p in pts]+[(*p,z[1]) for p in pts],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]); o=bpy.data.objects.new('p',me); sc.collection.objects.link(o); me.materials.append(M[m]); return o
H=2.3
def wall(x,y,h,z0=0): box(x,y,(z0,h),'wall'); box(x,y,(h,h+.012),'cut')
box((0,8.9),(0,5.5),(-.2,0),'floor'); box((2.9,6.1),(5.5,7.7),(-.2,0),'hall')
# north wall with openings
for a,b in ((0,2.04),(2.76,4.08),(4.98,6.69),(7.46,8.9)): wall((a,b),(5.33,5.5),H)
for a,b,z0,z1 in ((2.04,2.76,1.2,1.8),(6.69,7.46,1.05,2.0),(4.08,4.98,0,2.05)):
    if z0: box((a,b),(5.33,5.5),(0,z0),'wall'); box((a,b),(5.40,5.42),(z0,z1),'glass')
    wall((a,b),(5.33,5.5),H,z1)
wall((0,.17),(0,5.5),H); L=.12
box((.17,8.9),(0,.17),(0,L),'cut'); box((8.73,8.9),(.17,5.33),(0,L),'cut')            # south and east walls cut away
for a,b in ((.17,1.25),(2.03,4.45),(5.23,5.33)): wall((2.88,2.98),(a,b),H)
for a,b in ((1.25,2.03),(4.45,5.23)): wall((2.88,2.98),(a,b),H,2.0); box((2.92,2.95),(a,b),(0,2.0),'sage')
wall((.17,2.88),(3.34,3.44),H)
# entrance hall
wall((2.9,3.1),(5.5,7.7),H); wall((3.1,4.05),(7.5,7.7),H); wall((4.95,6.1),(7.5,7.7),H); wall((4.05,4.95),(7.5,7.7),H,2.05); wall((5.9,6.1),(5.5,5.95),H); wall((5.9,6.1),(7.05,7.5),H); box((5.9,6.1),(5.95,7.05),(0,.9),'wall'); wall((5.9,6.1),(5.95,7.05),H,2.05)
box((3.1,3.7),(5.55,7.45),(0,2.1),'sage'); box((5.48,5.86),(5.62,7.38),(0,.45),'top'); box((4.05,4.95),(7.58,7.62),(0,2.05),'sage')
# kitchen
box((5.4,7.53),(4.74,5.33),(0,.86),'sage'); box((5.38,7.53),(4.70,5.33),(.86,.90),'top'); box((6.58,7.16),(4.80,5.24),(.87,.915),'white'); 
for k in range(1,4): box((5.4+.535*k-.004,5.4+.535*k+.004),(4.735,4.745),(.1,.85),'cut')
for a in (7.53,8.13): box((a+.006,a+.594),(4.73,5.33),(.05,2.2),'cold',.006); box((a+.05,a+.07),(4.70,4.72),(.9,1.5),'cut')
box((5.40,6.55),(5.10,5.33),(1.50,1.53),'top')
box((5.40,7.60),(2.56,3.55),(0,.86),'sage'); box((5.37,7.63),(2.25,3.59),(.86,.90),'top'); box((6.10,6.70),(2.98,3.47),(.90,.906),'cut')
for x in (5.8,6.5,7.2): bpy.ops.mesh.primitive_cylinder_add(radius=.17,depth=.04,location=(x,2.05,.65)); bpy.context.object.data.materials.append(M['top']); bpy.ops.mesh.primitive_cylinder_add(radius=.03,depth=.63,location=(x,2.05,.315)); bpy.context.object.data.materials.append(M['cut'])
box((8.36,8.73),(.35,3.95),(0,.80),'sage'); box((8.34,8.73),(.33,3.97),(.80,.83),'top')
for x in (3.2,4.08): box((x,x+.7),(.32,1.02),(.05,.42),'cloth',.05); box((x,x+.7),(.32,.47),(.3,.82),'cloth',.05)
# bath and bedroom
box((.17,1.05),(3.44,4.30),(0,.05),'white'); box((.76,1.14),(4.75,5.31),(0,.42),'white',.04); box((1.45,2.05),(4.93,5.31),(0,.85),'white'); box((.25,1.65),(.25,2.25),(0,.5),'cloth',.05)
box((.19,2.86),(2.76,3.33),(0,2.1),'sage')
# stair
r=2.42/12
for k in range(6): y=4.40-.25*k; box((2.98,3.80),(y-.27,y),((k+1)*r-.04,(k+1)*r),'top'); box((3.0,3.78),(y-.02,y),(k*r,(k+1)*r-.04),'white')
t=.82*math.tan(math.radians(30)); P=[(3.80,2.90)]
W=[[(3.80,2.90),(2.98,2.90),(2.98,2.90-t)],[(3.80,2.90),(2.98,2.90-t),(2.98,2.08),(3.80-t,2.08)],[(3.80,2.90),(3.80-t,2.08),(3.80,2.08)]]
for k,w in enumerate(W): prism(w,((k+7)*r-.04,(k+7)*r),'top'); prism(w,((k+6)*r-.02,(k+7)*r-.04),'white')
for k in range(2): x=3.80+.25*k; box((x,x+.27),(2.08,2.90),((k+10)*r-.04,(k+10)*r),'top'); box((x,x+.02),(2.10,2.88),((k+9)*r,(k+10)*r-.04),'white')
box((4.30,4.32),(2.08,2.90),(11*r,2.42),'white')
# stringers and the cupboard below
def side(pts,y,m):
    me=bpy.data.meshes.new('q'); n=len(pts); me.from_pydata([(a,y[0],b) for a,b in pts]+[(a,y[1],b) for a,b in pts],[],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]); o=bpy.data.objects.new('q',me); sc.collection.objects.link(o); me.materials.append(M[m])
def sidex(pts,x,m):
    me=bpy.data.meshes.new('q'); n=len(pts); me.from_pydata([(x[0],a,b) for a,b in pts]+[(x[1],a,b) for a,b in pts],[],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]); o=bpy.data.objects.new('q',me); sc.collection.objects.link(o); me.materials.append(M[m])
sidex([(4.40,0),(4.40,r-.05),(2.90,7*r-.10),(2.90,0)],(3.775,3.80),'sage'); side([(2.98,0),(2.98,7*r-.05),(3.80,9*r-.06),(4.30,11*r-.08),(4.30,0)],(2.08,2.105),'sage'); box((4.275,4.30),(2.08,2.90),(0,11*r-.05),'sage'); side([(3.80,0),(3.80,9*r-.06),(4.30,11*r-.08),(4.30,0)],(2.875,2.90),'sage')
box((3.62,3.63),(2.07,2.08),(.05,1.5),'cut'); box((3.56,3.58),(2.05,2.07),(.9,1.1),'cut'); box((3.67,3.69),(2.05,2.07),(.9,1.1),'cut')
# rail
def beam(a,b,rad,m):
    import mathutils; a,b=mathutils.Vector(a),mathutils.Vector(b); d=b-a; bpy.ops.mesh.primitive_cylinder_add(radius=rad,depth=d.length,location=(a+b)/2); o=bpy.context.object; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.data.materials.append(M[m])
for k in range(0,7): y=4.37-.25*k; z=min(k+1,6)*r; beam((3.76,y,z-.02),(3.76,y,z+.88+(.12 if k==6 else 0)),.012,'cut')
beam((3.76,4.40,r+.86),(3.76,2.87,7*r+.84),.022,'top')
# loft floor around the landing, see-through
box((4.32,4.95),(1.98,3.0),(2.31,2.42),'loft')
# people
def man(x,y,z,h=1.72): bpy.ops.mesh.primitive_uv_sphere_add(radius=.11,location=(x,y,z+h-.11)); bpy.context.object.data.materials.append(M['man']); bpy.ops.object.shade_smooth(); box((x-.17,x+.17),(y-.10,y+.10),(z,z+h-.25),'man',.09)
man(7.55,4.12,0); man(3.39,3.53,4*r)
g=bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.21)); m=mat('ground','ffffff'); bpy.context.object.data.materials.append(m)
import mathutils
def shot(name,loc,tgt,lens,res):
    c=bpy.data.cameras.new(name); c.lens=lens; o=bpy.data.objects.new(name,c); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(mathutils.Vector(tgt)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.camera=o; sc.render.resolution_x,sc.render.resolution_y=res; sc.render.filepath=name; bpy.ops.render.render(write_still=True)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.92,.95,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.75
s=bpy.data.lights.new('s','SUN'); s.energy=2.6; s.angle=.12; o=bpy.data.objects.new('s',s); sc.collection.objects.link(o); o.rotation_euler=(math.radians(38),math.radians(18),math.radians(20))
sc.render.engine='CYCLES'; sc.cycles.samples=32; sc.cycles.use_denoising=True; sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=-.15; sc.render.film_transparent=False
import sys; q=float(sys.argv[1]) if len(sys.argv)>1 else 1
D='/tmp/claude-0/s/708776666246/scratchpad/plan2/'
V=dict(a=((12.6,-3.6,7.4),(4.9,3.3,.5),44),b=((13.6,.4,7.2),(4.7,3.2,.5),44),d=((14.9,.1,8.3),(4.55,3.45,.3),46),c=((10.5,-3.2,9.4),(4.9,3.2,.4),44))
v=sys.argv[2]; shot(D+f'dock-{v}.png',V[v][0],V[v][1],V[v][2],(int(1600*q),int(1200*q)))

from bpy_extras.object_utils import world_to_camera_view as wc
import json; c=sc.camera; P=dict(trappa=(3.6,3.9,1.0),skafferi=(3.9,2.08,1.0),kyl=(8.13,4.73,2.25),forhall=(4.5,6.4,0),loft=(4.6,2.5,2.42),bad=(2.98,4.85,1.9),sov=(2.98,1.6,1.9))
json.dump({k:[wc(sc,c,mathutils.Vector(p))[0],1-wc(sc,c,mathutils.Vector(p))[1]] for k,p in P.items()},open(D+f'dock-{v}.json','w'))
