import bpy,bmesh,math,json,struct,os
from mathutils import Vector
def verify():
 s=bpy.context.scene; oo=[o for o in s.objects if o.type=='MESH'];assert len(oo)==1 and oo[0].name=='ElephantTrunk_Curved'
 o=oo[0];assert o.location.length<1e-6 and len(o.data.materials)==2 and o.rotation_euler.to_quaternion().angle<1e-6
 bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-6)
 assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0
 assert len(bm.verts)-len(bm.edges)+len(bm.faces)==2
 rootarea=sum(f.calc_area() for f in bm.faces if all(abs((o.matrix_world@v.co).y)<1e-6 for v in f.verts))
 assert .004<rootarea<.0045,rootarea
 bm.free();o.data.calc_loop_triangles();assert len(o.data.loop_triangles)==956
 ps=[o.matrix_world@v.co for v in o.data.vertices];bounds=[round(max(v[i] for v in ps)-min(v[i] for v in ps),5) for i in range(3)]
 assert abs(max(v.y for v in ps))<1e-6
 s.view_layers[0].update(); deps=bpy.context.evaluated_depsgraph_get()
 def hit(x,z):
  return s.ray_cast(deps,Vector((x,-.4,z)),Vector((0,1,0)))[0]
 assert hit(.112,-.059) and hit(.026,-.117) and not hit(.068,-.052)
 print('VERIFIED',json.dumps({'triangles':956,'dimensions_m':bounds,'root_contact_m2':round(rootarea,7)}))
assert not [im for im in bpy.data.images if im.source=='FILE' and im.filepath and not im.packed_file]
verify()
with open('elephant-trunk.glb','rb') as f:
 magic,ver,size,jslen,kind=struct.unpack('<4s4I',f.read(20)); gltf=json.loads(f.read(jslen))
assert magic==b'glTF' and ver==2 and size==os.path.getsize('elephant-trunk.glb')
assert not any('uri' in e for k in ('buffers','images') for e in gltf.get(k,[]))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.abspath('elephant-trunk.glb'),merge_vertices=True)
verify()

