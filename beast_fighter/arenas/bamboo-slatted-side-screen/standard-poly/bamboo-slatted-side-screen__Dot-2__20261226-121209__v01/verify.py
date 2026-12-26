import bpy,bmesh,math,pathlib,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
P=pathlib.Path(__file__).parent;O=P/'delivery' if (P/'delivery').is_dir() else P
def check(label,source=False):
 objs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(objs)==1
 o=objs[0];m=o.data;m.calc_loop_triangles();vs=[tuple(o.matrix_world@v.co) for v in m.vertices]
 assert all(math.isfinite(x) for v in vs for x in v)
 assert len(m.loop_triangles)==1264 and min(t.area for t in m.loop_triangles)>0 and len(m.materials)==4
 assert all(m.materials[p.material_index] for p in m.polygons)
 lo=[min(v[i] for v in vs) for i in range(3)];hi=[max(v[i] for v in vs) for i in range(3)]
 assert max(abs(x-y) for x,y in zip(lo,[-1,-.06,0]))<1e-6 and max(abs(x-y) for x,y in zip(hi,[1,.06,1.5]))<1e-6
 left={tuple(round(v[i],6) for i in (1,2)) for v in vs if abs(v[0]+1)<1e-6}
 right={tuple(round(v[i],6) for i in (1,2)) for v in vs if abs(v[0]-1)<1e-6}
 assert left==right and len(left)>0
 # Each module fits exact 2m width, adjacent shifted X±1 -> meet at 0 with no interior overlap.
 assert abs(hi[0]-lo[0]-2)<1e-6
 tree=BVHTree.FromPolygons([Vector(v) for v in vs],[tuple(p.vertices) for p in m.polygons])
 counts=[]
 for row in range(8):
  z=.18+row*(1.14/7)
  for col in range(8):
   x=(col-3.5)*.225;p=(row+col)%2==0
   front=tree.ray_cast(Vector((x,.2,z)),Vector((0,-1,0)),.4)[0]
   back=tree.ray_cast(Vector((x,-.2,z)),Vector((0,1,0)),.4)[0]
   assert front and back and abs(front.y-(.021 if p else .009))<1e-5 and abs(back.y-(-.009 if p else -.021))<1e-5,(row,col,front,back)
   counts.append(dict(row=row,col=col,front=front.y,back=back.y,horizontal_front=p))
 # Gaps between slats and bands: 7*7 true air holes (two directions).
 gaps=0
 for row in range(7):
  z=.18+(row+.5)*(1.14/7)
  for col in range(7):
   x=(col+.5-3.5)*.225
   for side in (-1,1):
    assert tree.ray_cast(Vector((x,side*.2,z)),Vector((0,-side,0)),.4)[0] is None
    gaps+=1
 lums=[]
 for mat in m.materials:
  x=mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value
  lums.append(.2126*x[0]+.7152*x[1]+.0722*x[2])
 ratio=(max(lums)+.05)/(min(lums)+.05);assert ratio<1.55
 shells=None
 if source:
  bm=bmesh.new();bm.from_mesh(m);assert all(e.is_manifold for e in bm.edges)
  n=0;seen=set()
  for v in bm.verts:
   if v in seen:continue
   n+=1;seen.add(v);todo=[v]
   while todo:
    w=todo.pop()
    for e in w.link_edges:
     q=e.other_vert(w)
     if q not in seen:seen.add(q);todo.append(q)
  assert n==20,n;bm.free();shells=n
 return dict(label=label,triangles=len(m.loop_triangles),mesh_count=len(objs),materials=[ma.name for ma in m.materials],bounds=[lo,hi],repeat_pitch_m=2,seam_yz_points=sorted(left),seam_equal=True,source_closed_shells=shells,weave_crossings=counts,all_64_weave_points_both_sides=True,gap_rays=gaps,base_color_relative_luminance=lums,base_color_contrast_ratio=ratio,no_collider=True)
bpy.ops.wm.open_mainfile(filepath=str(O/'bamboo-slatted-side-screen.blend'));a=check('Blend reopened',True)
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'bamboo-slatted-side-screen.glb'));b=check('GLB reimported')
(O/'numeric-verification.json').write_text(json.dumps([a,b],indent=2)+'\n');print('PASS 1264 tris, seam',len(a['seam_yz_points']),'64 crossings,',a['gap_rays'],'clear gap rays, contrast',a['base_color_contrast_ratio'])
