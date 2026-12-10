import bpy,bmesh,math,json,struct,os
from mathutils import Vector
def verify():
 s=bpy.context.scene; oo=[o for o in s.objects if o.type=='MESH'];assert len(oo)==1 and oo[0].name=='ElephantFanEar_Panel'
 o=oo[0];assert o.location.length<1e-6 and len(o.data.materials)==2 and o.rotation_euler.to_quaternion().angle<1e-6
 bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-6)
 assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0
 assert len(bm.verts)-len(bm.edges)+len(bm.faces)==2
 bm.free();o.data.calc_loop_triangles();assert len(o.data.loop_triangles)==864
 ps=[o.matrix_world@v.co for v in o.data.vertices];bounds=[round(max(v[i] for v in ps)-min(v[i] for v in ps),5) for i in range(3)]
 assert abs(min(v.x for v in ps))<1e-6 and min(v.length for v in ps)<.004
 assert max(v.x for v in ps)>.18 and all(v.x>=-1e-6 for v in ps)
 s.view_layers[0].update()
 deps=bpy.context.evaluated_depsgraph_get()
 h=s.ray_cast(deps,Vector((-.12,-.22,.040)),Vector((.098,.018,.010))-Vector((-.12,-.22,.040)))
 assert h[0] and h[4]==o
 print('VERIFIED',json.dumps({'triangles':864,'dimensions_m':bounds,'root_nearest_m':round(min(v.length for v in ps),6)}))
assert not [im for im in bpy.data.images if im.source=='FILE' and im.filepath and not im.packed_file]
verify()
with open('elephant-fan-ear.glb','rb') as f:
 magic,ver,size,jslen,kind=struct.unpack('<4s4I',f.read(20)); gltf=json.loads(f.read(jslen))
assert magic==b'glTF' and ver==2 and size==os.path.getsize('elephant-fan-ear.glb')
assert not any('uri' in e for k in ('buffers','images') for e in gltf.get(k,[]))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.abspath('elephant-fan-ear.glb'),merge_vertices=True)
verify()

