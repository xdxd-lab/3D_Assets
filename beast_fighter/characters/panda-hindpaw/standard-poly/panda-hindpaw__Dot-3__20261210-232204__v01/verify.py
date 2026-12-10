import bpy,bmesh,json,math,struct,os
from mathutils import Vector
def verify():
 meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
 assert set(o.name for o in meshes)=={'PandaHindpaw_Fur','PandaHindpaw_Sole'}
 pts=[o.matrix_world@Vector(v) for o in meshes for v in o.bound_box]
 bounds=[min(v.z for v in pts),[round(max(v[i] for v in pts)-min(v[i] for v in pts),5) for i in range(3)]]
 assert abs(bounds[0])<1e-6 and bounds[1][1]/bounds[1][0]>1.25
 total=0
 for o in meshes:
  assert o.location.length<1e-6 and len(o.data.materials)==1
  bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-6)
  assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0,o.name
  if o.name.endswith('Sole'):
   area=sum(f.calc_area() for f in bm.faces if all(abs((o.matrix_world @ v.co).z)<1e-6 for v in f.verts))
   assert area>.006,area
  bm.free()
  o.data.calc_loop_triangles();total+=len(o.data.loop_triangles)
 assert total<=1000
 print('VERIFIED',json.dumps({'triangles':total,'dimensions_m':bounds[1],'contact_area_m2':round(area,6)}))
assert not [im for im in bpy.data.images if im.source=='FILE' and im.filepath and not im.packed_file]
verify()
with open('panda-hindpaw.glb','rb') as f:
 magic,ver,size,jslen,kind=struct.unpack('<4s4I',f.read(20)); gltf=json.loads(f.read(jslen))
assert magic==b'glTF' and ver==2 and size==os.path.getsize('panda-hindpaw.glb')
assert not any('uri' in e for k in ('buffers','images') for e in gltf.get(k,[]))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.abspath('panda-hindpaw.glb'),merge_vertices=True)
verify()

