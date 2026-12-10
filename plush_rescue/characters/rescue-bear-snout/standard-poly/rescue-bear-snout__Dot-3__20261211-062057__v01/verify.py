import bpy as b,bmesh,math,struct,json
from mathutils import Vector
d='/tmp/dot3-snout131/rescue-bear-snout'
for ext in ('blend','glb'):
 if ext=='blend':b.ops.wm.open_mainfile(filepath=d+'.blend')
 else:
  b.ops.wm.read_factory_settings(use_empty=True);b.ops.import_scene.gltf(filepath=d+'.glb')
 s=b.context.scene;root=b.data.objects.get('SNOUT_contact_Y0');assert root and root.matrix_world.translation.length<1e-6
 obs=[o for o in root.children_recursive if o.type=='MESH'];assert len(obs)==5
 front=next(o for o in obs if o.name.startswith('Single broad'));nose=next(o for o in obs if o.name.startswith('Removable broad'))
 n=0;v=[];back_area=0
 for o in obs:
  me=o.data;me.calc_loop_triangles();n+=len(me.loop_triangles)
  vs=[o.matrix_world@p.co for p in me.vertices];v+=vs
  if o==front:
   back_area=sum((vs[t.vertices[1]]-vs[t.vertices[0]]).cross(vs[t.vertices[2]]-vs[t.vertices[0]]).length*.5 for t in me.loop_triangles if all(abs(vs[i].y)<1e-6 for i in t.vertices))
  if ext=='blend':
   bm=bmesh.new();bm.from_mesh(me);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 assert n<=1000 and abs(max(p.y for p in v))<1e-6 and back_area>.006
 print(ext,n,[round(max(p[i] for p in v)-min(p[i] for p in v),6) for i in range(3)],round(back_area*10000,3),'cm2 back')
 dg=b.context.evaluated_depsgraph_get()
 for r in (0,.48,.90):
  for j in range(18):
   a=j*2*math.pi/18;x=r*.060*math.cos(a);z=r*.034*math.sin(a)
   hit,p,nrm,idx,o,m=s.ray_cast(dg,Vector((x,.016,z)),Vector((0,-1,0)),distance=.019)
   assert hit and o==front and nrm.y>.999 and abs(p.y)<1e-6
   assert o.data.materials[o.data.polygons[idx].material_index].name=='Cool grey mounting fabric'
 hit,p,nrm,idx,o,m=s.ray_cast(dg,Vector((0,-.103,.021)),Vector((0,1,0)),distance=.12);assert hit and o==nose
 print(ext,'54 closed back samples and separate upper nose verified')
with open(d+'.glb','rb') as f:
 h=f.read(12);sz,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(sz));assert h[:4]==b'glTF' and not any('uri' in a for k in ('buffers','images') for a in j.get(k,[]))
print('No external GLB URIs')
