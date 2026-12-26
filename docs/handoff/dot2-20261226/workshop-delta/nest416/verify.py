import bpy,bmesh,math,pathlib,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
P=pathlib.Path(__file__).parent;O=P/'delivery' if (P/'delivery').is_dir() else P
def check_objs(objs,label,kind):
 allv=[];rows=[];trees=[]
 for o in sorted(objs,key=lambda o:o.name):
  m=o.data;m.calc_loop_triangles();vs=[tuple(o.matrix_world@v.co) for v in m.vertices];allv+=vs
  assert all(math.isfinite(x) for v in vs for x in v)
  assert len(m.loop_triangles)>0 and min(t.area for t in m.loop_triangles)>0
  assert len(m.materials)>0 and all(m.materials[p.material_index] is not None for p in m.polygons)
  bm=bmesh.new();bm.from_mesh(m);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-7)
  assert all(e.is_manifold for e in bm.edges),(label,o.name)
  bm.free()
  trees.append(BVHTree.FromPolygons([Vector(v) for v in vs],[tuple(p.vertices) for p in m.polygons],all_triangles=False))
  rows.append(dict(name=o.name,triangles=len(m.loop_triangles),materials=[a.name for a in m.materials],closed_manifold=True))
 def blocked(x,z):
  return any(t.ray_cast(Vector((x,.22,z)),Vector((0,-1,0)),.46)[0] is not None for t in trees)
 # Polygonal mouth with a .16 m clear lower width; sample across its true arch profile.
 N=12;poly=[(-.08,0),(.08,0)]+[(.08*math.cos(i*math.pi/N),.09+.08*math.sin(i*math.pi/N)) for i in range(N+1)]
 def inside(x,z):
  c=False
  for (a,b),(d,e) in zip(poly,poly[1:]+poly[:1]):
   if (b>z)!=(e>z) and x<(d-a)*(z-b)/(e-b)+a:c=not c
  return c
 positive=[];negative=[]
 for z in (.008,.025,.05,.075,.09,.105,.12,.135,.15,.16):
  for i in range(-15,16):
   x=i/200
   if inside(x,z):positive.append((x,z))
   elif abs(x)<.076:negative.append((x,z))
 assert all(not blocked(x,z) for x,z in positive),(label,'blocked clear aperture')
 # A ray 0.5 mm either side of jamb proves 0.16m lower opening at three heights.
 for z in (.025,.05,.075):
  for sign in (-1,1):
   assert not blocked(sign*.0795,z) and blocked(sign*.0805,z),(label,z)
 bounds=[[min(v[i] for v in allv) for i in range(3)],[max(v[i] for v in allv) for i in range(3)]]
 expected=[[-.175,-.10,0],[.175,.1 if kind=='visual' else .095,.25]]
 assert max(abs(x-y) for a,b in zip(bounds,expected) for x,y in zip(a,b))<1e-6,(bounds,expected)
 if kind=='visual':
  assert len(objs)==3 and sum(r['triangles'] for r in rows)<=850
  assert len(set(mat.name for o in objs for mat in o.data.materials))==6
 else:
  assert len(objs)==14 and all(r['triangles']==12 for r in rows)
  # each separate segment convex: all vertices behind each outward face plane.
  for o in objs:
   vs=[o.matrix_world@v.co for v in o.data.vertices]
   for face in o.data.polygons:
    a=o.matrix_world@face.center;n=o.matrix_world.to_3x3()@face.normal
    assert max(n.dot(v-a) for v in vs)<1e-6, o.name
 return dict(label=label,type=kind,triangles=sum(r['triangles'] for r in rows),bounds=bounds,objects=rows,clear_opening_width_m=.16,clear_rays=len(positive),jamb_inside_outside_pairs=6)
bpy.ops.wm.open_mainfile(filepath=str(O/'snowbank-shelter-nest.blend'));objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
a=check_objs([o for o in objs if not o.name.startswith('COL_')],'Blend reopened','visual');b=check_objs([o for o in objs if o.name.startswith('COL_')],'Blend reopened','collision')
def load(name,kind):
 bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/name));objs=[o for o in bpy.context.scene.objects if o.type=='MESH'];return check_objs(objs,name,kind)
c=load('snowbank-shelter-nest.glb','visual');d=load('snowbank-shelter-nest-collision.glb','collision')
(O/'numeric-verification.json').write_text(json.dumps([a,b,c,d],indent=2)+'\n');print('PASS',a['triangles'],a['clear_rays'],b['triangles'],b['clear_rays'])
