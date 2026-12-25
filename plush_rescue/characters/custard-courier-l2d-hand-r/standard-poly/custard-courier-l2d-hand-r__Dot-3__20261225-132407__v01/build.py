import bpy,math,os
from mathutils import Vector,Matrix
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
src=imp('custard-courier-paw-l.glb');assert len(src)==1
o=src[0];pivot=Vector((.24,0,.27));S=Matrix.Diagonal((-1,1,1,1))
o.data.transform(Matrix.Translation(-pivot)@S@o.matrix_world,shape_keys=True);o.data.flip_normals();o.data.update();o.matrix_world=Matrix.Translation(pivot);o.name='CC_Paw_R';o.data.name='Courier right paw'
assert len(o.data.materials)==1 and o.data.shape_keys and 'Open' in o.data.shape_keys.key_blocks
k=o.data.shape_keys.key_blocks['Open'];k.value=0
s=bpy.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=160;s.cycles.adaptive_threshold=.012;s.render.film_transparent=True;s.render.dither_intensity=0
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),115,3.5,(1,.96,.90)),('Fill',(1.5,2,1.25),66,3,(.88,.94,1)),('Rim',(0,-1.7,2.2),72,2.8,(1,.95,.9))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
def render(name,res):
 s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;s.render.resolution_x=2048;s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('custard-courier-paw-r.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('custard-courier-paw-r.glb'),use_selection=True,export_format='GLB',export_morph=True)
for val,name in [(0,'relaxed'),(1,'open')]:
 k.value=val;render('paw-'+name+'.png',2048)
k.value=0
for deg in (-15,15):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5));render('paw-yaw-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
f=imp('custard-courier-forearm-r.glb')[0];imp('custard-courier-upper-arm-r.glb');imp('custard-courier-upper-arm-l.glb');imp('custard-courier-forearm-l.glb');imp('custard-courier-torso.glb');left=imp('custard-courier-paw-l.glb')[0]
elbow=Vector((.225,0,.4));local=Vector((.015,0,-.13))
for val,deg,label in [(0,0,'relaxed'),(1,0,'open'),(1,30,'open-plus30'),(1,-30,'open-minus30')]:
 R=Matrix.Rotation(math.radians(deg),4,'Y');f.matrix_world=Matrix.Translation(elbow)@R;w=f.matrix_world@local;o.matrix_world=Matrix.Translation(w)@R;k.value=val;left.data.shape_keys.key_blocks['Open'].value=val;render('qa-paw-'+label+'.png',1024)
print('BUILD_OK',len(o.data.vertices),len(o.data.polygons),list(pivot))
