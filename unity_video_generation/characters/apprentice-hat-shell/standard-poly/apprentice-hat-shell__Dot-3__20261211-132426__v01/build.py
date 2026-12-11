import bpy,bmesh,math,os
from math import pi,sin,cos
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
A=bpy.data.collections.new('ASSET | Cheng apprentice hat shell');s.collection.children.link(A)
S=bpy.data.collections.new('STUDIO | excluded from GLB');s.collection.children.link(S)
def mat(n,c,r):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;return m
indigo=mat('01 | Dusk indigo suede',(.069,.080,.237),.78)
fold=mat('02 | Deep indigo lining',(.029,.049,.109),.86)
rim=mat('03 | Violet brim edge',(.112,.106,.263),.75)
join=mat('04 | Slate textile socket',(.095,.138,.23),.85)
bg=mat('Stage | midnight plum',(.055,.064,.098),.83)
N=20
# (center X, center Y, height, radius X, radius Y, tilt of cross section about Y, brim ripple)
rows=[
 (0,0,.009,.091,.080,0,0),(0,0,.005,.138,.123,0,.002),
 (0,0,.012,.149,.135,0,.006),(0,0,.023,.145,.131,0,.006),
 (0,0,.035,.103,.091,0,.001),(0,0,.050,.101,.089,0,0),
 (.001,0,.086,.095,.083,0,0),(.002,0,.129,.077,.069,-.06,0),
 (-.004,0,.171,.060,.055,-.22,0),(-.019,.002,.206,.044,.041,-.48,0),
 (-.040,.004,.232,.031,.030,-.73,0),(-.063,.006,.248,.022,.022,-1.03,0),
 (-.085,.008,.251,.014,.015,-1.49,0),(-.105,.009,.247,.009,.010,-1.86,0),
 (-.121,.010,.239,.004,.005,-2.04,0)]
inside=[(0,0,.009,.091,.080,0,0),(0,0,.033,.091,.080,0,0),(0,0,.085,.084,.073,0,0),
 (.001,0,.130,.066,.058,-.07,0),(-.006,0,.171,.046,.042,-.24,0),(-.026,.001,.203,.029,.030,-.49,0)]
def ring(row):
 x,y,z,rx,ry,t,w=row
 return [(x+rx*cos(2*pi*j/N)*cos(t),y+ry*sin(2*pi*j/N),z-rx*cos(2*pi*j/N)*sin(t)+w*cos(4*pi*j/N-.45)) for j in range(N)]
def object_mesh(name,vs,fs,ms,mats):
 me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);me.update()
 for m in mats:me.materials.append(m)
 for p,mi in zip(me.polygons,ms):p.material_index=mi;p.use_smooth=True
 bm=bmesh.new();bm.from_mesh(me)
 bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 if bm.calc_volume(signed=True)<0:bmesh.ops.reverse_faces(bm,faces=list(bm.faces))
 bm.to_mesh(me);bm.free()
 o=bpy.data.objects.new(name,me);A.objects.link(o);return o
seq=rows+list(reversed(inside[1:]))
v=[p for rr in seq for p in ring(rr)];f=[];ms=[]
def q(a,b,m):
 for j in range(N):
  k=(j+1)%N;f.append((a*N+j,a*N+k,b*N+k,b*N+j));ms.append(m)
for i in range(len(rows)-1):q(i,i+1,2 if i in (1,2) else 1 if i==0 else 0)
tip=len(v);v.append((-.126,.011,.234))
innie=len(v);v.append((-.047,.001,.221))
for j in range(N):
 k=(j+1)%N;f.append(((len(rows)-1)*N+j,(len(rows)-1)*N+k,tip));ms.append(0)
 f.append((len(rows)*N+j,innie,len(rows)*N+k));ms.append(1)
for j in range(len(rows),len(seq)-1):q(j,j+1,1)
q(len(seq)-1,0,1)
hat=object_mesh('CHENG_HAT_SHELL',v,f,ms,[indigo,fold,rim])
c=[(0,0,.000,.086,.075,0,0),(0,0,.000,.092,.081,0,0),(0,0,.018,.092,.081,0,0),(0,0,.018,.086,.075,0,0)]
v=[p for rr in c for p in ring(rr)];f=[];ms=[]
for i in range(4):q(i,(i+1)%4,0)
socket=object_mesh('CHENG_HAT_SOCKET_RING',v,f,ms,[join])
root=bpy.data.objects.new('HAT_MOUNT | aperture centre Z=0',None);A.objects.link(root);root.empty_display_size=.031
for o in (hat,socket):o.parent=root
root['fit']='Base aperture center at Z=0; inner ellipse 172 x 150 mm; +Z up, -Y forward.'
root['scope']='Static hollow brim and swept hat shell + separate ring only; no band, emblem, pompom, rig or character mesh.'
def studio(o):
 for c in list(o.users_collection):c.objects.unlink(o)
 S.objects.link(o)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.009));p=bpy.context.object;studio(p);p.data.materials.append(bg)
def point(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,loc,e,sz,c):
 d=bpy.data.lights.new(n,'AREA');d.energy=e;d.size=sz;d.color=c;o=bpy.data.objects.new(n,d);S.objects.link(o);o.location=loc;point(o,(-.02,0,.108))
light('Warm studio key',(-.23,-.33,.48),17,.31,(1,.9,.76))
light('Lilac fill',(.30,-.27,.23),9,.30,(.75,.79,1))
light('Cold rim',(.13,.26,.34),13,.24,(.73,.83,1))
def cam(n,loc,t,k):
 d=bpy.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=k;o=bpy.data.objects.new(n,d);S.objects.link(o);o.location=loc;point(o,t);return o
fr=cam('Front | bent tip',(-.01,-.66,.195),(-.015,0,.124),.398)
ob=cam('Three-quarter | crown',(.31,-.58,.345),(-.02,0,.129),.414)
under=cam('Underside | split fit ring',(.19,-.27,-.34),(-.006,0,.065),.381)
s.camera=ob;s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Dusk');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.22
s.view_settings.view_transform='AgX';s.view_settings.exposure=-.28
bpy.ops.object.select_all(action='DESELECT')
for obb in A.objects:obb.select_set(True)
bpy.context.view_layer.objects.active=hat
for sc in bpy.data.screens:
 for ar in sc.areas:
  if ar.type=='VIEW_3D':
   q=ar.spaces.active.region_3d;q.view_rotation=ob.rotation_euler.to_quaternion();q.view_location=Vector((-.02,0,.12));q.view_distance=.42
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('apprentice-hat-shell.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('apprentice-hat-shell.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,n in [(fr,'front'),(ob,'oblique'),(under,'underside')]:
 if n=='underside':
  p.hide_render=True;light('Socket fill',(.08,-.16,-.27),12,.24,(.86,.92,1))
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+n+'.png');bpy.ops.render.render(write_still=True)
