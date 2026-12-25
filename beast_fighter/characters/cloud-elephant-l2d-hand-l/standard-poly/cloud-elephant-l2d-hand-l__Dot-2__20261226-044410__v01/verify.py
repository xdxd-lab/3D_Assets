import bpy,math,pathlib,json,struct
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery'
def check(label):
 obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(obs)==1;o=obs[0];o.data.calc_loop_triangles();assert len(o.data.loop_triangles)==720 and len(o.data.materials)==1
 assert (o.location-Vector((-.26,0,.27))).length<1e-6
 assert all(math.isfinite(c) for v in o.data.vertices for c in v.co)
 assert all(p.area>0 for p in o.data.polygons)
 k=o.data.shape_keys.key_blocks['Open'];dims=[]
 for v in (0,1):
  k.value=v;bpy.context.view_layer.update();ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh();pts=[ev.matrix_world@p.co for p in me.vertices]
  dims.append([max(p[i] for p in pts)-min(p[i] for p in pts) for i in range(3)]);assert all(math.isfinite(c) for p in pts for c in p);ev.to_mesh_clear()
 assert dims[1][0]>dims[0][0]*1.15
 k.value=0
 return {'name':o.name,'triangles':720,'materials':1,'pivot_m':list(o.location),'neutral_open_dimensions_m':dims}
bpy.ops.wm.open_mainfile(filepath=str(O/'cloud-elephant-hand-l.blend'));a=check('blend')
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'cloud-elephant-hand-l.glb'));b=check('glb')
assert max(abs(x-y) for p,q in zip(a['neutral_open_dimensions_m'],b['neutral_open_dimensions_m']) for x,y in zip(p,q))<1e-5
raw=(O/'cloud-elephant-hand-l.glb').read_bytes();length,typ=struct.unpack_from('<II',raw,12);j=json.loads(raw[20:20+length]);assert j['meshes'][0]['extras']['targetNames']==['Open'];assert 'COLOR_0' in j['meshes'][0]['primitives'][0]['attributes']
(O/'readback.json').write_text(json.dumps({'blend':a,'glb':b,'morph':'Open','vertex_color':True},indent=2));print('PASS',a,b)
