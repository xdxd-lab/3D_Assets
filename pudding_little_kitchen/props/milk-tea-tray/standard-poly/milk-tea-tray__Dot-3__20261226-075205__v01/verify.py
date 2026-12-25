import bpy,math,os,json
from collections import Counter
from mathutils import Vector
from mathutils.bvhtree import BVHTree
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def mesh(o):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();v=[e.matrix_world@p.co for p in m.vertices];t=[tuple(f.vertices) for f in m.loop_triangles];e.to_mesh_clear()
 assert all(math.isfinite(a) for p in v for a in p);assert all((v[b]-v[a]).cross(v[c]-v[a]).length>1e-12 for a,b,c in t),o.name
 def key(p):return tuple(round(a,6) for a in p)
 edges=Counter(tuple(sorted((key(v[a]),key(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]));assert all(n==2 for n in edges.values()),o.name
 return v,t
R={}
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':bpy.ops.wm.open_mainfile(filepath=os.path.abspath('milk-tea-tray.blend'))
 else:bpy.ops.import_scene.gltf(filepath=os.path.abspath('milk-tea-tray.glb'))
 obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];root=bpy.data.objects.get('Tray_Origin');assert root and root.matrix_world.translation.length<1e-7 and len(obs)==3 and all(o.parent==root for o in obs) and all(not o.name.startswith('QA') for o in obs)
 P=[];T=[];verts=0;tri=0;mats=set()
 for o in obs:
  v,t=mesh(o);T.extend(tuple(len(P)+i for i in f) for f in t);P.extend(v);verts+=len(v);tri+=len(t);mats.update(m.name for m in o.data.materials if m)
 b=[[min(p[i] for p in P),max(p[i] for p in P)] for i in range(3)];assert max(abs(x-y) for x,y in zip(sum(b,[]),[-.18,.18,-.125,.125,0,.031]))<1e-5
 assert tri<=850 and len(mats)==2
 B=BVHTree.FromPolygons(P,T,all_triangles=True)
 seats=[]
 for x in (-.08,.08):
  rr=[];support=[];off=[(0,0)]+[(.002*math.cos(i*math.pi/4),.002*math.sin(i*math.pi/4)) for i in range(8)]
  for dx,dy in off:
   # Sample all boundary/interior rings of a flat 80 mm cup bottom. 
   points=[(0,0)]+[(r*math.cos(i*math.tau/72),r*math.sin(i*math.tau/72)) for r in (.01,.02,.03,.04) for i in range(72)]
   for qx,qy in points:
    loc,no,ix,dist=B.ray_cast(Vector((x+dx+qx,dy+qy,.08)),Vector((0,0,-1)),.1)
    assert loc and abs(loc.z-.014)<1e-6,(kind,x,dx,dy,qx,qy,loc)
    support.append(loc.z)
   for z in (.016,.020,.023):
    for i in range(72):
     d=Vector((math.cos(i*math.tau/72),math.sin(i*math.tau/72),0))
     loc,no,ix,dist=B.ray_cast(Vector((x+dx,dy,z)),d,.07)
     assert loc and dist>.04,(kind,x,dx,dy,z,i,dist)
     rr.append(dist)
  seats.append({'center':[x,0,.014],'cup_radius':.04,'tested_offsets':len(off),'support_rays':len(support),'support_min_z':min(support),'support_max_z':max(support),'radial_rays':len(rr),'min_radial_clearance_m':min(rr)-.04})
 R[kind]={'meshes':3,'vertices':verts,'triangles':tri,'materials':len(mats),'bounds':b,'seats':seats}
json.dump(R,open('readback.json','w'),indent=2);print('VERIFY_OK',R)
