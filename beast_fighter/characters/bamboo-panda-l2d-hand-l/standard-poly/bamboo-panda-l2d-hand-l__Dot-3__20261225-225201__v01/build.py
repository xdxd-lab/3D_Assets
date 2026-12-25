import bpy,math,os
from mathutils import Vector,Matrix
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
src=imp('aurora-bear-paw-r.glb');assert len(src)==1
o=src[0];pivot=Vector((-.26,0,.27));S=Matrix.Diagonal((-1,1,1,1))
o.data.transform(Matrix.Diagonal((.96,1.04,.98,1))@Matrix.Translation(Vector((.25,0,-.27)))@S@o.matrix_world,shape_keys=True);o.data.flip_normals();o.data.update();o.matrix_world=Matrix.Translation(pivot);o.name='BP_Paw_L';o.data.name='Bamboo panda left paw'
# Recolor original plush part, preserving the pad gradient.
def lin(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
base=[lin(int('37383B'[i:i+2],16)/255) for i in (0,2,4)]; pad=[lin(int('65605C'[i:i+2],16)/255) for i in (0,2,4)]
a=o.data.color_attributes.active_color
for v in a.data:
 w=max(0,min(1,(.85-v.color[0])/.28));v.color=tuple((1-w)*b+w*c for b,c in zip(base,pad))+(1,)
o.data.materials[0].name='Charcoal plush and warm grey pad'
assert len(o.data.materials)==1 and o.data.shape_keys and 'Open' in o.data.shape_keys.key_blocks
k=o.data.shape_keys.key_blocks['Open'];k.value=0
s=bpy.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=160;s.cycles.adaptive_threshold=.012;s.render.film_transparent=True;s.render.dither_intensity=0
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96)),('Fill',(1.5,2,1.25),48,3,(.90,.96,1)),('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
def render(name,res):
 s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;s.render.resolution_x=2048;s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('bamboo-panda-paw-l.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('bamboo-panda-paw-l.glb'),use_selection=True,export_format='GLB',export_morph=True)
for val,name in [(0,'relaxed'),(1,'open')]:
 k.value=val;render('paw-'+name+'.png',2048)
k.value=0
for deg in (-15,15):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5));render('paw-yaw-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
f=imp('bamboo-panda-forearm-l.glb')[0]
elbow=Vector((-.245,0,.4));local=Vector((-.015,0,-.13))
for val,deg,label in [(0,0,'relaxed'),(1,0,'open'),(1,30,'open-plus30'),(1,-30,'open-minus30')]:
 R=Matrix.Rotation(math.radians(deg),4,'Y');f.matrix_world=Matrix.Translation(elbow)@R;w=f.matrix_world@local;o.matrix_world=Matrix.Translation(w)@R;k.value=val;render('qa-paw-'+label+'.png',1024)
print('BUILD_OK',len(o.data.vertices),len(o.data.polygons),list(pivot))
