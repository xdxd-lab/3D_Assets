import bpy,math,os
from mathutils import Vector,Matrix
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
p=Vector((.19,0,.57));el=Vector((.235,0,.40));D=(el-p).normalized();L=(el-p).length;U=Vector((D.z,0,-D.x));V=Vector((0,1,0))
N=24
# broad rounded shoulder and narrow plush elbow. Values along the longitudinal axis.
profile=[(-.054,.026,.022),(-.045,.047,.037),(-.032,.067,.048),(-.016,.076,.057),(0,.078,.059),(.020,.073,.057),(.040,.065,.054),(.060,.060,.051),(.080,.056,.049),(.105,.052,.046),(.130,.049,.043),(.155,.047,.041),(L,.046,.040),(L+.018,.035,.031),(L+.029,.020,.018)]
verts=[tuple(D*-.059)];faces=[]
for a,rx,ry in profile:
 for i in range(N):
  t=2*math.pi*i/N;verts.append(tuple(D*a+U*(rx*math.cos(t))+V*(ry*math.sin(t))))
for i in range(N):faces.append((0,1+i,1+(i+1)%N))
for j in range(len(profile)-1):
 a=1+j*N;b=a+N
 for i in range(N):
  k=(i+1)%N;faces.append((a+i,b+i,b+k,a+k))
v=len(verts);verts.append(tuple(D*(L+.033)));a=1+(len(profile)-1)*N
for i in range(N):faces.append((a+i,v,a+(i+1)%N))
m=bpy.data.meshes.new('AB plush arm rings');m.from_pydata(verts,[],faces);m.update();o=bpy.data.objects.new('AB_UpperArm_R',m);bpy.context.collection.objects.link(o);o.location=p
def lin(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
mat=bpy.data.materials.new('Snow white EEECE5');mat.diffuse_color=tuple(lin(int('EEECE5'[i:i+2],16)/255) for i in (0,2,4))+(1,);mat.use_nodes=True;bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=mat.diffuse_color;bs.inputs['Roughness'].default_value=.86;bs.inputs['Specular IOR Level'].default_value=.2;m.materials.append(mat)
for f in m.polygons:f.use_smooth=True
bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
s=bpy.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=48;s.cycles.adaptive_threshold=.012;s.render.film_transparent=True;s.render.dither_intensity=0;s.render.threads_mode="FIXED";s.render.threads=4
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
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('delivery/aurora-bear-upper-arm-r.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('delivery/aurora-bear-upper-arm-r.glb'),use_selection=True,export_format='GLB',export_animations=False)
for frame,name in [(1,'neutral'),(10,'minus30'),(20,'plus30')]:
 s.frame_set(frame);render('arm-'+name+'.png',2048)
s.frame_set(1)
for deg in (-15,15):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5));render('arm-yaw-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
from pathlib import Path
for f in sorted(Path('.').glob('aurora-bear-*.glb')):
 imp(str(f))
bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16);proxy=bpy.context.object;proxy.name='QA elbow proxy';proxy.scale=(.044,.044,.060);proxy.data.materials.append(bpy.data.materials.new('QA neutral grey'))
for face in proxy.data.polygons:face.use_smooth=True
for frame,name in [(1,'neutral'),(10,'minus30'),(20,'plus30')]:
 s.frame_set(frame);proxy.location=o.matrix_world@(D*(L+.025));proxy.rotation_euler=(Matrix.Rotation(o.rotation_euler.y,3,'Y')@D.to_track_quat('Z','Y').to_matrix()).to_euler();render('qa-arm-'+name+'.png',1024)
print('BUILD_OK',len(m.vertices),len(m.polygons),list(p))

