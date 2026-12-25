import bpy, math, json, os
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from math import sin,cos,pi
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(path):
    bpy.ops.import_scene.gltf(filepath=os.path.abspath(path))
    return [o for o in bpy.context.selected_objects if o.type=='MESH']
head=imp('aurora-bear-head.glb')
eye=imp('aurora-bear-eye-r.glb')
qa=[]
for f in ('aurora-bear-eye-l.glb','aurora-bear-brow-l.glb','aurora-bear-mouth.glb','aurora-bear-ear-l.glb','aurora-bear-ear-r.glb','aurora-bear-neck.glb','aurora-bear-torso.glb'):qa.extend(imp(f))
def bvh(obs):
    vs=[]; fs=[]
    for o in obs:
        off=len(vs); vs.extend(o.matrix_world@v.co for v in o.data.vertices)
        fs.extend(tuple(off+i for i in p.vertices) for p in o.data.polygons)
    return BVHTree.FromPolygons(vs,fs)
H=bvh(head)
def surface(x,z):
    p,*_=H.ray_cast(Vector((x,1,z)),Vector((0,-1,0)))
    if p is None: raise ValueError((x,z))
    return p.y
def lin(x): return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
mat=bpy.data.materials.new('Glacier slate ink');mat.use_nodes=True
bs=mat.node_tree.nodes.get('Principled BSDF')
bs.inputs['Base Color'].default_value=(*[lin(int(c,16)/255) for c in ('38','4A','54')],1)
bs.inputs['Roughness'].default_value=.86;bs.inputs['Specular IOR Level'].default_value=.2
mat.diffuse_color=bs.inputs['Base Color'].default_value
# Neutral gentle arch, raised surprise and inward/concern.
# right coordinate X positive; inner is -X. All three are above eye.
states={'Neutral':(.1012,.853,.023,.0038,.0026,-.0010),'Raised':(.1012,.874,.023,.0039,.0045,-.0003),'Inward':(.0952,.854,.025,.0038,.0014,.006)}
pivot=Vector((.1012,surface(.1012,.853)+.0026,.853));N=32
def coords(st):
    cx,cz,rx,rz,arc,tilt=states[st]
    xy=[(cx,cz+arc)]
    for j in range(N):
        t=2*pi*j/N;u=cos(t)
        xy.append((cx+rx*u,cz+rz*sin(t)+arc*(1-u*u)+tilt*u))
    result=[]
    for off in (.0050,.0031):
        result.extend(Vector((x,surface(x,z)+off,z))-pivot for x,z in xy)
    return result
v=coords('Neutral');faces=[];k=N+1
for j in range(N):
    a=1+j;b=1+(j+1)%N
    faces.extend([(0,b,a),(k,k+a,k+b),(a,b,k+b,k+a)])
m=bpy.data.meshes.new('Brow solid ink');m.from_pydata(v,[],faces);m.update()
o=bpy.data.objects.new('AB_Brow_R',m);bpy.context.collection.objects.link(o);o.location=pivot;m.materials.append(mat)
# ensure normals outward 
import bmesh
bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(m);bm.free()
for p in m.polygons:p.use_smooth=False
o.shape_key_add(name='Basis')
for n in ('Raised','Inward'):
    sk=o.shape_key_add(name=n)
    for i,c in enumerate(coords(n)):sk.data[i].co=c
def pose(n):
    for k in o.data.shape_keys.key_blocks[1:]:k.value=float(k.name==n)
def aim(obj,target):obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()
s=bpy.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=64;s.cycles.adaptive_threshold=.012;s.render.film_transparent=True;s.render.dither_intensity=0
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
camd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',camd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));camd.type='ORTHO';camd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96)),('Fill',(1.5,2,1.25),48,3,(.90,.96,1)),('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))]:
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
def render(name,res):
    s.cycles.samples=24 if res==768 else 64;s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath('delivery/'+name);bpy.ops.render.render(write_still=True)
# QA renders with actual head and eye on stable camera
for n in states:
    pose(n);render('qa-head-brow-'+n.lower()+'.png',768)
for ob in head+eye+qa:bpy.data.objects.remove(ob,do_unlink=True)
for n in states:
    pose(n);render('brow-'+n.lower()+'.png',2048)
pose('Neutral')
for deg in (-15,15):
    rad=math.radians(deg);cam.location=(3*sin(rad),3*cos(rad),.5);aim(cam,(0,0,.5));render('brow-yaw-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
s.render.resolution_x=2048;s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('delivery/aurora-bear-brow-r.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('delivery/aurora-bear-brow-r.glb'),use_selection=True,export_format='GLB',export_morph=True)
print('BUILD_OK',list(pivot))

