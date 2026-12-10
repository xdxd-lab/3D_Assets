import bpy,bmesh,math,json,os,struct
from mathutils import Vector
expected={'PandaEar_OuterShell','PandaEar_InnerInsert'}
def validate():
 objs=[o for o in bpy.context.scene.objects if o.type=='MESH']; assert {o.name for o in objs}==expected
 n=0; bounds=[]
 for o in sorted(objs,key=lambda o:o.name):
  assert o.location.length<1e-6, o.name
  bm=bmesh.new();bm.from_mesh(o.data);assert all(e.is_manifold for e in bm.edges),o.name
  assert bm.calc_volume(signed=True)>0,o.name;bm.free()
  o.data.calc_loop_triangles(); n+=len(o.data.loop_triangles)
  assert len(o.data.materials)==1
  bounds.extend(o.matrix_world@Vector(v) for v in o.bound_box)
 mn=[min(v[i] for v in bounds) for i in range(3)];mx=[max(v[i] for v in bounds) for i in range(3)]
 assert n<=1000;assert abs(mn[2])<1e-5,mn
 print('VALID',json.dumps({'meshes':len(objs),'triangles':n,'dimensions_m':[round(b-a,5) for a,b in zip(mn,mx)]}))
assert not [im for im in bpy.data.images if im.source=='FILE' and im.filepath and not im.packed_file]
validate()
with open('panda-ear.glb','rb') as f:
 magic,ver,size,jslen,kind=struct.unpack('<4s4I',f.read(20)); gltf=json.loads(f.read(jslen))
assert magic==b'glTF' and ver==2 and size==os.path.getsize('panda-ear.glb')
assert not any('uri' in entry for key in ('buffers','images') for entry in gltf.get(key,[]))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.abspath('panda-ear.glb'),merge_vertices=True)
# glTF may split vertex normals; weld coincident positions before topology recheck
for o in bpy.context.scene.objects:
 if o.type=='MESH':
  bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-6);bm.to_mesh(o.data);bm.free()
validate()

