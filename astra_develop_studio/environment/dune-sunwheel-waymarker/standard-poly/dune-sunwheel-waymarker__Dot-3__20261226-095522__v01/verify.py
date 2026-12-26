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
def combined(obs):
 P=[];T=[]
 for o in obs:
  v,t=mesh(o);T.extend(tuple(len(P)+i for i in f) for f in t);P+=v
 return P,T
def bounds(P):return [[min(p[i] for p in P),max(p[i] for p in P)] for i in range(3)]
R={}
for kind in ('blend','glb','face','collision'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':bpy.ops.wm.open_mainfile(filepath=os.path.abspath('dune-sunwheel-waymarker.blend'))
 else:bpy.ops.import_scene.gltf(filepath=os.path.abspath({'glb':'dune-sunwheel-waymarker.glb','face':'direction-face.glb','collision':'dune-sunwheel-waymarker-collision.glb'}[kind]))
 obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];P,T=combined(obs);b=bounds(P);assert len(T)<=1100
 if kind=='collision':
  assert len(obs)==1 and len(T)==12 and obs[0].name.startswith('COL')
 elif kind=='face':
  assert len(obs)==2;root=bpy.data.objects['DirectionFace_Pivot'];assert root.matrix_world.translation.length<1e-7
  assert all(o.parent==root for o in obs);assert max(abs(x-y) for x,y in zip(sum(b,[]),[-.218,.218,0,.045,-.218,.218]))<1e-5
 else:
  assert len(obs)==6 and all(not o.name.startswith(('QA','COL')) for o in obs)
  assert len({m.name for o in obs for m in o.data.materials if m})==4
  root=bpy.data.objects['DirectionFace_Pivot'];assert (root.matrix_world.translation-Vector((0,.045,1.2))).length<1e-6
  movers=[o for o in obs if o.parent==root];assert len(movers)==2
  fixed=[o for o in obs if o not in movers];v,t=combined(fixed);B=BVHTree.FromPolygons(v,t,all_triangles=True)
  # Sample inner aperture across three depths through the bezel, using only fixed geometry.
  gaps=[]
  for y in (.050,.058,.065):
   for i in range(144):
    rad=math.tau*i/144;d=Vector((math.cos(rad),0,math.sin(rad)));p,_,_,dist=B.ray_cast(Vector((0,y,1.2)),d,.49);assert p and dist>.218
    gaps.append(dist-.218)
  support=[]
  for i in range(8):
   for a in range(72):
    r=.024*i;angle=math.tau*a/72;p,*_=B.ray_cast(Vector((r*math.cos(angle),.10,1.2+r*math.sin(angle))),Vector((0,-1,0)),.20)
    assert p and abs(p.y-.045)<1e-5
    support.append(p.y)
  rows=[]
  for ang in range(0,361,15):
   root.rotation_mode='XYZ';root.rotation_euler.y=math.radians(ang);bpy.context.view_layer.update();q,t=combined(movers)
   rr=max(math.hypot(x.x,x.z-1.2) for x in q);assert rr<=.21801
   arrow=next(o for o in movers if o.name.startswith('Gold direction arrow'));av,_=mesh(arrow)
   target=Vector((.171*math.sin(math.radians(ang)),.09,1.2+.171*math.cos(math.radians(ang))))
   assert min((p-target).length for p in av)<1e-5
   rows.append({'angle_deg':ang,'face_max_radius':rr,'conservative_clearance_m':min(gaps)-max(0,rr-.218)})
  root.rotation_euler.y=0;bpy.context.view_layer.update()
  root.location.y+=.25;bpy.context.view_layer.update();q,_=combined(movers);assert min(p.y for p in q)>.29
  R[kind]={'aperture_rays':len(gaps),'support_rays':len(support),'min_clearance_m':min(gaps),'rotations':rows,'removal_clearance_m':min(p.y for p in q)-max(p.y for p in v)}
 if kind!='face':assert max(abs(x-y) for x,y in zip(sum(b,[]),[-.4,.4,-.125,.125,0,1.6]))<1e-5,(kind,b)
 R.setdefault(kind,{}).update({'triangles':len(T),'vertices':len(P),'meshes':len(obs),'bounds':b})
json.dump(R,open('readback.json','w'),indent=2)
print('VERIFY_OK',[(k,v['triangles'],v['vertices'],v.get('min_clearance_m')) for k,v in R.items()])
