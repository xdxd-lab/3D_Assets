import bpy,math,os,json
from mathutils import Vector,Matrix
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
# The authorized shared original left forearm was delivered by Dot#2.
# Reflect its exact geometry and vertex color in world X, recenter around the right elbow.
src=imp('custard-courier-forearm-l.glb');assert len(src)==1
o=src[0];pivot=Vector((.225,0,.4));reflection=Matrix.Diagonal((-1,1,1,1))
o.data.transform(Matrix.Translation(-pivot)@reflection@o.matrix_world)
o.data.flip_normals();o.data.update();o.matrix_world=Matrix.Translation(pivot);o.name='CC_Forearm_R';o.data.name='Courier right forearm (mirrored Dot-2 source)'
assert len(o.data.materials)==1
o.rotation_mode='XYZ'
s=bpy.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=160;s.cycles.adaptive_threshold=.012;s.render.film_transparent=True;s.render.dither_intensity=0
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),115,3.5,(1,.96,.90)),('Fill',(1.5,2,1.25),66,3,(.88,.94,1)),('Rim',(0,-1.7,2.2),72,2.8,(1,.95,.9))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
def render(name,res):
 s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
# Add editable rotation demonstration; source file remains on neutral.
for frame,deg in [(1,0),(10,30),(20,-30),(30,0)]:
 o.rotation_euler.y=math.radians(deg);o.keyframe_insert(data_path='rotation_euler',frame=frame)
s.frame_start=1;s.frame_end=30;s.frame_set(1);bpy.context.view_layer.update()
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;s.render.resolution_x=2048;s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('custard-courier-forearm-r.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('custard-courier-forearm-r.glb'),use_selection=True,export_format='GLB',export_animations=False)
for frame,name in [(1,'neutral'),(10,'plus30'),(20,'minus30')]:
 s.frame_set(frame);render('forearm-'+name+'.png',2048)
s.frame_set(1)
for deg in (-15,15):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5));render('forearm-yaw-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
upper=imp('custard-courier-upper-arm-r.glb');imp('custard-courier-upper-arm-l.glb');imp('custard-courier-forearm-l.glb');imp('custard-courier-torso.glb')
# hand proxy only; upcoming actual hand work has not yet been delivered.
bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16)
hand=bpy.context.object;hand.name='QA_WristGreyProxy';hand.scale=(.035,.038,.042)
ma=bpy.data.materials.new('QA neutral grey');ma.diffuse_color=(.39,.39,.39,1);hand.data.materials.append(ma)
for p in hand.data.polygons:p.use_smooth=True
for frame,name in [(1,'neutral'),(10,'plus30'),(20,'minus30')]:
 s.frame_set(frame);hand.location=o.matrix_world@Vector((.015,0,-.13));render('qa-arm-'+name+'.png',1024)
print('BUILD_OK',len(o.data.vertices),len(o.data.polygons),list(o.location))
