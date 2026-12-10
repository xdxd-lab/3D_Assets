import bpy,bmesh,math,json,struct,os
from mathutils import Vector
def verify():
 s=bpy.context.scene; oo=[o for o in s.objects if o.type=='MESH'];assert len(oo)==1 and oo[0].name=='PandaEyeMark_Patch'
 o=oo[0];assert o.location.length<1e-6 and len(o.data.materials)==1
 bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-6)
 assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0
 assert len(bm.verts)-len(bm.edges)+len(bm.faces)==0
 bm.free();o.data.calc_loop_triangles();assert len(o.data.loop_triangles)==960
 ps=[o.matrix_world@v.co for v in o.data.vertices];bounds=[round(max(v[i] for v in ps)-min(v[i] for v in ps),5) for i in range(3)]
 eq=[v.y-(.105-math.sqrt(.105**2-v.x*v.x-v.z*v.z)) for v in ps]
 assert min(eq)>-.0038 and max(eq)<1e-6 and sum(abs(e)<1e-6 for e in eq)>=192
 deps=bpy.context.evaluated_depsgraph_get()
 for x,z in [(-.003,.007),(.002,.005),(0,.012)]:assert not s.ray_cast(deps,Vector((x,-.1,z)),Vector((0,1,0)))[0]
 assert s.ray_cast(deps,Vector((.024,-.1,.005)),Vector((0,1,0)))[0]
 print('VERIFIED',json.dumps({'triangles':960,'dimensions_m':bounds,'back_fit_radius_m':.105,'thickness_max_m':round(-min(eq),5)}))
assert not [im for im in bpy.data.images if im.source=='FILE' and im.filepath and not im.packed_file]
verify()
with open('panda-eye-mark.glb','rb') as f:
 magic,ver,size,jslen,kind=struct.unpack('<4s4I',f.read(20)); gltf=json.loads(f.read(jslen))
assert magic==b'glTF' and ver==2 and size==os.path.getsize('panda-eye-mark.glb')
assert not any('uri' in e for k in ('buffers','images') for e in gltf.get(k,[]))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.abspath('panda-eye-mark.glb'),merge_vertices=True)
verify()

