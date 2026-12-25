import bpy,math,pathlib,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
from bpy_extras.object_utils import world_to_camera_view
from collections import Counter
P=pathlib.Path(__file__).parent;O=P/'delivery';O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def rgba(h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(name,h):
 m=bpy.data.materials.new(name);m.diffuse_color=rgba(h);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=rgba(h);b.inputs['Roughness'].default_value=.86;b.inputs['Specular IOR Level'].default_value=.2;return m
# Reflect #329's fixed cup profile across character X; reverse winding so normals remain outward.
N=32;root=Vector((.18,0,.87));center=Vector((.025,0,.038))
profile=[(.015,-.026),(.028,-.024),(.041,-.019),(.050,-.010),(.055,.002),(.054,.015),(.050,.025),(.043,.032),(.037,.032),(.030,.026),(.016,.019)]
verts=[tuple(center+Vector((0,-.027,0)))];faces=[];mats=[]
for r,y in profile:
 for i in range(N):
  t=2*math.pi*i/N;verts.append(tuple(center+Vector((-r*math.cos(t),y,r*math.sin(t)))))
for i in range(N):faces.append((0,1+(i+1)%N,1+i));mats.append(0)
for j in range(len(profile)-1):
 a=1+j*N;b=a+N
 for i in range(N):
  k=(i+1)%N;faces.append((a+k,b+k,b+i,a+i));mats.append(int(j>=8))
v=len(verts);verts.append(tuple(center+Vector((0,.018,0))))
a=1+(len(profile)-1)*N
for i in range(N):faces.append((a+(i+1)%N,v,a+i));mats.append(1)
mesh=bpy.data.meshes.new('AB right aurora cup');mesh.from_pydata(verts,[],faces);mesh.update()
o=bpy.data.objects.new('AB_Ear_R',mesh);s.collection.objects.link(o);o.location=root
for m in (mat('Snow white EEECE5','EEECE5'),mat('Glacier inner B7CDD8','B7CDD8')):mesh.materials.append(m)
for q,i in zip(mesh.polygons,mats):q.material_index=i;q.use_smooth=True
o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
mesh.calc_loop_triangles();assert len(mesh.loop_triangles)==704 and len(verts)==354;assert all(v==2 for v in Counter(tuple(sorted((f.vertices[i],f.vertices[(i+1)%len(f.vertices)]))) for f in mesh.polygons for i in range(len(f.vertices))).values())
o['live2d_artmesh']='AB_Ear_R';o['pivot_m']=list(root);o['parameters']='ParamEarRFlip, ParamEarRTilt'
def imp(fn):
 bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=str(P/fn));a=next(a for a in bpy.context.selected_objects if a.type=='MESH');a.name='QA_ONLY '+fn;a.hide_render=True;return a
head=imp('reference-head.glb');left=imp('reference-ear-l.glb');bpy.context.view_layer.update()
L=[left.matrix_world@v.co for v in left.data.vertices];R=[o.matrix_world@v.co for v in mesh.vertices]
def nearest(A,B):
 kd=KDTree(len(B))
 for i,p in enumerate(B):kd.insert(p,i)
 kd.balance();return max(kd.find(p)[2] for p in A)
mirror=lambda p:Vector((-p.x,p.y,p.z))
err=max(nearest([mirror(p) for p in L],R),nearest(R,[mirror(p) for p in L]));assert err<1e-6,err
lb=left.matrix_world.copy();hb=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
def inside(p,d):
 inv=head.matrix_world.inverted();p=inv@p;d=(inv.to_3x3()@Vector(d)).normalized();n=0
 for k in range(20):
  h,*_=hb.ray_cast(p,d)
  if h is None:break
  p=h+d*1e-6;n+=1
 return n%2==1
stats=[]
for x in (-35,-17.5,0,17.5,35):
 for y in (-25,-12.5,0,12.5,25):
  o.rotation_euler=(math.radians(x),math.radians(y),0);bpy.context.view_layer.update()
  pts=[o.matrix_world@v.co for v in mesh.vertices];c=sum(inside(p,(.831,.371,.191)) for p in pts);d=sum(inside(p,(-.261,1,.311)) for p in pts)
  assert c==d and c>0,(x,y,c,d)
  assert all(abs(left.matrix_world[i][j]-lb[i][j])<1e-8 for i in range(4) for j in range(4))
  assert (o.matrix_world.translation-root).length<1e-7
  stats.append({'flip_x_deg':x,'tilt_y_deg':y,'vertices_in_actual_head':c,'left_transform_max_err':0.0})
o.rotation_euler=(0,0,0);bpy.context.view_layer.update()
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96)),('Fill',(1.5,2,1.25),48,3,(.90,.96,1)),('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=64;s.cycles.use_denoising=False;s.render.dither_intensity=0;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1;s.render.threads_mode='FIXED';s.render.threads=4;s.unit_settings.system='METRIC'
s.render.resolution_x=s.render.resolution_y=2048;s.render.resolution_percentage=100;bpy.context.view_layer.update()
q=world_to_camera_view(s,cam,root)
(O/'validation-geometry.json').write_text(json.dumps({'vertices':354,'triangles':704,'materials':2,'dimensions_m':list(o.dimensions),'pivot_m':list(root),'pivot_px_top_left':[q.x*2048,(1-q.y)*2048],'mirror_bidirectional_error_m':err,'poses':stats},indent=2))
print('VALIDATION',err,min(k['vertices_in_actual_head'] for k in stats),flush=True)
def render(name,res,samples,deg=0):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5));s.render.resolution_x=s.render.resolution_y=res;s.cycles.samples=samples;s.render.filepath=str(O/name);bpy.ops.render.render(write_still=True)
for f,x,y in [(1,0,0),(10,35,0),(20,-35,0),(30,0,-25),(40,0,25),(50,0,0)]:
 o.rotation_euler=(math.radians(x),math.radians(y),0);o.keyframe_insert(data_path='rotation_euler',frame=f)
s.frame_start=1;s.frame_end=50;s.frame_set(1)
head.hide_render=False;left.hide_render=False
for f,n in [(1,'neutral'),(10,'flip-forward'),(20,'flip-back'),(30,'tilt-out'),(40,'tilt-in')]:
 s.frame_set(f);render('qa-'+n+'.png',1024,24)
s.frame_set(1)
for a in (head,left):bpy.data.objects.remove(a,do_unlink=True)
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;s.render.resolution_x=s.render.resolution_y=2048;s.cycles.samples=64;bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=str(O/'aurora-bear-ear-r.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'aurora-bear-ear-r.glb'),use_selection=True,export_format='GLB',export_animations=False)
for frame,name in [(1,'neutral'),(10,'flip-forward'),(20,'flip-back'),(30,'tilt-out'),(40,'tilt-in')]:
 s.frame_set(frame);render('ear-'+name+'.png',2048,48)
s.frame_set(1)
for deg in (-15,15):render('ear-yaw-'+str(deg)+'.png',768,32,deg)
print('DONE',flush=True)
