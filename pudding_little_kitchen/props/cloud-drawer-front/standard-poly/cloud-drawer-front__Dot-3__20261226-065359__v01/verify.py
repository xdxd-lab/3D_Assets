import bpy, math, os, json
from collections import Counter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R={}
def mesh(o):
 dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);m=e.to_mesh();m.calc_loop_triangles()
 vs=[e.matrix_world@v.co for v in m.vertices];ts=[tuple(t.vertices) for t in m.loop_triangles];e.to_mesh_clear()
 assert all(math.isfinite(a) for v in vs for a in v)
 assert all((vs[b]-vs[a]).cross(vs[c]-vs[a]).length>1e-12 for a,b,c in ts),o.name
 def key(p):return tuple(round(a,6) for a in p)
 edges=Counter(tuple(sorted((key(vs[a]),key(vs[b])))) for t in ts for a,b in zip(t,t[1:]+t[:1]))
 assert all(v==2 for v in edges.values()), (o.name,Counter(edges.values()))
 return vs,ts
def bound(P):return [[min(p[i] for p in P),max(p[i] for p in P)] for i in range(3)]
for kind in ['blend','glb']:
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':bpy.ops.wm.open_mainfile(filepath=os.path.abspath('cloud-drawer-front.blend'))
 else:bpy.ops.import_scene.gltf(filepath=os.path.abspath('cloud-drawer-front.glb'))
 s=bpy.context.scene;obs=[o for o in s.objects if o.type=='MESH'];assert len(obs)==3;assert all(not o.name.startswith('QA') for o in obs)
 root=bpy.data.objects.get('DrawerSlide_Y');assert root and all(o.parent==root for o in obs)
 print('root action',root.animation_data,[(a.name,tuple(a.frame_range)) for a in bpy.data.actions])
 assert root.animation_data is not None
 start=round(min(a.frame_range[0] for a in bpy.data.actions));end=round(max(a.frame_range[1] for a in bpy.data.actions));assert end-start==48
 rows=[];tris=0;vert=0;mat=set()
 for fr in range(start,end+1):
  s.frame_set(fr);bpy.context.view_layer.update()
  pos=root.matrix_world.translation
  expected=.18*(1-abs(fr-start-24)/24)
  assert abs(pos.y-expected)<1e-5 and abs(pos.x)<1e-7 and abs(pos.z)<1e-7,(kind,fr,pos,expected)
  P=[];tri=0;v=0
  for o in obs:
   vs,ts=mesh(o);P+=vs;tri+=len(ts);v+=len(vs);mat.update(m.name for m in o.data.materials if m)
  b=bound(P);dims=[hi-lo for lo,hi in b]
  assert max(abs(d-e) for d,e in zip(dims,(.45,.04,.22)))<1e-5,(kind,dims)
  assert tri<=900
  assert b[0][0]>=-.227 and b[0][1]<=.227 and b[2][0]>=-.112 and b[2][1]<=.112
  # AABB of accompanying drawer box fixture stays inside aperture and ahead of rear wall.
  rear=pos.y-.288;assert rear>=-.3525
  rows.append({'frame':fr,'position_y':pos.y,'bounds':b,'min_aperture_clearance_m':min(b[0][0]+.227,.227-b[0][1],b[2][0]+.112,.112-b[2][1]),'rear_clearance_m':rear+.3525})
  tris=tri;vert=v
 assert len(mat)==3
 R[kind]={'mesh_count':len(obs),'materials':len(mat),'triangles':tris,'vertices':vert,'closed_bounds':rows[0]['bounds'],'pose_checks':rows}
json.dump(R,open('readback.json','w'),indent=2);print('VERIFY_OK',[(k,v['triangles'],v['vertices'],v['closed_bounds'],min(r['min_aperture_clearance_m'] for r in v['pose_checks'])) for k,v in R.items()])
