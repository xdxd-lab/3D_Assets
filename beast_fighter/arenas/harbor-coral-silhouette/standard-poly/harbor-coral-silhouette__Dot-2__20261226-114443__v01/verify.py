import bpy,bmesh,math,json,pathlib,colorsys
from mathutils import Vector
from mathutils.bvhtree import BVHTree
P=pathlib.Path(__file__).parent;O=P/'delivery' if (P/'delivery').is_dir() else P
def check(label):
 objs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(objs)==1
 o=objs[0];assert o.name.startswith('Harbor_Coral_Silhouette')
 m=o.data;m.calc_loop_triangles();vs=[tuple(o.matrix_world@v.co) for v in m.vertices]
 assert all(math.isfinite(x) for v in vs for x in v);assert min(t.area for t in m.loop_triangles)>0 and len(m.loop_triangles)<=1050
 assert len(m.materials)==5 and all(m.materials[p.material_index] for p in m.polygons)
 lo=[min(v[j] for v in vs) for j in range(3)];hi=[max(v[j] for v in vs) for j in range(3)]
 assert max(abs(x-y) for x,y in zip(lo,[-.5,-.55,0]))<1e-6,(label,lo)
 assert max(abs(x-y) for x,y in zip(hi,[.5,0,.5]))<1e-6,(label,hi)
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-7);assert all(e.is_manifold for e in bm.edges)
 comps=0;seen=set()
 for vert in bm.verts:
  if vert in seen:continue
  comps+=1;todo=[vert];seen.add(vert)
  while todo:
   vv=todo.pop()
   for e in vv.link_edges:
    q=e.other_vert(vv)
    if q not in seen:seen.add(q);todo.append(q)
 bm.free()
 tree=BVHTree.FromPolygons([Vector(v) for v in vs],[tuple(p.vertices) for p in m.polygons])
 # Reserved clear positive-Y rectangle, vertical rays through entire asset height.
 n=0
 for ix in range(41):
  x=-.5+ix/40
  for iy in range(1,31):
   y=iy*.01;n+=1
   assert tree.ray_cast(Vector((x,y,1)),Vector((0,0,-1)),1.1)[0] is None
 # Positive control inside the base.
 assert tree.ray_cast(Vector((0,-.275,1)),Vector((0,0,-1)),1.1)[0] is not None
 def srgb(x):return 12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055
 matinfo=[]
 for ma in m.materials:
  lin=ma.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value
  rgb=[srgb(x) for x in lin[:3]];sat=colorsys.rgb_to_hsv(*rgb)[1];assert sat<.25,(ma.name,sat)
  matinfo.append(dict(name=ma.name,sRGB=rgb,HSV_saturation=sat))
 return dict(label=label,mesh_count=1,triangles=len(m.loop_triangles),component_shells=comps,closed_manifold_shells=True,bounds=[lo,hi],reserved_positive_y_rays=n,all_clear=True,no_collider=True,materials=matinfo)
bpy.ops.wm.open_mainfile(filepath=str(O/'harbor-coral-silhouette.blend'));a=check('Blend reopened')
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'harbor-coral-silhouette.glb'));b=check('GLB reimported')
assert a['triangles']==b['triangles'] and a['component_shells']==b['component_shells']
(O/'numeric-verification.json').write_text(json.dumps([a,b],indent=2)+'\n');print('PASS',a['triangles'],a['component_shells'],a['reserved_positive_y_rays'])
