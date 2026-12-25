import bpy,math,os
from mathutils import Vector,Matrix
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
o=imp('cloud-elephant-foot-l.glb')[0];p=Vector((.10,0,.05));S=Matrix.Diagonal((-1,1,1,1))
o.data.transform(Matrix.Translation(-p)@S@o.matrix_world);o.data.flip_normals();o.data.update();o.matrix_world=Matrix.Translation(p);o.name='CE_Foot_R';o.data.name='Cloud elephant right foot'
s=bpy.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=160;s.cycles.adaptive_threshold=.012;s.render.film_transparent=True;s.render.dither_intensity=0
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96)),('Fill',(1.5,2,1.25),48,3,(.90,.96,1)),('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
def render(name,res):
 s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
o.rotation_mode='XYZ'
for frame,deg in [(1,0),(10,30),(20,-30),(30,0)]:
 o.rotation_euler.x=math.radians(deg);o.keyframe_insert(data_path='rotation_euler',frame=frame)
s.frame_start=1;s.frame_end=30;s.frame_set(1)
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;s.render.resolution_x=2048;s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('cloud-elephant-foot-r.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('cloud-elephant-foot-r.glb'),use_selection=True,export_format='GLB',export_animations=False)
for frame,name in [(1,'neutral'),(10,'plus30'),(20,'minus30')]:
 s.frame_set(frame);render('foot-'+name+'.png',2048)
s.frame_set(1)
for deg in (-15,15):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5));render('foot-yaw-'+str(deg)+'.png',768)

# Real reference assembly only after saving/exporting single part.
from pathlib import Path
for f in sorted(Path('.').glob('cloud-elephant-*.glb')):
 if f.name != 'cloud-elephant-foot-r.glb':imp(str(f))
meshes=[x for x in s.objects if x.type=='MESH']; tri=0
for obj in meshes:
 obj.data.calc_loop_triangles();tri+=len(obj.data.loop_triangles)
print('ASSEMBLY_COUNT',len(meshes),tri);assert len(meshes)==26
for deg in (0,30,-30,90,180):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5))
 s.frame_set(1);render('qa-foot-assembly-'+str(deg)+'.png',1024)
cam.location=(1.5,2.598076,.5);aim(cam,(0,0,.5))
for frame,name in [(10,'plus30'),(20,'minus30')]:
 s.frame_set(frame);render('qa-foot-'+name+'.png',1024)
print('BUILD_OK',len(o.data.vertices),len(o.data.polygons),list(p))
