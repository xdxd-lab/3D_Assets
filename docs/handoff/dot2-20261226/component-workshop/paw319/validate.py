import bpy, math,pathlib,json,struct
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'custard-courier-paw-l.blend'))
p=bpy.data.objects['LeftPaw_WristPivot'];p.data.calc_loop_triangles();assert len(p.data.loop_triangles)==720 and len(p.data.materials)==1
assert (p.location-Vector((-.24,0,.27))).length<1e-6
assert all(math.isfinite(c) for v in p.data.vertices for c in v.co)
fore=bpy.data.objects['QA_ONLY actual forearm 317'];assert fore.hide_render
with bpy.data.libraries.load(str(P.parent/'fore317/delivery/custard-courier-forearm-l.blend'),link=False) as (a,b):b.objects=['LeftForearm_ElbowPivot']
u=b.objects[0];assert len(u.data.vertices)==len(fore.data.vertices)
err=max((v.co-w.co).length for v,w in zip(u.data.vertices,fore.data.vertices));assert err<1e-6
def measure(o):
 k=o.data.shape_keys.key_blocks['Open'];width=[]
 for v in (0,1):
    k.value=v;bpy.context.view_layer.update()
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());width.append(list(e.dimensions))
    assert all(math.isfinite(x) for p in e.data.vertices for x in p.co)
 k.value=0
 return width
orig=measure(p)
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'custard-courier-paw-l.glb'))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(meshes)==1
o=meshes[0];o.data.calc_loop_triangles();assert len(o.data.loop_triangles)==720 and len(o.data.materials)==1
assert (o.location-Vector((-.24,0,.27))).length<1e-6
got=measure(o);assert max(abs(a-b) for x,y in zip(orig,got) for a,b in zip(x,y))<1e-5
with open(O/'custard-courier-paw-l.glb','rb') as f:
 magic,ver,tot=struct.unpack('<4sII',f.read(12));n,typ=struct.unpack('<II',f.read(8));j=json.loads(f.read(n));assert j['meshes'][0]['extras']['targetNames']==['Open'];assert 'COLOR_0' in j['meshes'][0]['primitives'][0]['attributes'];assert j['meshes'][0].get('weights',[0])==[0]
out={'blend_triangles':720,'glb_triangles':720,'blend_materials':1,'glb_materials':1,'glb_meshes':1,'pivot_m':list(o.location),'glb_version':ver,'glb_COLOR_0':True,'morph_target':'Open','blend_relaxed_open_dims':orig,'glb_relaxed_open_dims':got,'prior_forearm_copy_error_m':err}
(O/'validation-model.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
