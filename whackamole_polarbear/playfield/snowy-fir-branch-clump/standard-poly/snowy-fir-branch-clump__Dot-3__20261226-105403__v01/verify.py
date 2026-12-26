import bpy, math, json, os
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import Counter
O=os.path.dirname(os.path.abspath(__file__))
def inspect(label):
 obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
 assert len(obs)==15,(label,len(obs))
 vs=[o.matrix_world@v.co for o in obs for v in o.data.vertices]
 dims=[max(p[a] for p in vs)-min(p[a] for p in vs) for a in range(3)]
 assert max(abs(x-y) for x,y in zip(dims,[.9,.55,.4]))<1e-6,dims
 assert all(math.isfinite(c) for p in vs for c in p)
 tris=0; mats=set(); snowobs=[]; greens=[]
 for o in obs:
  m=o.data;m.calc_loop_triangles();tris+=len(m.loop_triangles)
  assert len(m.loop_triangles)>0 and len(m.materials)>0
  assert all(t.area>1e-10 for t in m.loop_triangles),(label,o.name)
  assert all(p.material_index<len(m.materials) for p in m.polygons)
  mats.update(x.name for x in m.materials)
  e=Counter()
  for t in m.loop_triangles:
   pts=[tuple(round(c,6) for c in m.vertices[i].co) for i in t.vertices]
   for q,r in zip(pts,pts[1:]+pts[:1]):e[tuple(sorted((q,r)))]+=1
  assert set(e.values())=={2},(label,o.name,Counter(e.values()))
  if o.name.startswith('Snow_Cap'):snowobs.append(o)
  if o.name.startswith('Needles'):greens.append(o)
 assert tris<=900 and len(snowobs)==len(greens)==7 and len(mats)==4
 orig=bpy.data.objects.get('ROOT__branch_attachment')
 assert orig is not None and orig.matrix_world.translation.length<1e-6
 root=next(o for o in obs if o.name.startswith('Branch_Root'))
 rootverts=[root.matrix_world@v.co for v in root.data.vertices]
 assert min(v.x for v in rootverts)<1e-5
 # Independent caps must overlap the corresponding needles without hiding the whole spray.
 def bvh(o):
  m=o.data;m.calc_loop_triangles()
  return BVHTree.FromPolygons([o.matrix_world@v.co for v in m.vertices],[list(t.vertices) for t in m.loop_triangles],all_triangles=True)
 contacts=[]
 for s,g in zip(sorted(snowobs,key=lambda o:o.name),sorted(greens,key=lambda o:o.name)):
  overlaps=len(bvh(s).overlap(bvh(g)));assert overlaps>0,(label,s.name)
  contacts.append(overlaps)
 return {'format':label,'dimensions_m':dims,'triangles':tris,'objects':len(obs),'materials':sorted(mats),'snow_objects':len(snowobs),'snow_needle_triangle_intersection_pairs':contacts,'root_xyz_m':list(orig.matrix_world.translation),'root_min_x_m':min(v.x for v in rootverts),'closed_welded_edges':True,'zero_area_triangles':0}
bpy.ops.wm.open_mainfile(filepath=O+'/snowy-fir-branch-clump.blend')
r1=inspect('blend')
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=O+'/snowy-fir-branch-clump.glb')
r2=inspect('glb')
assert r1['triangles']==r2['triangles']
with open(O+'/qa-results.json','w') as f:json.dump([r1,r2],f,indent=2)
print(json.dumps([r1,r2],indent=2));print('VERIFY_OK')
