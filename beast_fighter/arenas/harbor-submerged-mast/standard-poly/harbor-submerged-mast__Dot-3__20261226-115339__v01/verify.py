import bpy,math,json,os
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import Counter
O=os.path.dirname(os.path.abspath(__file__))
def inspect(form):
 obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(obs)==10,len(obs)
 root=bpy.data.objects.get('ROOT__seabed_anchor');assert root is not None and root.matrix_world.translation.length<1e-6
 vs=[o.matrix_world@v.co for o in obs for v in o.data.vertices]
 bounds=[[min(p[k] for p in vs),max(p[k] for p in vs)] for k in range(3)];dims=[h-l for l,h in bounds]
 assert all(abs(x-y)<1e-6 for x,y in zip(dims,[.5,.6,2.5])),dims
 assert abs(bounds[2][0])<1e-6 and all(math.isfinite(c) for p in vs for c in p)
 tris=0;mats=set()
 def bvh(o):
  m=o.data;m.calc_loop_triangles()
  return BVHTree.FromPolygons([o.matrix_world@v.co for v in m.vertices],[list(t.vertices) for t in m.loop_triangles],all_triangles=True)
 mast=next(o for o in obs if o.name.startswith('Mast__jagged'))
 b=bvh(mast); contacts={}
 for o in obs:
  m=o.data;m.calc_loop_triangles();tris+=len(m.loop_triangles)
  assert len(m.loop_triangles)>0 and len(m.materials)>0
  assert all(t.area>1e-9 for t in m.loop_triangles),(form,o.name)
  assert all(p.material_index<len(m.materials) for p in m.polygons)
  mats.update(x.name for x in m.materials)
  e=Counter()
  for t in m.loop_triangles:
   pts=[tuple(round(c,6) for c in m.vertices[i].co) for i in t.vertices]
   for q,r in zip(pts,pts[1:]+pts[:1]):e[tuple(sorted((q,r)))]+=1
  assert set(e.values())=={2},(form,o.name,Counter(e.values()))
  if o!=mast:contacts[o.name]=len(b.overlap(bvh(o)))
  assert 'collision' not in o.name.lower()
 assert tris<=1300 and len(mats)==5,(tris,mats)
 assert contacts['Yardarm__broken_ends']>0 and contacts['Mast__lower_stump']>0
 assert contacts['Hemp__three_turn_lashing']>0
 # Rope tail contacts lashing or yard; may not touch shaft.
 tail=next(o for o in obs if o.name.startswith('Hemp__loose'))
 yard=next(o for o in obs if o.name.startswith('Yardarm'))
 lash=next(o for o in obs if o.name.startswith('Hemp__three'))
 tail_attach=len(bvh(tail).overlap(bvh(yard)))+len(bvh(tail).overlap(bvh(lash)))
 assert tail_attach>0,(form,tail_attach)
 return {'format':form,'dimensions_m':dims,'bounds_m':bounds,'triangles':tris,'mesh_count':len(obs),'materials':sorted(mats),'root_xyz_m':list(root.matrix_world.translation),'coordinate_welded_closed_shells':True,'shaft_contact_triangle_pairs':contacts,'tail_contact_triangle_pairs':tail_attach,'collision_mesh_count':0}
bpy.ops.wm.open_mainfile(filepath=O+'/harbor-submerged-mast.blend');r1=inspect('blend')
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=O+'/harbor-submerged-mast.glb');r2=inspect('glb')
with open(O+'/qa-results.json','w') as f:json.dump([r1,r2],f,indent=2)
print(json.dumps([r1,r2],indent=2));print('VERIFY_OK')
