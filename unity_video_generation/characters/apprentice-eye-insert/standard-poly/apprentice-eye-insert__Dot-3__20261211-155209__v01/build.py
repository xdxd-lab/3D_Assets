import bpy,bmesh,math,os
from mathutils import Vector
from math import pi,sin,cos
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
AS=bpy.data.collections.new('ASSET | Cheng gaze inserts');s.collection.children.link(AS)
ST=bpy.data.collections.new('STUDIO | excluded');s.collection.children.link(ST)
def mat(n,c,r):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;return m
white=mat('01 | Warm starlight sclera',(.87,.826,.732),.34)
blue=mat('02 | Periwinkle iris',(.132,.251,.74),.29)
limbal=mat('03 | Indigo limbal ring',(.025,.054,.211),.35)
pupil=mat('04 | Deep pupil',(.012,.014,.056),.26)
bg=mat('Studio | muted parchment',(.475,.414,.47),.80)
def empty(n,pos,parent=None):
 o=bpy.data.objects.new(n,None);AS.objects.link(o);o.parent=parent;o.location=pos;o.empty_display_size=.006;return o
root=empty('EYE_PAIR_ORIGIN',(0,0,0))
root['scope']='Six independent meshes only. No head, eyelids, animation, drivers, or rig.'
root['direction']='-Y is gaze forward, Z up, X across pair. Move each layer locally or each GAZE_SHIFT to move iris and pupil together.'
def irisdisc(n,parent,loc,rx,rz,depth,N,ys,mats):
 v=[(0,-depth,0)];f=[];mi=[]
 for s,y in ys:
  for i in range(N):
   t=2*pi*i/N;v.append((rx*s*cos(t),depth*y,rz*s*sin(t)))
 for i in range(N):f.append((0,1+i,1+(i+1)%N));mi.append(0)
 for j in range(len(ys)-1):
  for i in range(N):
   k=(i+1)%N;f.append((1+j*N+i,1+(j+1)*N+i,1+(j+1)*N+k,1+j*N+k));mi.append(int(len(mats)>1 and j>=len(ys)-3))
 f.append(tuple(reversed(range(1+(len(ys)-1)*N,1+len(ys)*N))));mi.append(0)
 m=bpy.data.meshes.new(n+' closed insert');m.from_pydata(v,[],f);m.update()
 for q in mats:m.materials.append(q)
 for p,j in zip(m.polygons,mi):p.material_index=j;p.use_smooth=len(p.vertices)!=N
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 if bm.calc_volume(signed=True)<0:bmesh.ops.reverse_faces(bm,faces=list(bm.faces))
 bm.to_mesh(m);bm.free()
 o=bpy.data.objects.new(n,m);AS.objects.link(o);o.parent=parent;o.location=loc
 return o
gazes=[];whites=[]
for k,sx in [('L',.82),('R',1.0)]:
 mount=empty('EYE_MOUNT_'+k,(-.027 if k=='L' else .027,0,0),root)
 gaze=empty('GAZE_SHIFT_'+k,(0,0,0),mount);gazes.append(gaze)
 whites.append(irisdisc('SCLERA_'+k,mount,(0,0,0),.023*sx,.028,.007,18,[(.30,-.97),(.58,-.87),(.82,-.69),(.96,-.43),(1,-.21),(.98,0)],[white]))
 irisdisc('IRIS_'+k,gaze,(0,-.0063,-.0009),.014*sx,.017,.0028,16,[(.44,-.94),(.76,-.77),(.94,-.44),(1,-.16),(.97,0)],[blue,limbal])
 irisdisc('PUPIL_'+k,gaze,(.0002,-.00865,-.0007),.0073*sx,.010,.0018,12,[(.50,-.91),(.85,-.63),(1,-.25),(.96,0)],[pupil])
bpy.ops.mesh.primitive_plane_add(size=15,location=(0,.015,0),rotation=(pi/2,0,0));plane=bpy.context.object
for c in list(plane.users_collection):c.objects.unlink(plane)
ST.objects.link(plane);plane.data.materials.append(bg)
def point(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,loc,e,sz,col):
 d=bpy.data.lights.new(n,'AREA');d.energy=e;d.size=sz;d.color=col;o=bpy.data.objects.new(n,d);ST.objects.link(o);o.location=loc;point(o,(0,-.005,0))
light('Soft reflected key',(-.046,-.080,.077),.72,.053,(1,.93,.81))
light('Blue bounce',(.073,-.070,.004),.28,.058,(.79,.85,1))
light('Tiny glint',(.020,-.053,.042),.16,.017,(.82,.92,1))
def cam(n,loc,t,k):
 d=bpy.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=k;o=bpy.data.objects.new(n,d);ST.objects.link(o);o.location=loc;point(o,t);return o
fr=cam('Front | neutral gaze',(0,-.32,.001),(0,-.001,.001),.128)
ob=cam('Oblique | three layers',(.096,-.264,.082),(0,-.001,.001),.128)
look=cam('Demo | eyes shifted up-right',(0,-.32,.001),(0,-.001,.001),.128)
s.camera=ob;s.render.engine='CYCLES';s.cycles.samples=42;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Muted room');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.15
s.view_settings.view_transform='AgX';s.view_settings.exposure=-.48
bpy.ops.object.select_all(action='DESELECT')
for o in AS.objects:o.select_set(True)
bpy.context.view_layer.objects.active=whites[0]
for sc in bpy.data.screens:
 for a in sc.areas:
  if a.type=='VIEW_3D':
   q=a.spaces.active.region_3d;q.view_rotation=ob.rotation_euler.to_quaternion();q.view_location=Vector((0,0,0));q.view_distance=.13
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('apprentice-eye-insert.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('apprentice-eye-insert.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,n in [(fr,'front'),(ob,'oblique'),(look,'shifted-gaze')]:
 if n=='shifted-gaze':
  for o in gazes:o.location.x+=.0035;o.location.z+=.0025
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+n+'.png');bpy.ops.render.render(write_still=True)
