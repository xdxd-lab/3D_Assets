import bpy,math,pathlib,json
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from collections import Counter
P=pathlib.Path(__file__).parent;O=P/'delivery';out={}
for fmt in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if fmt=='blend':bpy.ops.wm.open_mainfile(filepath=str(O/'cloud-seat-cushion.blend'))
 else:bpy.ops.import_scene.gltf(filepath=str(O/'cloud-seat-cushion.glb'))
 objs=[a for a in bpy.context.scene.objects if a.type=='MESH'];assert len(objs)==1;o=objs[0]
 bpy.context.view_layer.update();e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();v=[e.matrix_world@a.co for a in m.vertices];t=[tuple(q.vertices) for q in m.loop_triangles];e.to_mesh_clear()
 assert len(t)==880 and len(o.data.materials)==2 and all(mat is not None for mat in o.data.materials)
 assert all(math.isfinite(a) for q in v for a in q) and all((v[b]-v[a]).cross(v[c]-v[a]).length>1e-12 for a,b,c in t)
 def key(p):return tuple(round(x,6) for x in p)
 ed=Counter(tuple(sorted((key(v[a]),key(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]));assert all(n==2 for n in ed.values())
 dims=[max(p[i] for p in v)-min(p[i] for p in v) for i in range(3)];assert all(abs(a-b)<1e-6 for a,b in zip(dims,(.42,.36,.09)))
 assert o.location.length<1e-6
 B=BVHTree.FromPolygons(v,t,all_triangles=True)
 c,_,_,_=B.ray_cast(Vector((0,0,.2)),Vector((0,0,-1)));assert abs(c.z-.056)<1e-6
 rows=[]
 for k in range(40):
  a=2*math.pi*k/40;x=.135*math.cos(a);y=.115*math.sin(a);q,*_=B.ray_cast(Vector((x,y,.2)),Vector((0,0,-1)))
  assert q is not None and q.z-c.z>.012,(k,q,c)
  rows.append(dict(angle_deg=k*9,z_m=q.z,recess_from_centre_m=q.z-c.z))
 contact=set(key(q) for q in v if abs(q.z)<1e-6);assert len(contact)==41
 for q in contact:assert abs(q[0])<.19 and abs(q[1])<.155
 ground=[]
 # replace on centred seat: 11 vertical insertion offsets, 3 planes of sample
 for h in [i*.01 for i in range(11)]:
  zs=[q.z+h for q in v];assert min(zs)>=-1e-6
  ground.append(dict(lift_m=h,bottom_m=min(zs),seat_contact_vertices=len(contact) if h==0 else 0))
 # flat base area and no penetration, 21x17 interior ray grid.
 sample=0;maxz=0
 for i in range(-10,11):
  for j in range(-8,9):
   x=i*.01;y=j*.01;q,*_=B.ray_cast(Vector((x,y,-.2)),Vector((0,0,1)));assert q is not None and abs(q.z)<1e-6
   sample+=1;maxz=max(maxz,abs(q.z))
 out[fmt]=dict(triangles=len(t),vertices=len(v),material_count=len(o.data.materials),dimensions_m=dims,pivot=list(o.location),center_height_m=c.z,max_height_m=max(q.z for q in v),recess_m=max(q.z for q in v)-c.z,rim_rows=rows,flat_seat_contact_vertices=len(contact),contact_checks=sample,max_contact_deviation_m=maxz,ground=ground)
json.dump(out,open(O/'readback.json','w'),indent=2)
print('PASS',[(k,v['triangles'],v['dimensions_m'],v['recess_m'],min(r['recess_from_centre_m'] for r in v['rim_rows']),v['contact_checks']) for k,v in out.items()])
