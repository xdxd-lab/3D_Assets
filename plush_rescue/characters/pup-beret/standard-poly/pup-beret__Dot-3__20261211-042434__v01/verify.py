import bpy as b,bmesh,json,struct,math
from mathutils import Vector
base='/tmp/dot3-beret123/pup-beret'
for ext in ('blend','glb'):
 if ext=='blend':
  b.ops.wm.open_mainfile(filepath=base+'.blend');assert len([o for o in b.data.objects if o.name.startswith('FIT_DEMO')])==7
 else:
  b.ops.wm.read_factory_settings(use_empty=True);b.ops.import_scene.gltf(filepath=base+'.glb')
  assert not any(o.name.startswith('FIT_DEMO') for o in b.data.objects)
 root=b.data.objects.get('BERET_headband_datum');assert root and root.matrix_world.translation.length<1e-6
 obs=[o for o in root.children_recursive if o.type=='MESH'];assert len(obs)==2
 total=0;v=[];best=999
 for o in obs:
  if ext=='blend':
   bm=bmesh.new();bm.from_mesh(o.data);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
  o.data.calc_loop_triangles()
  total+=len(o.data.loop_triangles);pts=[o.matrix_world@p.co for p in o.data.vertices];v+=pts
  for tri in o.data.loop_triangles:
   a,c,d=(pts[i] for i in tri.vertices)
   for j in range(9):
    for k in range(9-j):
     x,y,z=(a*j+c*k+d*(8-j-k))/8
     best=min(best,math.sqrt((x/.144)**2+(y/.126)**2+((z+.068)/.115)**2))
 assert total<=1000 and best>1.015,(ext,total,best)
 print(ext,total,[round(max(p[i] for p in v)-min(p[i] for p in v),6) for i in range(3)],'min ellipsoid normalized radius',round(best,6))
 dg=b.context.evaluated_depsgraph_get()
 hit,p,n,idx,o,m=b.context.scene.ray_cast(dg,Vector((0,0,-.003)),Vector((0,0,1)),distance=.19)
 assert hit and p.z>.052 and o.name.startswith('Beret shell')
 assert o.data.materials[o.data.polygons[idx].material_index].name=='Warm woven lining'
with open(base+'.glb','rb') as f:
 h=f.read(12);sz,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(sz));assert h[:4]==b'glTF' and not any('uri' in a for k in ('buffers','images') for a in j.get(k,[]))
print('Open hat cavity and internal lining verified; GLB has no external URI or fit-gauge objects.')
