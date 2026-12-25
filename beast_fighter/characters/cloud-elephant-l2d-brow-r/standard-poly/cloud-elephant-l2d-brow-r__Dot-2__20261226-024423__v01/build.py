import bpy, math, json, os
from mathutils import Vector
from math import sin,cos
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(path):
    bpy.ops.import_scene.gltf(filepath=os.path.abspath(path))
    return [o for o in bpy.context.selected_objects if o.type=='MESH']
head=imp('head.glb');eye=imp('eye-r.glb');qa=imp('eye-l.glb');left=imp('brow-l.glb')[0]
pivot=Vector((-left.location.x,left.location.y,left.location.z))
keys=left.data.shape_keys.key_blocks
names=[k.name for k in keys]
def mirror(v):
    p=left.matrix_world@v
    return Vector((-p.x,p.y,p.z))-pivot
coords=[[mirror(k.data[i].co) for i in range(len(left.data.vertices))] for k in keys]
# Weld GLB split normal vertices only when all morph coordinates agree.
lut={}; remap=[]; representatives=[]
for i in range(len(coords[0])):
    key=tuple(round(float(v),8) for layer in coords for v in layer[i])
    if key not in lut:lut[key]=len(representatives);representatives.append(i)
    remap.append(lut[key])
faces=[tuple(remap[i] for i in reversed(p.vertices)) for p in left.data.polygons]
m=bpy.data.meshes.new('Brow solid ink mirrored');m.from_pydata([coords[0][i] for i in representatives],[],faces);m.update()
o=bpy.data.objects.new('CE_Brow_R',m);bpy.context.collection.objects.link(o);o.location=pivot;m.materials.append(left.data.materials[0])
for p in m.polygons:p.use_smooth=False
for key,layer in zip(names,coords):
    k=o.shape_key_add(name=key)
    for idx,i in enumerate(representatives):k.data[idx].co=layer[i]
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
for n in ('Neutral','Raised','Inward'):
    pose(n);render('qa-head-brow-'+n.lower()+'.png',768)
for ob in head+eye+qa+[left]:bpy.data.objects.remove(ob,do_unlink=True)
for n in ('Neutral','Raised','Inward'):
    pose(n);render('brow-'+n.lower()+'.png',2048)
pose('Neutral')
for deg in (-15,15):
    rad=math.radians(deg);cam.location=(3*sin(rad),3*cos(rad),.5);aim(cam,(0,0,.5));render('brow-yaw-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
s.render.resolution_x=2048;s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('delivery/cloud-elephant-brow-r.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('delivery/cloud-elephant-brow-r.glb'),use_selection=True,export_format='GLB',export_morph=True)
print('BUILD_OK',list(pivot),len(m.vertices),len(m.polygons))

