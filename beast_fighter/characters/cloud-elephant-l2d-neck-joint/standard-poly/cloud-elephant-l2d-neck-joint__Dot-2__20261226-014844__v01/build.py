import bpy,math,json,pathlib
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view
from collections import Counter
P=pathlib.Path(__file__).parent
O=P/'delivery'; O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def rgb(h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
m=bpy.data.materials.new('Mist blue 91ACBF');m.diffuse_color=rgb('91ACBF');m.use_nodes=True
bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=rgb('91ACBF');bs.inputs['Roughness'].default_value=.86;bs.inputs['Specular IOR Level'].default_value=.20
# Hidden collar under both volumes: narrow waist, rounded ends, neutral seam at Z .65.
root=Vector((0,0,.65));N=24;R=12
profile=[(-.069,.035,.035),(-.061,.063,.057),(-.050,.089,.075),(-.037,.107,.090),(-.024,.114,.095),(-.011,.111,.098),(.002,.109,.100),(.016,.110,.101),(.030,.110,.099),(.044,.102,.091),(.056,.083,.078),(.065,.048,.045)]
verts=[];faces=[]
for z,rx,ry in profile:
 for n in range(N):
  a=2*math.pi*n/N;verts.append((rx*1.06*math.cos(a),ry*1.04*math.sin(a),z))
for i in range(R-1):
 for n in range(N):
  q=(n+1)%N;faces.append((i*N+n,i*N+q,(i+1)*N+q,(i+1)*N+n))
bot=len(verts);verts.append((0,0,-.073));top=len(verts);verts.append((0,0,.070))
for n in range(N):
 q=(n+1)%N;faces.extend([(bot,q,n),(top,(R-1)*N+n,(R-1)*N+q)])
mesh=bpy.data.meshes.new('CE_Neck_QuadRings');mesh.from_pydata(verts,[],faces);mesh.update();mesh.materials.append(m)
o=bpy.data.objects.new('CE_Neck_Joint',mesh);s.collection.objects.link(o);o.location=root
for p in mesh.polygons:p.use_smooth=True
o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
mesh.calc_loop_triangles();assert len(mesh.loop_triangles)==576
assert all(n==2 for n in Counter(tuple(sorted((p.vertices[i],p.vertices[(i+1)%len(p.vertices)]))) for p in mesh.polygons for i in range(len(p.vertices))).values())
o.shape_key_add(name='Basis')
params=[('TurnLeft','Z',15),('TurnRight','Z',-15),('TiltLeft','Y',10),('TiltRight','Y',-10)]
for name,ax,deg in params:
 k=o.shape_key_add(name=name);rot=Matrix.Rotation(math.radians(deg),3,ax)
 for i,v in enumerate(verts):
  p=Vector(v);w=max(0,min(1,(p.z+.04)/.09));w=w*w*(3-2*w)
  k.data[i].co=p.lerp(rot@p,w)
o['pivot_m']=list(root);o['live2d_artmesh']='CE_Neck_Joint';o['parameters']='ParamAngleX ±15, ParamAngleZ ±10; morph preview only';o['hidden_overlap_m']=.025
def load_ref(fn):
 bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=str(P/fn))
 a=next(a for a in bpy.context.selected_objects if a.type=='MESH');a.name='QA_ONLY '+fn;a.hide_render=True
 return a
head=load_ref('reference-head.glb');torso=load_ref('reference-torso.glb');bpy.context.view_layer.update()
hmat=head.matrix_world.copy();tmat=torso.matrix_world.copy()
def tree(a):return BVHTree.FromObject(a,bpy.context.evaluated_depsgraph_get())
def inside(a,b,p,d):
 inv=a.matrix_world.inverted();p=inv@p;d=(inv.to_3x3()@Vector(d)).normalized();n=0
 while n<20:
  hit,*_=b.ray_cast(p,d)
  if hit is None:break
  p=hit+d*1e-6;n+=1
 return n%2==1
def set_pose(yaw,tilt):
 for name,ax,deg in params:
  o.data.shape_keys.key_blocks[name].value=max(0,min(1,(yaw if ax=='Z' else tilt)/deg))
 head.matrix_world=Matrix.Translation(root)@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'Y')@Matrix.Translation(-root)@hmat
 bpy.context.view_layer.update()
