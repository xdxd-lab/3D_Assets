import bpy,math,os
from mathutils import Vector,Matrix
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
p=Vector((.245,0,.40));el=Vector((.26,0,.27));D=(el-p).normalized();L=(el-p).length;U=Vector((-D.z,0,D.x));V=Vector((0,1,0))
N=24
# broad rounded shoulder and narrow plush elbow. Values along the longitudinal axis.
profile=[(-.034,.018,.017),(-.030,.031,.027),(-.022,.042,.035),(-.012,.048,.041),(0,.050,.043),(.015,.052,.044),(.030,.051,.043),(.045,.049,.042),(.060,.047,.041),(.075,.045,.039),(.090,.043,.038),(.110,.040,.036),(L,.039,.035),(L+.017,.030,.027),(L+.028,.017,.016)]
verts=[tuple(D*-.038)];faces=[]
for a,rx,ry in profile:
 for i in range(N):
  t=2*math.pi*i/N;verts.append(tuple(D*a+U*(rx*math.cos(t))+V*(ry*math.sin(t))))
for i in range(N):faces.append((0,1+i,1+(i+1)%N))
for j in range(len(profile)-1):
 a=1+j*N;b=a+N
 for i in range(N):
  k=(i+1)%N;faces.append((a+i,b+i,b+k,a+k))
v=len(verts);verts.append(tuple(D*(L+.032)));a=1+(len(profile)-1)*N
for i in range(N):faces.append((a+i,v,a+(i+1)%N))
m=bpy.data.meshes.new('CE plush forearm rings');m.from_pydata(verts,[],faces);m.update();o=bpy.data.objects.new('CE_Forearm_R',m);bpy.context.collection.objects.link(o);o.location=p
def lin(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
mat=bpy.data.materials.new('Mist blue 91ACBF');mat.diffuse_color=tuple(lin(int('91ACBF'[i:i+2],16)/255) for i in (0,2,4))+(1,);mat.use_nodes=True;bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=mat.diffuse_color;bs.inputs['Roughness'].default_value=.86;bs.inputs['Specular IOR Level'].default_value=.2;m.materials.append(mat)
for f in m.polygons:f.use_smooth=True
bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
s=bpy.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=160;s.cycles.adaptive_threshold=.012;s.render.film_transparent=True;s.render.dither_intensity=0
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96)),('Fill',(1.5,2,1.25),48,3,(.90,.96,1)),('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
def render(name,res):
 s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
for frame,deg in [(1,0),(10,30),(20,-30),(30,0)]:
 o.rotation_euler.y=math.radians(deg);o.keyframe_insert(data_path='rotation_euler',frame=frame)
s.frame_start=1;s.frame_end=30;s.frame_set(1)
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;s.render.resolution_x=2048;s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('cloud-elephant-forearm-r.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('cloud-elephant-forearm-r.glb'),use_selection=True,export_format='GLB',export_animations=False)
for frame,name in [(1,'neutral'),(10,'plus30'),(20,'minus30')]:
 s.frame_set(frame);render('forearm-'+name+'.png',2048)
s.frame_set(1)
for deg in (-15,15):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5));render('forearm-yaw-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
from pathlib import Path
for f in sorted(Path('.').glob('cloud-elephant-*.glb')):
 if f.name in ('cloud-elephant-upper-arm-r.glb','cloud-elephant-torso.glb'):imp(str(f))
bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16);proxy=bpy.context.object;proxy.name='QA wrist proxy';proxy.scale=(.039,.038,.052);proxy.data.materials.append(bpy.data.materials.new('QA neutral grey'))
for face in proxy.data.polygons:face.use_smooth=True
for frame,name in [(1,'neutral'),(10,'plus30'),(20,'minus30')]:
 s.frame_set(frame);proxy.location=o.matrix_world@(D*(L+.020));proxy.rotation_euler=(Matrix.Rotation(o.rotation_euler.y,3,'Y')@D.to_track_quat('Z','Y').to_matrix()).to_euler();render('qa-forearm-'+name+'.png',1024)
print('BUILD_OK',len(m.vertices),len(m.polygons),list(p))
