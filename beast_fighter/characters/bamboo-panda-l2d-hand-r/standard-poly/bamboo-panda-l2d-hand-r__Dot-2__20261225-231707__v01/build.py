import bpy,math,os
from math import sin,cos
from mathutils import Vector,Matrix
from pathlib import Path
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
left=imp('hand-l.glb')[0];p=Vector((.26,0,.27))
def reflected(v):
 q=left.matrix_world@v
 return Vector((-q.x,q.y,q.z))-p
keys=left.data.shape_keys.key_blocks
m=bpy.data.meshes.new('BP paw mirrored');m.from_pydata([reflected(v.co) for v in left.data.vertices],[],[tuple(reversed(f.vertices)) for f in left.data.polygons]);m.update()
o=bpy.data.objects.new('BP_Paw_R',m);bpy.context.collection.objects.link(o);o.location=p;m.materials.append(left.data.materials[0])
for f in m.polygons:f.use_smooth=True
normals=[];col=m.color_attributes.new(name='Color',type='BYTE_COLOR',domain='CORNER');source=left.data.color_attributes.active_color
for f in left.data.polygons:
 for i in reversed(f.loop_indices):
  q=left.data.corner_normals[i].vector;col.data[len(normals)].color=source.data[i].color;normals.append((-q.x,q.y,q.z))
m.normals_split_custom_set(normals)
for k in keys:
 sk=o.shape_key_add(name=k.name)
 for i,v in enumerate(k.data):sk.data[i].co=reflected(v.co)
o['artmesh']='BP_Paw_R';o['parameter']='ParamPawOpenR';o['wrist_m']=list(p)
bpy.data.objects.remove(left,do_unlink=True)
s=bpy.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=48;s.cycles.adaptive_threshold=.012;s.render.film_transparent=True;s.render.dither_intensity=0;s.render.threads_mode="FIXED";s.render.threads=8
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96)),('Fill',(1.5,2,1.25),48,3,(.90,.96,1)),('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
def render(name,res):
 s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.cycles.samples=24 if res<=1024 else 48;s.render.filepath=os.path.abspath('delivery/'+name);bpy.ops.render.render(write_still=True)
shape=o.data.shape_keys.key_blocks['Open'];shape.value=0
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;s.render.resolution_x=s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('delivery/bamboo-panda-paw-r.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('delivery/bamboo-panda-paw-r.glb'),use_selection=True,export_format='GLB',export_morph=True,export_animations=False)
render('front.png',2048);shape.value=1;render('open-front.png',2048);shape.value=0
for deg in (-15,15):
 rad=math.radians(deg);cam.location=(3*sin(rad),3*cos(rad),.5);aim(cam,(0,0,.5));render('angle-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
fore=None;upper=None
for f in sorted(Path('.').glob('*.glb')):
 obs=imp(str(f))
 if f.name=='forearm-r.glb':fore=obs[0]
 if f.name=='upper-arm-r.glb':upper=obs[0]
P0=o.matrix_world.copy();F0=fore.matrix_world.copy();A0=upper.matrix_world.copy()
def about(q,d):return Matrix.Translation(q)@Matrix.Rotation(math.radians(d),4,'Y')@Matrix.Translation(-q)
for val,sa,ea,wa,name in [(0,0,0,0,'qa-relaxed.png'),(1,0,0,0,'qa-open.png'),(1,-25,30,-15,'qa-chain.png')]:
 shape.value=val;S=about(Vector((.20,0,.57)),sa);E=about(Vector((.245,0,.40)),ea);W=about(p,wa);upper.matrix_world=S@A0;fore.matrix_world=S@E@F0;o.matrix_world=S@E@W@P0;bpy.context.view_layer.update();render(name,1024)
print('BUILD_OK',len(m.vertices),len(m.polygons),list(p))
