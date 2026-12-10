import bpy,bmesh,math,json,struct,os
from mathutils import Vector
def verify():
 s=bpy.context.scene; oo=[o for o in s.objects if o.type=='MESH'];assert {o.name for o in oo}=={'HarborRidgeCap_Saddle','HarborRidgeCap_EndPlate'}
 total=0;pts=[];bounds={}
 for o in oo:
  assert o.location.length<1e-6
  bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-6)
  assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0
  assert len(bm.verts)-len(bm.edges)+len(bm.faces)==2
  bm.free();o.data.calc_loop_triangles()
  vv=[o.matrix_world@v.co for v in o.data.vertices];pts+=vv
  bounds[o.name]=(min(x.x for x in vv),max(x.x for x in vv))
  total+=len(o.data.loop_triangles)
 assert total==260,total
 assert abs(bounds['HarborRidgeCap_Saddle'][1]-bounds['HarborRidgeCap_EndPlate'][0])<1e-6
 deps=bpy.context.evaluated_depsgraph_get()
 def bottom(x,y):
  hit,z,*other=s.ray_cast(deps,Vector((x,y,-1)),Vector((0,0,1)))
  assert hit;return z.z
 for y in (-.18,-.10,0,.10,.18):assert abs(bottom(0,y)-(.136-.60*abs(y)))<1e-5
 assert bottom(.426,0)<.006 and bottom(.387,0)>.13
 dim=[round(max(v[i] for v in pts)-min(v[i] for v in pts),6) for i in range(3)]
 print('VERIFIED',json.dumps({'triangles':total,'dimensions_m':dim,'roof_rise_run':.60,'roof_pitch_deg':round(math.degrees(math.atan(.6)),2),'plate_joint_x_m':.4}))
assert not [im for im in bpy.data.images if im.source=='FILE' and im.filepath and not im.packed_file]
verify()
with open('harbor-roof-ridge-cap.glb','rb') as f:
 magic,ver,size,jslen,kind=struct.unpack('<4s4I',f.read(20)); gltf=json.loads(f.read(jslen))
assert magic==b'glTF' and ver==2 and size==os.path.getsize('harbor-roof-ridge-cap.glb')
assert not any('uri' in e for k in ('buffers','images') for e in gltf.get(k,[]))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.abspath('harbor-roof-ridge-cap.glb'),merge_vertices=True)
verify()

