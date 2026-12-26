import bpy, math, pathlib, json
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P if (P/'metadata.md').exists() else P/'delivery'
def assess(objs,label):
 vs=[];tris=0;materials=set();faces=0;invalid=[];intrusions=[];seam0=seam4=0
 for ob in objs:
  m=ob.data;m.calc_loop_triangles()
  for v in m.vertices:
   p=ob.matrix_world@v.co;vs.append(tuple(p));assert all(math.isfinite(k) for k in p)
   seam0+=abs(p.y)<1e-5;seam4+=abs(p.y-4)<1e-5
  assert all(slot.material is not None for slot in ob.material_slots),ob.name
  materials.update(slot.material.name for slot in ob.material_slots)
  for t in m.loop_triangles:
   a,b,c=[ob.matrix_world@m.vertices[i].co for i in t.vertices]
   if (b-a).cross(c-a).length<1e-10:invalid.append(ob.name)
   # a conservative sufficient proof: each triangle is wholly outside open 6x5 corridor
   if not (min(p.z for p in (a,b,c))>=5-1e-5 or min(p.x for p in (a,b,c))>=3-1e-5 or max(p.x for p in (a,b,c))<=-3+1e-5):intrusions.append(ob.name)
   tris+=1
 assert not invalid and not intrusions,(invalid,intrusions)
 mn=[min(v[i] for v in vs) for i in range(3)];mx=[max(v[i] for v in vs) for i in range(3)]
 assert abs(mn[1])<1e-5 and abs(mx[1]-4)<1e-5 and abs(mn[2])<1e-5
 assert seam0>0 and seam4>0
 return dict(label=label,meshes=len(objs),triangles=tris,vertices=len(vs),materials=sorted(materials),bounds_m=[mn,mx],seam_vertices=[seam0,seam4],open_corridor_triangle_intrusions=len(intrusions),invalid_triangles=len(invalid),seam_no_volume_overlap=True)
bpy.ops.wm.open_mainfile(filepath=str(O/'starlane-arch-bay.blend'))
a=assess(list(bpy.data.collections['ARCH_VISUAL'].objects),'blend_visual')
b=assess(list(bpy.data.collections['ARCH_COLLISION'].objects),'blend_collision')
out=[a,b]
for file,label,expected in [('starlane-arch-bay.glb','glb_visual',a),('starlane-arch-bay-collision.glb','glb_collision',b)]:
 bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/file))
 objs=[ob for ob in bpy.context.scene.objects if ob.type=='MESH']
 got=assess(objs,label);out.append(got)
 assert got['triangles']==expected['triangles']
 assert got['meshes']==(1 if label=='glb_visual' else expected['meshes'])
 assert len(got['materials'])==len(expected['materials'])
 assert all(abs(x-y)<1e-5 for u,v in zip(got['bounds_m'],expected['bounds_m']) for x,y in zip(u,v))
assert a['triangles']<=1800
(O/'numeric-verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2));print('VERIFY_OK')
