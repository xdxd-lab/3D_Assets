import bpy,bmesh,math,pathlib,json
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery' if (P/'delivery').is_dir() else P
def check(label,source=False):
 objs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(objs)==1
 o=objs[0];m=o.data;m.calc_loop_triangles();vs=[tuple(o.matrix_world@v.co) for v in m.vertices]
 assert all(math.isfinite(x) for v in vs for x in v)
 assert len(m.loop_triangles)==940 and min(t.area for t in m.loop_triangles)>0 and len(m.materials)==5,(len(m.loop_triangles),len(m.materials))
 assert all(m.materials[p.material_index] for p in m.polygons)
 lo=[min(v[i] for v in vs) for i in range(3)];hi=[max(v[i] for v in vs) for i in range(3)]
 assert max(abs(x-y) for x,y in zip(lo,[-.35,-.175,-.35]))<1e-6 and max(abs(x-y) for x,y in zip(hi,[.35,.175,0]))<1e-6,(lo,hi)
 ztop=[v for v in vs if abs(v[2])<1e-6];assert len(ztop)>0
 assert all(abs(v[0])>=.275-1e-6 and v[1]<=-.125+1e-6 for v in ztop)
 assert all(v[2]<=1e-6 for v in vs)
 shells=None
 if source:
  bm=bmesh.new();bm.from_mesh(m);assert all(e.is_manifold for e in bm.edges)
  seen=set();shells=0
  for v in bm.verts:
   if v in seen:continue
   shells+=1;seen.add(v);todo=[v]
   while todo:
    w=todo.pop()
    for e in w.link_edges:
     q=e.other_vert(w)
     if q not in seen:seen.add(q);todo.append(q)
  assert shells==9,shells;bm.free()
 return dict(label=label,triangles=len(m.loop_triangles),mesh_count=len(objs),materials=[ma.name for ma in m.materials],bounds=[lo,hi],dimensions=[b-a for a,b in zip(lo,hi)],floor_z=0,all_vertices_at_or_below_floor=True,only_mount_shoes_touch_floor=True,mounting_planes=[-.175,0],source_closed_shells=shells,no_collider=True)
bpy.ops.wm.open_mainfile(filepath=str(O/'cloud-terrace-edge-rope.blend'));a=check('Blend reopened',True)
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'cloud-terrace-edge-rope.glb'));b=check('GLB reimported')
(O/'numeric-verification.json').write_text(json.dumps([a,b],indent=2)+'\n');print('PASS',a,b)
