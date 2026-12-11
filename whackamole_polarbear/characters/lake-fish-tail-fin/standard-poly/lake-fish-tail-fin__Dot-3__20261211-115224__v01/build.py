import bpy,bmesh,math,os
from mathutils import Vector
from math import pi,cos,sin
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
AS=bpy.data.collections.new('ASSET | ice lake fish caudal fan');s.collection.children.link(AS)
ST=bpy.data.collections.new('STUDIO | excluded');s.collection.children.link(ST)
def mat(name,c,r=.45):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;return m
teal=mat('01 | Lake glass teal',(.032,.181,.212))
ridge=mat('02 | Cool fin rays',(.076,.290,.314),.48)
rim=mat('03 | Frost blue band',(.15,.398,.417),.47)
seat=mat('04 | Peduncle seat',(.039,.107,.125),.62)
bg=mat('Stage | deep lake blue',(.039,.068,.105),.75)
N=25;M=9
V=[];F=[];MI=[]
for side in (1,-1):
 for j in range(M):
  t=j/(M-1)
  w=.019+.077*t**1.21
  for i in range(N):
   u=(i-12)/12
   rib=(.5+.5*cos(6*pi*u))**3
   scallop=.0038*cos(6*pi*u)*t**7
   x=w*u
   y=t*(.145+.018*(1-u*u))+scallop
   z=.013*t+.085*t**1.15*(1-.48*u*u)+.48*scallop
   dz=(.013*(1-t)+.003)*(1-.53*abs(u)**3)
   dz+=.0019*rib*sin(pi*t)**.63
   V.append((x,y,z+side*dz))
def f(v,m):F.append(v);MI.append(m)
S=N*M
for j in range(M-1):
 for i in range(N-1):
  a=j*N+i;b=a+1;c=b+N;d=a+N;u=(i+.5-12)/12
  is_ray=.5+.5*cos(6*pi*u)>.62
  mi=3 if j==0 else 2 if j==M-2 else 1 if is_ray else 0
  f((a,b,c,d),mi);f((a+S,d+S,c+S,b+S),mi)
rimidx=list(range(N))+[j*N+N-1 for j in range(1,M)]+list(range(S-2,(M-1)*N-1,-1))+[j*N for j in range(M-2,0,-1)]
for t,a in enumerate(rimidx):
 b=rimidx[(t+1)%len(rimidx)];f((b,a,a+S,b+S),3 if a//N==b//N==0 else 2)
me=bpy.data.meshes.new('Closed fan with raised radial ribs');me.from_pydata(V,[],F);me.update()
for m in (teal,ridge,rim,seat):me.materials.append(m)
for i,(p,m) in enumerate(zip(me.polygons,MI)):p.material_index=m;p.use_smooth=i<2*(M-1)*(N-1)
bm=bmesh.new();bm.from_mesh(me)
if bm.calc_volume(signed=True)<0:bmesh.ops.reverse_faces(bm,faces=list(bm.faces))
bm.to_mesh(me);bm.free()
o=bpy.data.objects.new('LAKE_FISH_CAUDAL_FAN',me);AS.objects.link(o)
o['mount']='Origin and planar peduncle at Y=0, +Y back along fish, Z up, X across fan.'
o['scope']='Single fish caudal fin, no fish body, rig or game integration.'
def stage(o):
 for c in list(o.users_collection):c.objects.unlink(o)
 ST.objects.link(o)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.02));pl=bpy.context.object;stage(pl);pl.data.materials.append(bg)
def point(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,loc,w,size,col):
 d=bpy.data.lights.new(n,'AREA');d.energy=w;d.size=size;d.color=col;ob=bpy.data.objects.new(n,d);ST.objects.link(ob);ob.location=loc;point(ob,(0,.07,.04))
light('Key | overcast',(-.16,.27,.32),5.7,.25,(.78,.94,1))
light('Shoulder fill',(.22,-.11,.23),4.7,.24,(1,.94,.78))
light('Rim ice',(-.12,-.13,.15),3,.17,(.61,.83,1))
def cam(n,loc,t,k):
 d=bpy.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=k;ob=bpy.data.objects.new(n,d);ST.objects.link(ob);ob.location=loc;point(ob,t);return ob
fr=cam('Rear | fan silhouette',(0,.55,.041),(0,.075,.041),.244)
ob=cam('Oblique | mounts and rays',(.25,.36,.28),(0,.073,.035),.262)
ft=cam('Front | peduncle mating face',(-.04,-.49,.19),(0,.065,.031),.248)
s.camera=ob;s.render.engine='CYCLES';s.cycles.samples=38;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Muted lake');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.26;s.view_settings.view_transform='AgX';s.view_settings.exposure=-.48
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
for screen in bpy.data.screens:
 for ar in screen.areas:
  if ar.type=='VIEW_3D':
   q=ar.spaces.active.region_3d;q.view_rotation=ob.rotation_euler.to_quaternion();q.view_location=Vector((0,.07,.035));q.view_distance=.27
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lake-fish-tail-fin.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('lake-fish-tail-fin.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,n in [(fr,'rear'),(ob,'oblique'),(ft,'front')]:
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+n+'.png');bpy.ops.render.render(write_still=True)