stats=[];tb=tree(torso)
for yaw in range(-15,16,5):
 for tilt in range(-10,11,5):
  set_pose(yaw,tilt);hb=tree(head);ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh();pts=[ev.matrix_world@v.co for v in me.vertices];ev.to_mesh_clear()
  # verify both volume interfaces by independent odd-even rays and axial cross-sections.
  counts=[]
  for a,b in [(head,hb),(torso,tb)]:
   c=sum(inside(a,b,p,(.831,.371,.191)) for p in pts);d=sum(inside(a,b,p,(-.261,1,.311)) for p in pts);assert c==d and c>20,(yaw,tilt,c,d);counts.append(c)
  # central strip spanning both parts must remain covered by head, neck or torso; check actual union via front rays.
  nb=tree(o);samples=0;misses=0
  for ix in range(-6,7):
   for iz in range(21):
    pos=Vector((ix*.01,1,.55+iz*.009))
    hits=[]
    for a,b in [(head,hb),(torso,tb),(o,nb)]:
     inv=a.matrix_world.inverted();hit,*_=b.ray_cast(inv@pos,inv.to_3x3()@Vector((0,-1,0)));hits.append(hit is not None)
    samples+=1;misses+=not any(hits)
  assert misses==0,(yaw,tilt,misses)
  stats.append({'yaw_deg':yaw,'tilt_deg':tilt,'neck_vertices_inside_head':counts[0],'neck_vertices_inside_torso':counts[1],'union_front_samples':samples,'misses':misses})
set_pose(0,0)
def aim(a,t):a.rotation_euler=(Vector(t)-a.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Shared orthographic');cam=bpy.data.objects.new('Camera_CommonFront',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
def light(name,loc,power,size,col):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=col;a=bpy.data.objects.new(name,d);s.collection.objects.link(a);a.location=loc;aim(a,(0,0,.75))
light('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96));light('Fill',(1.5,2,1.25),48,3,(.90,.96,1));light('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))
s.world=bpy.data.worlds.new('Ambient');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
s.render.dither_intensity=0;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=160;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.012;s.cycles.use_denoising=False;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.film_transparent=True
s.render.resolution_x=s.render.resolution_y=2048;s.render.resolution_percentage=100;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1;s.render.threads_mode='FIXED';s.render.threads=4;s.unit_settings.system='METRIC'
bpy.context.view_layer.update();q=world_to_camera_view(s,cam,root)
(O/'validation-geometry.json').write_text(json.dumps({'triangles':576,'vertices':len(verts),'dimensions_m':list(o.dimensions),'pivot_m':list(root),'pivot_px_top_left':[q.x*2048,(1-q.y)*2048],'poses':stats,'reference_commits':{'head':'e688fbf1a9fd2db9505c8467702dd24b69605581dd9101a0fd0f553dce5c3d8f','torso':'f797397b6b60fba80e1bc05a3f85727fea93e400ebc1f61ad34b3e92676d569d'}},indent=2))
print('VALIDATION',len(stats),min(x['neck_vertices_inside_head'] for x in stats),min(x['neck_vertices_inside_torso'] for x in stats),flush=True)
# Keep references out of distributable blend (QA renders occur before removing).
def render(name,angle=0,pct=100,samples=64):
 a=math.radians(angle);cam.location=(3*math.sin(a),3*math.cos(a),.5);aim(cam,(0,0,.5));s.render.resolution_percentage=pct;s.cycles.samples=samples;s.render.filepath=str(O/name);bpy.ops.render.render(write_still=True)
for a in [head,torso]:a.hide_render=False
for yaw,tilt,name in [(0,0,'qa-neutral.png'),(-15,-10,'qa-left.png'),(15,10,'qa-right.png')]:
 set_pose(yaw,tilt);render(name,yaw,50,24)
set_pose(0,0)
for a in [head,torso]:bpy.data.objects.remove(a,do_unlink=True)
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
cam.location=(0,3,.5);aim(cam,(0,0,.5));s.render.resolution_percentage=100;s.cycles.samples=160
bpy.ops.wm.save_as_mainfile(filepath=str(O/'cloud-elephant-neck.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'cloud-elephant-neck.glb'),export_format='GLB',use_selection=True,export_animations=False)
render('front.png',0,100,160);render('angle-minus15.png',-15,50,64);render('angle-plus15.png',15,50,64)
print('DONE',flush=True)
