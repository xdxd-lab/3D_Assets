import bpy,math,os,json
from collections import Counter
from mathutils import Vector
from mathutils.bvhtree import BVHTree
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def mesh(o):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();v=[e.matrix_world@p.co for p in m.vertices];t=[tuple(f.vertices) for f in m.loop_triangles];e.to_mesh_clear()
 assert all(math.isfinite(a) for p in v for a in p)
 assert all((v[b]-v[a]).cross(v[c]-v[a]).length>1e-12 for a,b,c in t),o.name
 def key(p):return tuple(round(a,6) for a in p)
 edges=Counter(tuple(sorted((key(v[a]),key(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]));assert all(n==2 for n in edges.values()),(o.name,Counter(edges.values()))
 return v,t
def bounds(P):return [[min(p[i] for p in P),max(p[i] for p in P)] for i in range(3)]
R={}
for kind in ('blend','glb','collision'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':bpy.ops.wm.open_mainfile(filepath=os.path.abspath('starlane-marble-pilaster.blend'))
 else:bpy.ops.import_scene.gltf(filepath=os.path.abspath('starlane-marble-pilaster'+('-collision' if kind=='collision' else '')+'.glb'))
 obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];P=[];T=[];mats=set()
 assert len(obs)==(1 if kind=='collision' else 5)
 for o in obs:
  v,t=mesh(o);T.extend(tuple(len(P)+i for i in f) for f in t);P+=v;mats.update(m.name for m in o.data.materials if m)
 b=bounds(P);assert max(abs(x-y) for x,y in zip(sum(b,[]),[-.4,.4,-.4,.4,0,4]))<1e-5,(kind,b)
 assert len(T)<=950
 if kind=='collision':assert len(T)==12 and obs[0].name.startswith('COL')
 else:assert len(mats)==4 and all(not o.name.startswith(('QA','COL')) for o in obs)
 B=BVHTree.FromPolygons(P,T,all_triangles=True)
 # Same footprint at base and cap; sample across chamfer-safe common area.
 matched=[];errors=[]
 for i in range(39):
  for k in range(39):
   x=-.38+.02*i;y=-.38+.02*k
   p,*_=B.ray_cast(Vector((x,y,-1)),Vector((0,0,1)),5.2);q,*_=B.ray_cast(Vector((x,y,5)),Vector((0,0,-1)),5.2)
   assert p and q and abs(p.z)<1e-5 and abs(q.z-4)<1e-5,(kind,x,y,p,q)
   errors.append(max(abs(p.z),abs(q.z-4)));matched.append((x,y))
 # Repeated modules along 4m bays never intersect AABB; wall back is -0.4.
 clearance=4-(b[0][1]-b[0][0]);assert clearance>=3.19999
 R[kind]={'meshes':len(obs),'triangles':len(T),'vertices':len(P),'materials':len(mats),'bounds':b,'seam_samples':len(matched),'max_seam_error_m':max(errors),'4m_bay_horizontal_gap_m':clearance}
json.dump(R,open('readback.json','w'),indent=2);print('VERIFY_OK',R)
