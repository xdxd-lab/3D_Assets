import bpy,math,os,json
from collections import Counter
from mathutils import Vector
from mathutils.bvhtree import BVHTree
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def mesh(o):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();v=[e.matrix_world@p.co for p in m.vertices];t=[tuple(f.vertices) for f in m.loop_triangles];e.to_mesh_clear()
 assert all(math.isfinite(a) for p in v for a in p);assert all((v[b]-v[a]).cross(v[c]-v[a]).length>1e-12 for a,b,c in t),o.name
 def key(p):return tuple(round(a,6) for a in p)
 edges=Counter(tuple(sorted((key(v[a]),key(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]));assert all(n==2 for n in edges.values()),(o.name,Counter(edges.values()))
 return v,t
R={}
for kind in ('blend','glb','collision'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':bpy.ops.wm.open_mainfile(filepath=os.path.abspath('dune-sandstone-road-socket.blend'))
 else:bpy.ops.import_scene.gltf(filepath=os.path.abspath('dune-sandstone-road-socket'+('-collision' if kind=='collision' else '')+'.glb'))
 obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];P=[];T=[];mats=set();assert len(obs)==(5 if kind=='collision' else 3)
 for o in obs:
  v,t=mesh(o);T.extend(tuple(len(P)+i for i in f) for f in t);P+=v;mats.update(m.name for m in o.data.materials if m)
 b=[[min(p[i] for p in P),max(p[i] for p in P)] for i in range(3)];assert max(abs(x-y) for x,y in zip(sum(b,[]),[-.6,.6,0,.6,0,.5]))<1e-5,(kind,b)
 assert len(T)<=800
 if kind=='collision':assert len(T)==60 and all(o.name.startswith('COL') for o in obs)
 else:assert len(mats)==4 and all(not o.name.startswith(('QA','COL')) for o in obs)
 B=BVHTree.FromPolygons(P,T,all_triangles=True)
 # 200 mm square post footprint, with neutral and +/-10 mm planar offset.
 floor=[];offset=[(0,0),(.01,0),(-.01,0),(0,.01),(0,-.01),(.01,.01),(-.01,-.01),(.01,-.01),(-.01,.01)]
 for dx,dy in offset:
  for i in range(21):
   for j in range(21):
    x=-.1+.01*i+dx;y=.2+.01*j+dy
    q,*_=B.ray_cast(Vector((x,y,.65)),Vector((0,0,-1)),.75)
    assert q and abs(q.z-.21)<1e-5,(kind,x,y,q)
    floor.append(q.z)
 side=[]
 for z in (.25,.35,.45):
  for a in range(4):
   direction=Vector((math.cos(math.pi*a/2),math.sin(math.pi*a/2),0))
   for i in range(21):
    tangent=Vector((-direction.y,direction.x,0))
    o=Vector((0,.3,z))+tangent*(-.10+.01*i)
    q,_,_,dist=B.ray_cast(o,direction,.2);assert q and abs(dist-.12)<1e-5,(kind,z,a,i,q,dist)
    side.append(dist-.1)
 seam=[]
 for i in range(43):
  for k in range(24):
   x=-.42+.02*i;z=.012+.02*k
   p,*_=B.ray_cast(Vector((x,-1,z)),Vector((0,1,0)),2)
   q,*_=B.ray_cast(Vector((x,1.6,z)),Vector((0,-1,0)),2)
   assert p and q and abs(p.y)<1e-5 and abs(q.y-.6)<1e-5,(kind,x,z,p,q)
   seam.append(max(abs(p.y),abs(q.y-.6)))
 clearance=min(3.65+b[0][0]-3,-3-(-3.65+b[0][1]));assert clearance>.04999
 R[kind]={'meshes':len(obs),'triangles':len(T),'vertices':len(P),'materials':len(mats),'bounds':b,'floor_samples':len(floor),'floor_max_error_m':max(abs(x-.21) for x in floor),'side_samples':len(side),'neutral_post_clearance_m':min(side),'offset_min_guaranteed_clearance_m':min(side)-.01,'seam_samples':len(seam),'max_seam_error_m':max(seam),'road_margin_m':clearance}
json.dump(R,open('readback.json','w'),indent=2);print('VERIFY_OK',R)
