import bpy,bmesh,math,os
from mathutils import Vector
from math import pi,sin,cos
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
AS=bpy.data.collections.new('ASSET | Cheng neutral brows');s.collection.children.link(AS)
ST=bpy.data.collections.new('STUDIO | not exported');s.collection.children.link(ST)
def mat(n,c,r):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;return m
hair=mat('01 | Plum espresso',(.050,.027,.041),.69)
mating=mat('02 | Dark backing',(.027,.017,.024),.85)
back=mat('Backdrop | frost parchment',(.42,.47,.55),.88)
root=bpy.data.objects.new('BROW_PAIR_ORIGIN',None);AS.objects.link(root);root.empty_display_size=.008
root['orientation']='X across face, -Y forward, Z up. Pair origin is midpoint between neutral mounts. Move each mesh along X to change spacing.'
root['scope']='Two static neutral eyebrows only. No face, expression animation or rig.'
N=14
cross=[(0,-1),(-.64,-.92),(-.94,-.62),(-1,0),(-.90,.70),(-.57,.96),(0,1)]
parts=[]
for side,L,asc in [(-1,.033,.00385),(1,.039,.00415)]:
 v=[];f=[];mi=[]
 for i in range(N):
  t=.018+.964*i/(N-1)
  x=side*(t-.5)*L
  z=asc*sin(pi*t)-.0011*t
  w=(.0023+.00055*sin(pi*t))*(1-.48*t)*min(1,4.0*sin(pi*t)**.69)
  dep=.0031*(.65+.35*sin(pi*t))*min(1,4.0*sin(pi*t)**.76)
  for yy,zz in cross:v.append((x,dep*yy,z+w*zz))
 K=len(cross)
 for i in range(N-1):
  for j in range(K):
   k=(j+1)%K;f.append((i*K+j,i*K+k,(i+1)*K+k,(i+1)*K+j));mi.append(int(j==K-1))
 for j,(t,a) in enumerate([(0,0),(1,N-1)]):
  v.append((side*(t-.5)*L,-.00010,-.0011*t))
  for k in range(K):f.append((a*K+k,a*K+(k+1)%K,len(v)-1));mi.append(0)
 m=bpy.data.meshes.new('Tapered low arch');m.from_pydata(v,[],f);m.update()
 for q in (hair,mating):m.materials.append(q)
 for p,j in zip(m.polygons,mi):p.material_index=j;p.use_smooth=j==0
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 if bm.calc_volume(signed=True)<0:bmesh.ops.reverse_faces(bm,faces=list(bm.faces))
 bm.to_mesh(m);bm.free()
 o=bpy.data.objects.new('CHENG_BROW_'+('L' if side<0 else 'R'),m);AS.objects.link(o);o.parent=root;o.location.x=side*.028
 o['tip_axis']='From inner to outer along local '+('-X' if side<0 else '+X');o['arch_m']=asc;parts.append(o)
bpy.ops.mesh.primitive_plane_add(size=30,location=(0,.014,0),rotation=(pi/2,0,0));bg=bpy.context.object
for c in list(bg.users_collection):c.objects.unlink(bg)
ST.objects.link(bg);bg.data.materials.append(back)
def point(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,loc,e,z,c):
 d=bpy.data.lights.new(n,'AREA');d.energy=e;d.size=z;d.color=c;o=bpy.data.objects.new(n,d);ST.objects.link(o);o.location=loc;point(o,(0,0,.002))
light('Soft key',(-.055,-.105,.080),1.15,.086,(1,.88,.76))
light('Lilac fill',(.070,-.088,.031),.65,.071,(.74,.84,1))
light('Edge light',(.012,-.041,.105),.40,.057,(.92,.89,1))
def cam(n,loc,t,k):
 d=bpy.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=k;o=bpy.data.objects.new(n,d);ST.objects.link(o);o.location=loc;point(o,t);return o
fr=cam('Front | neutral spacing',(0,-.33,.003),(0,0,.003),.123)
ob=cam('Oblique | backing thickness',(.075,-.26,.138),(0,0,.006),.120)
fit=cam('Illustration | brows shifted outwards',(0,-.33,.003),(0,0,.003),.139)
s.camera=ob;s.render.engine='CYCLES';s.cycles.samples=34;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Stage shade');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.18
s.view_settings.view_transform='AgX';s.view_settings.exposure=-.46
bpy.ops.object.select_all(action='DESELECT')
for o in AS.objects:o.select_set(True)
bpy.context.view_layer.objects.active=parts[0]
for sc in bpy.data.screens:
 for a in sc.areas:
  if a.type=='VIEW_3D':
   q=a.spaces.active.region_3d;q.view_rotation=ob.rotation_euler.to_quaternion();q.view_location=Vector((0,0,.003));q.view_distance=.12
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('apprentice-eyebrow-pair.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('apprentice-eyebrow-pair.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,n in [(fr,'front'),(ob,'oblique'),(fit,'wide-spacing')]:
 if n=='wide-spacing':parts[0].location.x-=.008;parts[1].location.x+=.008
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+n+'.png');bpy.ops.render.render(write_still=True)
