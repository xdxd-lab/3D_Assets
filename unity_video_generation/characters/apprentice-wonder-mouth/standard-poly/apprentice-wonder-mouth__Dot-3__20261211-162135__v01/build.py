import bpy,bmesh,math,os
from mathutils import Vector
from math import pi,sin,cos
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
AS=bpy.data.collections.new('ASSET | Cheng wonder mouth');s.collection.children.link(AS)
ST=bpy.data.collections.new('STUDIO | not exported');s.collection.children.link(ST)
def mat(n,c,r):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;return m
lip=mat('01 | Rose muted lips',(.38,.086,.132),.62)
corner=mat('02 | Mulberry inner edge',(.138,.032,.071),.72)
cavity=mat('03 | Deep mulberry cavity',(.034,.010,.024),.82)
tongue=mat('04 | Warm coral tongue',(.64,.205,.246),.58)
grounds=mat('Studio | parchment pink',(.45,.35,.38),.81)
def mesh(n,v,f,i,mm):
 m=bpy.data.meshes.new(n);m.from_pydata(v,[],f);m.update()
 for o in mm:m.materials.append(o)
 for p,j in zip(m.polygons,i):p.material_index=j;p.use_smooth=len(p.vertices)<8
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 if bm.calc_volume(signed=True)<0:bmesh.ops.reverse_faces(bm,faces=list(bm.faces))
 bm.to_mesh(m);bm.free()
 o=bpy.data.objects.new(n,m);AS.objects.link(o);return o
# Closed open-front cup: outer rim rolls into a concave cavity; a rear cap hides it from behind.
N=32
rows=[(.0198,.0238,.010),(.021,.0256,-.003),(.0205,.0255,-.0056),(.0177,.0215,-.0068),(.0153,.0186,-.0046),(.0141,.0172,-.0020),(.0128,.0154,.0011),(.0095,.0106,.0049),(.0042,.0049,.0073)]
v=[];f=[];mm=[]
for j,(w,h,y) in enumerate(rows):
 for k in range(N):
  t=2*pi*k/N;sz=sin(t);x=w*cos(t)*(1+.105*sz);z=h*sz
  v.append((x,y-.010-(.00055*sz if 1<=j<=4 else 0),z))
for j in range(len(rows)-1):
 for k in range(N):
  q=(k+1)%N;f.append((j*N+k,j*N+q,(j+1)*N+q,(j+1)*N+k));mm.append(0 if j<3 else 1 if j<5 else 2)
f.append(tuple(reversed(range(N))));mm.append(2)
v.append((0,-.002,0));end=len(v)-1
for k in range(N):
 q=(k+1)%N;f.append(((len(rows)-1)*N+k,(len(rows)-1)*N+q,end));mm.append(2)
main=mesh('WONDER_MOUTH_CAVITY',v,f,mm,[lip,corner,cavity])
main['orientation']='Origin at central face-mating plane, -Y forward, Z up. Removable mouth insert.'
main['scope']='Stylized O-shaped expression cup and separate tongue. No head, teeth, rig or animation.'
bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=6,location=(0,-.0095,-.0086));tong=bpy.context.object;tong.name='WONDER_MOUTH_TONGUE'
for c in list(tong.users_collection):c.objects.unlink(tong)
AS.objects.link(tong);tong.parent=main
for q in tong.data.vertices:q.co.x*=.0100;q.co.y*=.0039;q.co.z*=.00525
for q in tong.data.polygons:q.use_smooth=True
tong.data.materials.append(tongue)
bpy.ops.mesh.primitive_plane_add(size=20,location=(0,.020,0),rotation=(pi/2,0,0));plane=bpy.context.object
for c in list(plane.users_collection):c.objects.unlink(plane)
ST.objects.link(plane);plane.data.materials.append(grounds)
def point(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,loc,e,z,c):
 d=bpy.data.lights.new(n,'AREA');d.energy=e;d.size=z;d.color=c;o=bpy.data.objects.new(n,d);ST.objects.link(o);o.location=loc;point(o,(0,-.002,0))
light('Warm diffused key',(-.044,-.070,.066),.48,.059,(1,.88,.76))
light('Soft cool fill',(.050,-.057,.007),.24,.051,(.75,.88,1))
light('Upper rim',(.028,-.022,.085),.24,.047,(.89,.92,1))
def cam(n,loc,t,k):
 d=bpy.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=k;o=bpy.data.objects.new(n,d);ST.objects.link(o);o.location=loc;point(o,t);return o
fr=cam('Front | O expression',(0,-.24,.002),(0,-.002,0),.070)
ob=cam('Oblique | cavity depth',(.082,-.17,.060),(0,-.002,0),.070)
s.camera=ob;s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Neutral light');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.19
s.view_settings.view_transform='AgX';s.view_settings.exposure=-.35
bpy.ops.object.select_all(action='DESELECT')
for o in AS.objects:o.select_set(True)
bpy.context.view_layer.objects.active=main
for sc in bpy.data.screens:
 for a in sc.areas:
  if a.type=='VIEW_3D':
   q=a.spaces.active.region_3d;q.view_rotation=ob.rotation_euler.to_quaternion();q.view_location=Vector((0,0,0));q.view_distance=.07
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('apprentice-wonder-mouth.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('apprentice-wonder-mouth.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,n in [(fr,'front'),(ob,'oblique')]:
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+n+'.png');bpy.ops.render.render(write_still=True)
