import bpy,math,os
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
def linear(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
def mat(name,h):
 c=tuple(linear(int(h[i:i+2],16)/255) for i in (0,2,4))+(1,)
 m=bpy.data.materials.new(name);m.diffuse_color=c;m.use_nodes=True;bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=c;bs.inputs['Roughness'].default_value=.86;bs.inputs['Specular IOR Level'].default_value=.2
 return m
# Rounded continuous sewn cup, back pole to front pole; material boundary at inner cup.
N=32;p=Vector((.22,0,.78));center=Vector((-.067,0,.005))
profile=[(.015,-.026),(.028,-.024),(.041,-.019),(.050,-.010),(.055,.002),(.054,.015),(.050,.025),(.043,.032),(.037,.032),(.030,.026),(.016,.019)]
verts=[tuple(center+Vector((0,-.027*.85,0)))];faces=[];mats=[]
for r,y in profile:
 for i in range(N):
  t=2*math.pi*i/N;verts.append(tuple(center+Vector(((r/.055)*.105*math.cos(t)*(1+.09*math.sin(t)),y*.85,(r/.055)*.140*math.sin(t)))))
for i in range(N):faces.append((0,1+i,1+(i+1)%N));mats.append(0)
for j in range(len(profile)-1):
 a=1+j*N;b=a+N
 for i in range(N):
  k=(i+1)%N;faces.append((a+i,b+i,b+k,a+k));mats.append(int(j>=8))
v=len(verts);verts.append(tuple(center+Vector((0,.018*.85,0))))
a=1+(len(profile)-1)*N
for i in range(N):faces.append((a+i,v,a+(i+1)%N));mats.append(1)
verts=[(-x,y,z) for x,y,z in verts]; faces=[tuple(reversed(f)) for f in faces]
mesh=bpy.data.meshes.new('CE right soft fan cup');mesh.from_pydata(verts,[],faces);mesh.update()
o=bpy.data.objects.new('CE_Ear_R',mesh);bpy.context.collection.objects.link(o);o.location=p
for m in (mat('Mist blue 91ACBF','91ACBF'),mat('Warm pink D7A9A3','D7A9A3')):mesh.materials.append(m)
for f,i in zip(mesh.polygons,mats):f.material_index=i;f.use_smooth=True
bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
s=bpy.context.scene;s.render.threads_mode='FIXED';s.render.threads=4;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=160;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.012;s.render.film_transparent=True;s.render.dither_intensity=0
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96)),('Fill',(1.5,2,1.25),48,3,(.90,.96,1)),('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
def render(name,res):
 s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
for f,x,y in [(1,0,0),(10,35,0),(20,-35,0),(30,0,25),(40,0,-25),(50,0,0)]:
 o.rotation_euler=(math.radians(x),-math.radians(y),0);o.keyframe_insert(data_path='rotation_euler',frame=f)
s.frame_start=1;s.frame_end=50;s.frame_set(1)
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;s.render.resolution_x=2048;s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('cloud-elephant-ear-r.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('cloud-elephant-ear-r.glb'),use_selection=True,export_format='GLB',export_animations=False)
for frame,name in [(1,'neutral'),(10,'flip-forward'),(20,'flip-back'),(30,'tilt-plus'),(40,'tilt-minus')]:
 s.frame_set(frame);render('ear-'+name+'.png',2048)
s.frame_set(1)
for deg in (-15,15):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5));render('ear-yaw-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
s.cycles.samples=32
for file in ('cloud-elephant-head.glb',):imp(file)
for frame,name in [(1,'neutral'),(10,'flip-forward'),(20,'flip-back'),(30,'tilt-plus'),(40,'tilt-minus')]:
 s.frame_set(frame);render('qa-ear-'+name+'.png',1024)
print('BUILD_OK',len(o.data.vertices),len(o.data.polygons),list(p))
