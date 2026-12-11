import bpy,bmesh,math,os
from mathutils import Vector
from math import sin,cos,pi,exp
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
AS=bpy.data.collections.new('ASSET | Cheng folded scarf collar');s.collection.children.link(AS)
ST=bpy.data.collections.new('STUDIO | excluded from GLB');s.collection.children.link(ST)
def mat(n,c,r):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;return m
silk=mat('01 | Mulberry silk',(.43,.075,.22),.69)
wine=mat('02 | Plum back and lining',(.223,.043,.117),.77)
hems=mat('03 | Rose fold ridge',(.59,.154,.31),.73)
ground=mat('Studio | dusk slate',(.065,.084,.123),.80)
N=32
# Cross-section: folded front rises into a wave, whilst rear remains flatter.
section=[(0,1),(.72,.76),(1,.26),(.93,-.65),(.42,-1),(-.57,-.90),(-1,-.30),(-.88,.73)]
vs=[];fs=[];mi=[]
for i in range(N):
 t=2*pi*i/N
 front=max(0,-sin(t));rear=max(0,sin(t))
 fold=front**2*(.005+.006*cos(t))
 z0=.006+fold-.002*rear
 h=.012+.018*front**3+.004*front*cos(t)
 radial=.010+.006*front**2
 for j,(rr,z) in enumerate(section):
  r=rr*radial + (.0015*front*sin(2*t+j*.8) if j in (0,1,2,3) else 0)
  vs.append(((.059+r)*cos(t),(.053+r)*sin(t),z0+h*z))
for i in range(N):
 t=2*pi*(i+.5)/N
 for j in range(len(section)):
  ni=(i+1)%N;nj=(j+1)%len(section)
  fs.append((i*8+j,ni*8+j,ni*8+nj,i*8+nj))
  if j>=4:mid=1
  elif j==0 and sin(t)<-.38:mid=2
  elif sin(t)>.73 and j in (2,3):mid=1
  else:mid=0
  mi.append(mid)
m=bpy.data.meshes.new('Closed folded collar loop');m.from_pydata(vs,[],fs);m.update()
for q in (silk,wine,hems):m.materials.append(q)
for p,i in zip(m.polygons,mi):p.material_index=i;p.use_smooth=True
bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
if bm.calc_volume(signed=True)<0:bmesh.ops.reverse_faces(bm,faces=list(bm.faces))
bm.to_mesh(m);bm.free()
o=bpy.data.objects.new('CHENG_SCARF_COLLAR',m);AS.objects.link(o)
o['orientation']='Origin at neck center; -Y is front with a dropped folded ridge, +Y rear flatter; Z up.'
o['scope']='Static collar shell only. No ribbon tails, rig or character.'
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.031));p=bpy.context.object
for c in list(p.users_collection):c.objects.unlink(p)
ST.objects.link(p);p.data.materials.append(ground)
def point(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,loc,e,sz,col):
 d=bpy.data.lights.new(n,'AREA');d.energy=e;d.size=sz;d.color=col;o=bpy.data.objects.new(n,d);ST.objects.link(o);o.location=loc;point(o,(0,0,.004))
light('Key | warm cloth',(-.13,-.23,.28),6,.20,(1,.87,.73))
light('Fill | lilac',(.19,-.17,.13),3,.19,(.72,.79,1))
light('Rim | dusk',(.09,.20,.23),5,.17,(.79,.83,1))
def cam(n,loc,t,k):
 d=bpy.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=k;o=bpy.data.objects.new(n,d);ST.objects.link(o);o.location=loc;point(o,t);return o
fr=cam('Front | raised fold',(0,-.36,.086),(0,0,.008),.195)
ob=cam('Oblique | open collar bore',(.16,-.29,.22),(0,0,.006),.195)
back=cam('Rear | flat and dark',(.03,.33,.108),(0,0,.006),.195)
s.camera=ob;s.render.engine='CYCLES';s.cycles.samples=36;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.view_settings.view_transform='AgX';s.view_settings.exposure=-.4
s.world=bpy.data.worlds.new('Night silk');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.25
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
for screen in bpy.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   q=a.spaces.active.region_3d;q.view_rotation=ob.rotation_euler.to_quaternion();q.view_location=Vector((0,0,.008));q.view_distance=.22
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('apprentice-scarf-collar.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('apprentice-scarf-collar.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,n in [(fr,'front'),(ob,'oblique'),(back,'rear')]:
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+n+'.png');bpy.ops.render.render(write_still=True)
