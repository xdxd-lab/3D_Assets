import bpy as b,bmesh,json,struct
from mathutils import Vector
d='/tmp/dot3-patch135/rescue-patch-kit'
for ext in ('blend','glb'):
 if ext=='blend':b.ops.wm.open_mainfile(filepath=d+'.blend')
 else:
  b.ops.wm.read_factory_settings(use_empty=True);b.ops.import_scene.gltf(filepath=d+'.glb')
 s=b.context.scene;root=b.data.objects.get('PATCH_center_muslin_datum_Z0');assert root and root.matrix_world.translation.length<1e-6
 obs=[o for o in root.children_recursive if o.type=='MESH'];assert len(obs)==9
 patch=next(o for o in obs if o.name.startswith('Rounded velour'));t=0;v=[];A=0
 for o in obs:
  me=o.data;me.calc_loop_triangles();t+=len(me.loop_triangles);q=[o.matrix_world@p.co for p in me.vertices];v+=q
  if o==patch:A=sum((q[f.vertices[1]]-q[f.vertices[0]]).cross(q[f.vertices[2]]-q[f.vertices[0]]).length*.5 for f in me.loop_triangles if all(abs(q[i].z)<1e-6 for i in f.vertices))
  if ext=='blend':
   bm=bmesh.new();bm.from_mesh(me);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 assert t<=1000 and .0075<A<.009
 dg=b.context.evaluated_depsgraph_get()
 for x in (-.043,-.024,0,.024,.043):
  for y in (-.028,-.014,0,.014,.028):
   hit,p,n,j,o,m=s.ray_cast(dg,Vector((x,y,-.005)),Vector((0,0,1)),distance=.008)
   assert hit and o==patch and abs(p.z)<1e-6 and n.z<-.999 and o.data.materials[o.data.polygons[j].material_index].name=='Pale muslin backing'
 for i,(x,y) in enumerate([(-1,-1),(-1,1),(1,-1),(1,1)],1):
  hit,p,n,j,o,m=s.ray_cast(dg,Vector((x*.045,y*.026,.035)),Vector((0,0,-1)),distance=.032)
  assert hit and o.name.startswith('Corner %d tack'%i) and p.z>.008
 print(ext,t,[round(max(p[i] for p in v)-min(p[i] for p in v),6) for i in range(3)],round(A*10000,3),'cm2, 25 backing samples and 4 corner tack targets')
with open(d+'.glb','rb') as f:
 h=f.read(12);sz,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(sz));assert h[:4]==b'glTF' and not any('uri' in a for k in ('buffers','images') for a in j.get(k,[]))
print('No external GLB URIs')
