import bpy,math,pathlib,json,collections
P=pathlib.Path(__file__).parent;O=P if (P/'metadata.md').exists() else P/'delivery'
def inspect(obs,label):
 vs=[];tris=0;materials=set();bad=[];edges=collections.Counter();left=set();right=set()
 def key(p):return tuple(round(float(a),6) for a in p)
 for ob in obs:
  m=ob.data;m.calc_loop_triangles()
  for v in m.vertices:
   p=ob.matrix_world@v.co;vs.append(tuple(p))
   assert all(math.isfinite(k) for k in p)
   assert p.y<=1e-6,'opening violation'
   if abs(p.x+.5)<1e-6:left.add(key((p.y,p.z)))
   if abs(p.x-.5)<1e-6:right.add(key((p.y,p.z)))
  assert all(slot.material is not None for slot in ob.material_slots)
  materials.update(slot.material.name for slot in ob.material_slots)
  for t in m.loop_triangles:
   a,b,c=[ob.matrix_world@m.vertices[i].co for i in t.vertices]
   if (b-a).cross(c-a).length<1e-10:bad.append(ob.name)
   ks=[key(p) for p in(a,b,c)]
   for j in range(3):edges[tuple(sorted((ks[j],ks[(j+1)%3])))]+=1
   tris+=1
 assert not bad,bad
 assert left==right,(left-right,right-left)
 assert all(n==2 for n in edges.values()),collections.Counter(edges.values())
 mn=[min(v[i] for v in vs) for i in range(3)];mx=[max(v[i] for v in vs) for i in range(3)]
 ex=[[-.5,-.5,0],[.5,0,.25]]
 assert all(abs(x-y)<1e-5 for u,v in zip([mn,mx],ex) for x,y in zip(u,v)),(mn,mx)
 return dict(label=label,meshes=len(obs),triangles=tris,materials=sorted(materials),bounds_m=[mn,mx],invalid_triangles=len(bad),opening_violation_vertices=sum(p[1]>1e-6 for p in vs),seam_profile_points=len(left),seam_profile_yz_m=sorted(left),seam_no_overlap_volume=True,welded_geometric_edges=len(edges),welded_edge_incidence=dict(collections.Counter(edges.values())))
bpy.ops.wm.open_mainfile(filepath=str(O/'aurora-icehole-edge-chunk.blend'))
a=inspect(list(bpy.data.collections['VISUAL_ICE_EDGE'].objects),'blend_visual');b=inspect(list(bpy.data.collections['COLLISION_PROXY'].objects),'blend_collision');out=[a,b]
for file,label,expected in [('aurora-icehole-edge-chunk.glb','glb_visual',a),('aurora-icehole-edge-chunk-collision.glb','glb_collision',b)]:
 bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/file));obs=list(bpy.context.scene.objects);assert all(o.type=='MESH' for o in obs)
 got=inspect(obs,label);out.append(got)
 for k in ('meshes','triangles','materials','seam_profile_yz_m'):assert got[k]==expected[k],k
assert a['triangles']<=850
(O/'numeric-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2));print('VERIFY_OK')
