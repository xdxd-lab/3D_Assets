import bpy,math,os
from mathutils import Vector
from math import pi,cos,sin,sqrt,exp
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
A=bpy.data.collections.new('ASSET | lower chin insert');s.collection.children.link(A)
S=bpy.data.collections.new('STUDIO | excluded from GLB');s.collection.children.link(S)
def mat(name,col,rough):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;return m
frost=mat('01 | Warm snow fur',(.76,.81,.84),.79)
frost2=mat('02 | Cool shadow fleece',(.57,.66,.73),.84)
skin=mat('03 | Inner pale facing',(.33,.44,.53),.82)
bg=mat('Stage | lake slate',(.072,.148,.221),.68)
R=.180
def face_y(x,z):return R-sqrt(R*R-x*x-z*z)
def outline(t):
 u=cos(t);v=sin(t)
 x=.091*u*(1+.11*v)
 z=.048*v*(.92+.08*abs(v))-.010*(abs(u)**4)
 # Three shallow, rounded fleece lobes along the lower edge.
 if v<0:
  z-=.0045*(.55+.45*cos(8*pi*u/3))*(-v)**3
 return x,z
N=40
rings=[(.22,.030),(.45,.028),(.68,.024),(.84,.018),(.96,.011),(1,.0055),(.96,.0011),(.78,0),(.53,0),(.27,0)]
vs=[(0,-.031,0)];pol=[];color=[]
for j,(r,d) in enumerate(rings):
 for i in range(N):
  t=2*pi*i/N;x,z=outline(t);x*=r;z*=r
  off=d*(1+.11*sin(t)) if j<6 else d
  vs.append((x,face_y(x,z)-off,z))
def f(a,m):pol.append(a);color.append(m)
def ix(j,i):return 1+N*j+i%N
for i in range(N):f((0,ix(0,i),ix(0,i+1)),0)
for j in range(len(rings)-1):
 for i in range(N):
  m=0 if j<5 else 1 if j==5 else 2
  f((ix(j,i),ix(j+1,i),ix(j+1,i+1),ix(j,i+1)),m)
end=len(vs);vs.append((0,0,0))
for i in range(N):f((ix(len(rings)-1,i),end,ix(len(rings)-1,i+1)),2)
me=bpy.data.meshes.new('One-piece layered chin with concave backing');me.from_pydata(vs,[],pol);me.update()
o=bpy.data.objects.new('POLAR_BEAR_CHIN',me);A.objects.link(o)
for m in [frost,frost2,skin]:me.materials.append(m)
for p,m in zip(me.polygons,color):p.material_index=m;p.use_smooth=True
o['Mount']='Back center at origin; X across jaw, -Y outward, Z up. Inner seat sphere R180 mm, center (0,.180,0).'
o['Scope']='Lower jaw/chin fur insert only. Nose, mouth and head not included.'
def stage(q):
 for c in list(q.users_collection):c.objects.unlink(q)
 S.objects.link(q)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.066));ob=bpy.context.object;stage(ob);ob.data.materials.append(bg)
def point(a,t):a.rotation_euler=(Vector(t)-a.location).to_track_quat('-Z','Y').to_euler()
def light(n,loc,e,sz,col):
 k=bpy.data.lights.new(n,'AREA');k.energy=e;k.size=sz;k.color=col;a=bpy.data.objects.new(n,k);S.objects.link(a);a.location=loc;point(a,(0,-.01,0))
light('Key | soft ivory',(-.15,-.24,.28),5,.22,(1,.91,.82))
light('Fill | glacial',(.23,-.13,.09),3.4,.19,(.66,.83,1))
light('Rim | cool',(.08,.18,.22),5.5,.22,(.81,.92,1))
def camera(n,loc,target,sc):
 k=bpy.data.cameras.new(n);k.type='ORTHO';k.ortho_scale=sc;c=bpy.data.objects.new(n,k);S.objects.link(c);c.location=loc;point(c,target);return c
fr=camera('Front | silhouette',(0,-.55,.022),(0,-.012,-.003),.255)
ob=camera('Oblique | chin volume',(.28,-.44,.145),(0,-.014,-.002),.257)
bk=camera('Rear | concave inset',(.21,.43,.17),(0,-.009,0),.255)
s.camera=ob
s.render.engine='CYCLES';s.cycles.samples=36;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Lake haze');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.26
s.view_settings.view_transform='AgX';s.view_settings.exposure=-.45
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
for sc in bpy.data.screens:
 for a in sc.areas:
  if a.type=='VIEW_3D':
   a.spaces.active.region_3d.view_rotation=ob.rotation_euler.to_quaternion()
   a.spaces.active.region_3d.view_location=Vector((0,-.01,0));a.spaces.active.region_3d.view_distance=.25
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('polar-bear-chin.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('polar-bear-chin.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,n in [(fr,'front'),(ob,'oblique'),(bk,'back')]:
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+n+'.png');bpy.ops.render.render(write_still=True)
