import bpy,math,pathlib,json
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view
from collections import Counter
P=pathlib.Path(__file__).parent;O=P/'delivery';O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def rgba(h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)];return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(name,h):
 m=bpy.data.materials.new(name);m.diffuse_color=rgba(h);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=rgba(h);b.inputs['Roughness'].default_value=.86;b.inputs['Specular IOR Level'].default_value=.2;return m
m=mat('Elephant mist blue 91ACBF','91ACBF');gray=mat('QA knee proxy','AAB7C0')
p=Vector((-.10,0,.28));knee=Vector((-.10,0,.16));D=(knee-p).normalized();L=(knee-p).length;U=Vector((-D.z,0,D.x));V=Vector((0,1,0));N=24
# Rounded sturdy elephant plush thigh, full hip and soft taper to knee.
profile=[(-.057,.028,.024),(-.046,.048,.045),(-.034,.063,.055),(-.022,.071,.061),(-.010,.075,.066),(0,.076,.068),(.018,.075,.068),(.036,.071,.064),(.055,.065,.059),(.075,.060,.054),(.095,.054,.049),(.110,.051,.046),(L,.048,.044),(L+.018,.037,.033),(L+.028,.020,.018)]
verts=[tuple(D*-.063)];faces=[]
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
mesh=bpy.data.meshes.new('CE plush thigh rings');mesh.from_pydata(verts,[],faces);mesh.update();mesh.materials.append(m);o=bpy.data.objects.new('CE_Thigh_L',mesh);s.collection.objects.link(o);o.location=p
for f in mesh.polygons:f.use_smooth=True
o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
mesh.calc_loop_triangles();assert len(mesh.loop_triangles)==720
assert all(n==2 for n in Counter(tuple(sorted((f.vertices[i],f.vertices[(i+1)%len(f.vertices)]))) for f in mesh.polygons for i in range(len(f.vertices))).values())
o['artmesh']='CE_Thigh_L';o['parameter']='ParamThighLAngle';o['hip_m']=list(p);o['knee_local_m']=list(knee-p)
bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=str(P/'reference-torso.glb'));torso=next(a for a in bpy.context.selected_objects if a.type=='MESH');torso.name='QA_ONLY actual torso 376';torso.hide_render=True
bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16);proxy=bpy.context.object;proxy.name='QA knee proxy';proxy.scale=(.043,.040,.065);proxy.data.materials.append(gray);proxy.hide_render=True
for f in proxy.data.polygons:f.use_smooth=True
def tree(o):
 deps=bpy.context.evaluated_depsgraph_get();ev=o.evaluated_get(deps);m=ev.to_mesh();m.calc_loop_triangles();v=[ev.matrix_world@v.co for v in m.vertices];t=[tuple(x.vertices) for x in m.loop_triangles];ev.to_mesh_clear();return BVHTree.FromPolygons(v,t,all_triangles=True)
def interval(B,p,d):
 a,*_=B.ray_cast(p+d,-d);b,*_=B.ray_cast(p-d,d)
 if a is None or b is None:return None
 return (b-p).dot(d),(a-p).dot(d)
def overlap(A,B,p,d,u,v,rad=.008):
 out=[]
 for i in range(-4,5):
  for j in range(-4,5):
   if i*i+j*j>16:continue
   q=p+u*i*rad/4+v*j*rad/4;a=interval(A,q,d);b=interval(B,q,d)
   assert a and b,(p,i,j)
   out.append(min(a[1],b[1])-max(a[0],b[0]))
 return min(out),len(out)
bpy.context.view_layer.update();B=tree(torso);rows=[]
def pose(deg):
 rot=Matrix.Rotation(math.radians(deg),3,'Y');o.matrix_world=Matrix.Translation(p)@rot.to_4x4();ek=p+rot@(D*L)
 proxy.location=p+rot@(D*(L+.025));proxy.rotation_euler=(rot@D.to_track_quat('Z','Y').to_matrix()).to_euler();bpy.context.view_layer.update();return rot,ek
for deg in range(-30,31,2):
 rot,ek=pose(deg);T=tree(o);hip,n=overlap(T,B,p,Vector((0,0,1)),Vector((1,0,0)),Vector((0,1,0)))
 kp,n2=overlap(T,tree(proxy),ek,rot@D,rot@U,rot@V)
 assert hip>.025 and kp>.025,(deg,hip,kp)
 rows.append({'angle_y_deg':deg,'hip_overlap_m':hip,'knee_proxy_overlap_m':kp,'rays':[n,n2],'knee_world_m':list(ek)})
pose(0)
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96)),('Fill',(1.5,2,1.25),48,3,(.90,.96,1)),('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=48;s.cycles.use_denoising=False;s.render.dither_intensity=0;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1;s.render.threads_mode='FIXED';s.render.threads=4;s.unit_settings.system='METRIC'
s.render.resolution_x=s.render.resolution_y=2048;s.render.resolution_percentage=100;bpy.context.view_layer.update()
def px(p):
 q=world_to_camera_view(s,cam,p);return [q.x*2048,(1-q.y)*2048]
(O/'geometry.json').write_text(json.dumps({'triangles':720,'vertices':362,'dimensions_m':list(o.dimensions),'hip_m':list(p),'knee_m':list(knee),'hip_px':px(p),'knee_px':px(knee),'poses':rows},indent=2));print('PASS',min(x['hip_overlap_m'] for x in rows),min(x['knee_proxy_overlap_m'] for x in rows),flush=True)
def render(name,res,samples,deg=0):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5));s.render.resolution_x=s.render.resolution_y=res;s.cycles.samples=samples;s.render.filepath=str(O/name);bpy.ops.render.render(write_still=True)
torso.hide_render=False;proxy.hide_render=False
for deg,name in [(0,'qa-neutral.png'),(-30,'qa-minus30.png'),(30,'qa-plus30.png')]:
 pose(deg);render(name,1024,24)
pose(0)
for a in (torso,proxy):bpy.data.objects.remove(a,do_unlink=True)
for f,deg in [(1,0),(10,-30),(20,30),(30,0)]:
 o.rotation_euler=(0,math.radians(deg),0);o.keyframe_insert(data_path='rotation_euler',frame=f)
s.frame_start=1;s.frame_end=30;s.frame_set(1);s.render.resolution_x=s.render.resolution_y=2048;s.cycles.samples=48
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.wm.save_as_mainfile(filepath=str(O/'cloud-elephant-thigh-l.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'cloud-elephant-thigh-l.glb'),use_selection=True,export_format='GLB',export_animations=False)
for f,name in [(1,'front.png'),(10,'minus30.png'),(20,'plus30.png')]:s.frame_set(f);render(name,2048,48)
s.frame_set(1);render('angle-minus15.png',768,32,-15);render('angle-plus15.png',768,32,15)
print('DONE',flush=True)
