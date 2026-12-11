import bpy,bmesh,math,os,json
from mathutils import Vector
from math import pi,sin,cos
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
A=bpy.data.collections.new('ASSET | Cheng robe hem trim');s.collection.children.link(A)
S=bpy.data.collections.new('STUDIO | not exported');s.collection.children.link(S)
def mat(n,c,r,m=0):
 t=bpy.data.materials.new(n);t.diffuse_color=(*c,1);t.use_nodes=True;p=t.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m;return t
base=mat('01 | Indigo cloth',(.071,.099,.245),.76)
lining=mat('02 | Deep lining',(.030,.048,.116),.85)
piping=mat('03 | Honey gold braid',(.67,.397,.122),.56,.11)
star=mat('04 | Pale gold stars',(.84,.58,.237),.60,.08)
ground=mat('Studio | slate silk',(.051,.080,.113),.82)
R=.220; angle=math.radians(64)
def vert(t,r,z):return (r*sin(t),R-r*cos(t),z+.046*(t/angle)**2)
def object_mesh(n,v,f,mi,mats,flat=()):
 m=bpy.data.meshes.new(n);m.from_pydata(v,[],f);m.update()
 for q in mats:m.materials.append(q)
 for i,(p,j) in enumerate(zip(m.polygons,mi)):p.material_index=j;p.use_smooth=i not in flat
 b=bmesh.new();b.from_mesh(m);bmesh.ops.recalc_face_normals(b,faces=list(b.faces))
 if b.calc_volume(signed=True)<0:bmesh.ops.reverse_faces(b,faces=list(b.faces))
 b.to_mesh(m);b.free()
 o=bpy.data.objects.new(n,m);A.objects.link(o);return o
cross=[(R,0),(R,.040),(R+.003,.040),(R+.005,.037),(R+.0045,.033),
 (R+.004,.007),(R+.005,.004),(R+.003,0)]
v=[];f=[];mi=[];N=35
for i in range(N):
 t=-angle+2*angle*i/(N-1)
 for r,z in cross:v.append(vert(t,r,z))
for i in range(N-1):
 for j in range(8):
  k=(j+1)%8;f.append((i*8+j,i*8+k,(i+1)*8+k,(i+1)*8+j))
  mi.append(1 if j==0 else 2 if j in (1,2,3,5,6,7) else 0)
f.extend((tuple(range(8)),tuple(reversed(range((N-1)*8,N*8)))));mi.extend([1,1])
trim=object_mesh('ROBE_HEM_ARC',v,f,mi,[base,lining,piping],(len(f)-2,len(f)-1))
trim['attachment']='Inner R220 mm around (0,220,0) mm; 128 degree front arc; origin at inside central lower edge.'
trim['scope']='Curved robe hem strip only. Does not include garment body.'
v=[];f=[];mi=[]
for i in range(7):
 t=math.radians((i-3)*17.6);rad=.0102 if i==3 else .0085;a=len(v)
 for k in (0,1):
  for j in range(10):
   b=pi/2+2*pi*j/10;w=rad*(1 if j%2==0 else .38)
   v.append(vert(t+w*cos(b)/R,R+.00430+k*.00115,.0196+w*sin(b)))
 for j in range(10):
  jn=(j+1)%10;f.append((a+j,a+jn,a+10+jn,a+10+j));mi.append(0)
 f.extend((tuple(a+j for j in range(10)),tuple(a+10+j for j in reversed(range(10)))));mi.extend((0,0))
st=object_mesh('ROBE_HEM_STAR_EMBROIDERY',v,f,mi,[star],tuple(range(len(f))));st.parent=trim
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.025));floor=bpy.context.object
for c in list(floor.users_collection):c.objects.unlink(floor)
S.objects.link(floor);floor.data.materials.append(ground)
def point(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,loc,power,sz,c):
 d=bpy.data.lights.new(n,'AREA');d.energy=power;d.size=sz;d.color=c;o=bpy.data.objects.new(n,d);S.objects.link(o);o.location=loc;point(o,(0,.045,.031))
light('Warm soft box',(-.23,-.35,.41),13,.30,(1,.91,.75))
light('Cold fill',(.28,-.24,.19),8,.28,(.76,.86,1))
light('Rim',(.14,.32,.30),14,.26,(.81,.86,1))
def cam(n,loc,t,k):
 d=bpy.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=k;o=bpy.data.objects.new(n,d);S.objects.link(o);o.location=loc;point(o,t);return o
fr=cam('Front | stars and curved hem',(0,-.57,.129),(0,.043,.035),.485)
ob=cam('Oblique | inner radius',(.32,-.42,.35),(0,.054,.040),.482)
back=cam('Rear | lining',(0,.41,.275),(0,.073,.033),.486)
s.camera=ob;s.render.engine='CYCLES';s.cycles.samples=36;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Dusk');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.24
s.view_settings.view_transform='AgX';s.view_settings.exposure=-.38
bpy.ops.object.select_all(action='DESELECT')
for o in A.objects:o.select_set(True)
bpy.context.view_layer.objects.active=trim
for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   q=area.spaces.active.region_3d;q.view_rotation=ob.rotation_euler.to_quaternion();q.view_location=Vector((0,.055,.04));q.view_distance=.48
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('apprentice-robe-hem.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('apprentice-robe-hem.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,n in [(fr,'front'),(ob,'oblique'),(back,'rear')]:
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+n+'.png');bpy.ops.render.render(write_still=True)
