import bpy, math, os
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from math import sin,cos,pi
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
A=bpy.data.collections.new('ASSET | paired seal whisker pads');s.collection.children.link(A)
S=bpy.data.collections.new('STUDIO | excluded');s.collection.children.link(S)
def material(n,c,r):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;return m
pearl=material('01 | Pebble pearl',(.41,.47,.50),.77)
rim=material('02 | Cool low fur',(.28,.34,.37),.78)
seat=material('03 | Mating seat',(.13,.20,.23),.80)
dots=material('04 | Whisker mounting dots',(.049,.084,.097),.70)
floor=material('Backdrop | ice slate',(.058,.116,.169),.90)
root=bpy.data.objects.new('WHISKER_PAIR_ORIGIN',None);A.objects.link(root);root.empty_display_size=.020
anchors={}
N=24
for side in (-1,1):
 mark='L' if side<0 else 'R'
 x0=side*.039
 v=[(0,-.031,0)];f=[];ms=[]
 def poly(p,m):f.append(p);ms.append(m)
 stages=[(.23,-.030),(.46,-.027),(.66,-.022),(.82,-.016),(.94,-.009),(1,-.0038),(.96,0)]
 for rr,y in stages:
  for j in range(N):
   t=2*pi*j/N;c=cos(t);z=sin(t)
   x=.033*c*rr*(1+.10*z)
   zz=.028*z*rr+.006*c*side*rr
   v.append((x,y*(1+.07*c*side),zz))
 def k(i,j):return 1+i*N+j%N
 for j in range(N):poly((0,k(0,j),k(0,j+1)),0)
 for i in range(len(stages)-1):
  for j in range(N):poly((k(i,j),k(i+1,j),k(i+1,j+1),k(i,j+1)),0 if i<4 else 1)
 poly(tuple(k(len(stages)-1,j) for j in reversed(range(N))),2)
 m=bpy.data.meshes.new('Pad '+mark+' | closed insert');m.from_pydata(v,[],f);m.update()
 o=bpy.data.objects.new('PAD_'+mark,m);A.objects.link(o);o.parent=root;o.location.x=x0
 for q in (pearl,rim,seat):m.materials.append(q)
 for pp,mi in zip(m.polygons,ms):pp.use_smooth=mi!=2;pp.material_index=mi
 bvh=BVHTree.FromPolygons([Vector(q) for q in v],f)
 dv=[];df=[]
 sites=[(-.011,.010),(.006,.014),(-.017,-.002),(0,.001),(-.007,-.012)]
 for idx,(x,z) in enumerate(sites,1):
  x*=side
  loc,no,_,_=bvh.ray_cast(Vector((x,-.06,z)),Vector((0,1,0)),.06)
  assert loc is not None and no.y<-.45
  n='WHISKER_'+mark+'_'+str(idx).zfill(2)
  e=bpy.data.objects.new(n,None);A.objects.link(e);e.parent=o;e.location=loc;e.empty_display_type='ARROWS';e.empty_display_size=.008
  axis=Vector((side*.73,-.63,(z/.02)*.25)).normalized();e.rotation_euler=axis.to_track_quat('Z','Y').to_euler()
  e['mount']='Local +Z indicates illustrative outward whisker direction; no whisker geometry included.'
  anchors[n]={'pad':o.name,'local_m':list(loc),'outward_xyz':list(axis)}
  base=len(dv)
  def sample(dx,dz):
   w,n,_,_=bvh.ray_cast(Vector((x+dx,-.06,z+dz)),Vector((0,1,0)),.06)
   assert w is not None
   w.y-=.00048
   return tuple(w)
  dv.append(sample(0,0))
  for j in range(8):
   t=2*pi*j/8;dv.append(sample(.0020*cos(t),.0018*sin(t)))
  for j in range(8):df.append((base,base+1+j,base+1+(j+1)%8))
 mm=bpy.data.meshes.new('Pad '+mark+' | graphic follicle marks');mm.from_pydata(dv,[],df);mm.update();mm.materials.append(dots)
 mo=bpy.data.objects.new('MARKS_'+mark,mm);A.objects.link(mo);mo.parent=o
import json
json.dump(anchors,open('anchors.json','w'),indent=2)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.042));pl=bpy.context.object
for c in list(pl.users_collection):c.objects.unlink(pl)
S.objects.link(pl);pl.data.materials.append(floor)
def point(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,loc,e,sz,col):
 d=bpy.data.lights.new(n,'AREA');d.energy=e;d.size=sz;d.color=col;o=bpy.data.objects.new(n,d);S.objects.link(o);o.location=loc;point(o,(0,-.015,0))
light('Shell key',(-.095,-.16,.22),2.7,.16,(1,.91,.80))
light('Ice fill',(.12,-.17,.05),1.2,.13,(.69,.88,1))
light('Cold outline',(.09,.075,.14),2.3,.14,(.72,.89,1))
def cam(n,loc,t,scale):
 d=bpy.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=scale;o=bpy.data.objects.new(n,d);S.objects.link(o);o.location=loc;point(o,t);return o
fr=cam('Front | left and right pad',(0,-.37,.015),(0,-.015,0),.185)
ob=cam('Oblique | dome and anchor marks',(.19,-.27,.13),(0,-.012,-.001),.187)
s.camera=ob;s.render.engine='CYCLES';s.cycles.samples=38;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Lake studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.27
s.view_settings.view_transform='AgX';s.view_settings.exposure=-.53
bpy.ops.object.select_all(action='DESELECT')
for o in A.objects:o.select_set(True)
bpy.context.view_layer.objects.active=bpy.data.objects['PAD_L']
for sc in bpy.data.screens:
 for ar in sc.areas:
  if ar.type=='VIEW_3D':
   q=ar.spaces.active.region_3d;q.view_rotation=ob.rotation_euler.to_quaternion();q.view_location=Vector((0,-.015,0));q.view_distance=.18
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lake-seal-whisker-roots.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('lake-seal-whisker-roots.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,n in [(fr,'front'),(ob,'oblique')]:
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+n+'.png');bpy.ops.render.render(write_still=True)
