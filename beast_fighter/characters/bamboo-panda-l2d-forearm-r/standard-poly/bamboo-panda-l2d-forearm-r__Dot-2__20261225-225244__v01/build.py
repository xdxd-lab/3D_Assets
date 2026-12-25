import bpy,math,os
from mathutils import Vector,Matrix
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
left=imp('forearm-l.glb')[0]
p=Vector((.245,0,.40));el=Vector((.26,0,.27));D=(el-p).normalized();L=(el-p).length;U=Vector((D.z,0,-D.x));V=Vector((0,1,0))
verts=[tuple(Vector((-q.x,q.y,q.z))-p) for q in [left.matrix_world@v.co for v in left.data.vertices]]
faces=[tuple(reversed(f.vertices)) for f in left.data.polygons]
m=bpy.data.meshes.new('BP plush forearm mirror');m.from_pydata(verts,[],faces);m.update()
o=bpy.data.objects.new('BP_Forearm_R',m);bpy.context.collection.objects.link(o);o.location=p;m.materials.append(left.data.materials[0])
for f in m.polygons:f.use_smooth=True
normals=[]
for f in left.data.polygons:
 for n in reversed(f.loop_indices):
  q=left.data.corner_normals[n].vector
  normals.append((-q.x,q.y,q.z))
m.normals_split_custom_set(normals)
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
for frame,deg in [(1,0),(10,-30),(20,30),(30,0)]:
 o.rotation_euler.y=math.radians(deg);o.keyframe_insert(data_path='rotation_euler',frame=frame)
s.frame_start=1;s.frame_end=30;s.frame_set(1)
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;s.render.resolution_x=2048;s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('delivery/bamboo-panda-forearm-r.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('delivery/bamboo-panda-forearm-r.glb'),use_selection=True,export_format='GLB',export_animations=False)
for frame,name in [(1,'neutral'),(10,'minus30'),(20,'plus30')]:
 s.frame_set(frame);render('forearm-'+name+'.png',2048)
s.frame_set(1)
for deg in (-15,15):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5));render('forearm-yaw-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
from pathlib import Path
for f in sorted(Path('.').glob('*.glb')):
 imp(str(f))
bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16);proxy=bpy.context.object;proxy.name='QA wrist proxy';proxy.scale=(.039,.038,.052);proxy.data.materials.append(bpy.data.materials.new('QA neutral grey'))
for face in proxy.data.polygons:face.use_smooth=True
for frame,name in [(1,'neutral'),(10,'minus30'),(20,'plus30')]:
 s.frame_set(frame);proxy.location=o.matrix_world@(D*(L+.020));proxy.rotation_euler=(Matrix.Rotation(o.rotation_euler.y,3,'Y')@D.to_track_quat('Z','Y').to_matrix()).to_euler();render('qa-forearm-'+name+'.png',1024)
print('BUILD_OK',len(m.vertices),len(m.polygons),list(p))

