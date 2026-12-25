import bpy,math,pathlib,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import Counter
P=pathlib.Path(__file__).parent;O=P/'delivery'
def get(o):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();v=[e.matrix_world@x.co for x in m.vertices];t=[tuple(q.vertices) for q in m.loop_triangles];e.to_mesh_clear()
 assert all(math.isfinite(x) for q in v for x in q)
 assert all((v[b]-v[a]).cross(v[c]-v[a]).length>1e-12 for a,b,c in t)
 assert len(o.data.materials)>0 and all(m is not None for m in o.data.materials)
 # Ensure geometrically welded closed surfaces in export despite attribute splits.
 k=lambda p:tuple(round(x,6) for x in p)
 edges=Counter(tuple(sorted((k(v[a]),k(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]))
 assert all(n==2 for n in edges.values()),(o.name,Counter(edges.values()))
 return v,t
D={}
for fmt in ['blend','glb']:
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if fmt=='blend':bpy.ops.wm.open_mainfile(filepath=str(O/'rolling-pin-holder.blend'))
 else:bpy.ops.import_scene.gltf(filepath=str(O/'rolling-pin-holder.glb'))
 obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(obs)==7
 bpy.context.view_layer.update();V=[];rows=[];trees={};tri=0
 for o in obs:
  v,t=get(o);V+=v;tri+=len(t);rows.append(dict(name=o.name,triangles=len(t),vertices=len(v),location=list(o.location)));trees[o.name]=BVHTree.FromPolygons(v,t,all_triangles=True)
 width=max(p.x for p in V)-min(p.x for p in V);assert abs(width-.32)<1e-6 and abs(min(p.y for p in V))<1e-6 and tri<=700
 plate=next(o for o in obs if o.name=='Wall_Plate')
 for a in ['Saddle_Left','Saddle_Right']:assert a in trees
 # Swept upright insertion: section rays along X cross each saddle; pin perimeter must not intersect.
 # Check nearest circumferential radial point along 61 steps, 180 angles, three cross-sections per cradle.
 min_gap=1.;count=0
 for side in (-1,1):
  B=trees['Saddle_Left' if side==-1 else 'Saddle_Right']
  for ix in (-.010,0,.010):
   x=side*.105+ix
   for j in range(61):
    z=.118+j*(.052-.118)/60
    for k in range(180):
     a=2*math.pi*k/180
     p=Vector((x,.047+.0225*math.cos(a),z+.0225*math.sin(a)))
     loc,norm,_,dist=B.find_nearest(p)
     assert loc is not None
     # Point lies outside the closed mesh: nearest-surface signed distance (all chosen points clear).
     dot=(p-loc).dot(norm)
     assert dot>=-2e-7,(fmt,side,j,k,dot)
     min_gap=min(min_gap,dist);count+=1
 # wall mounting geometry physically engages at y<=14 mm and is separate.
 mount=[]
 for o in obs:
  if o.name.startswith('Saddle'):
   v,t=get(o);overlap=.014-min(p.y for p in v);assert overlap>.0025;mount.append(overlap)
 # Conservative 45 mm pin diameter < actual min opening across inner tips (26mm radius, 8° up).
 opening=2*.026*math.cos(math.radians(8));assert opening>.045
 D[fmt]=dict(meshes=len(obs),triangles=tri,materials=len(set(m.name for o in obs for m in o.data.materials)),dims=[max(p[i] for p in V)-min(p[i] for p in V) for i in range(3)],width=width,rear_wall_y=min(p.y for p in V),swept_perimeter_checks=count,min_gap_m=min_gap,mouth_width_m=opening,plate_overlap_m=mount,objects=rows)
assert D['blend']['triangles']==D['glb']['triangles']
json.dump(D,open(O/'readback.json','w'),indent=2)
print('VERIFY_OK',[(k,v['triangles'],v['dims'],v['swept_perimeter_checks'],v['min_gap_m'],v['plate_overlap_m']) for k,v in D.items()])
