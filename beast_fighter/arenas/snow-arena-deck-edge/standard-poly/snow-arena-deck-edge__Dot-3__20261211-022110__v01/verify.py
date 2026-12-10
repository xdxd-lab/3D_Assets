import bpy,bmesh,math,json,struct,os
from mathutils import Vector
def verify():
 s=bpy.context.scene;oo=[o for o in s.objects if o.type=='MESH'];assert {o.name for o in oo}=={'SnowDeck_WalkableTop','SnowDeck_LayeredIceEdge'}
 total=0;pts=[]
 for o in oo:
  assert o.location.length<1e-6
  bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-6)
  assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0
  assert len(bm.verts)-len(bm.edges)+len(bm.faces)==2
  bm.free();o.data.calc_loop_triangles();total+=len(o.data.loop_triangles)
  vv=[o.matrix_world@v.co for v in o.data.vertices];pts+=vv
  def end(x):return {(round(p.y,5),round(p.z,5)) for p in vv if abs(p.x-x)<1e-6}
  assert end(0)==end(2) and len(end(0))>=5
  assert min(p.x for p in vv)>=-1e-6 and max(p.x for p in vv)<=2.000001
 assert total==124,total
 deps=bpy.context.evaluated_depsgraph_get()
 for x in (.001,.5,1,1.5,1.999):
  for y in (-.60,0,.68):
   hit,p,normal,*_=s.ray_cast(deps,Vector((x,y,1)),Vector((0,0,-1)))
   assert hit and abs(p.z)<1e-6 and normal.z>.99
 dim=[round(max(v[i] for v in pts)-min(v[i] for v in pts),6) for i in range(3)]
 print('VERIFIED',json.dumps({'triangles':total,'dimensions_m':dim,'snap_step_m':2,'seam_edge_sets_match':True}))
assert not [im for im in bpy.data.images if im.source=='FILE' and im.filepath and not im.packed_file]
verify()
with open('snow-arena-deck-edge.glb','rb') as f:
 magic,ver,size,jslen,kind=struct.unpack('<4s4I',f.read(20));gltf=json.loads(f.read(jslen))
assert magic==b'glTF' and ver==2 and size==os.path.getsize('snow-arena-deck-edge.glb')
assert not any('uri' in e for k in ('buffers','images') for e in gltf.get(k,[]))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.abspath('snow-arena-deck-edge.glb'),merge_vertices=True)
verify()

