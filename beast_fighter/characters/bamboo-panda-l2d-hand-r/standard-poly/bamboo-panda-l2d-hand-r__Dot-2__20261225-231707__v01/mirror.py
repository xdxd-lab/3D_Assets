import bpy,math,pathlib,json,struct
from mathutils import Vector,Matrix
from mathutils.kdtree import KDTree
P=pathlib.Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=str(P/f));return next(o for o in bpy.context.selected_objects if o.type=='MESH')
l=imp('hand-l.glb');r=imp('delivery/bamboo-panda-paw-r.glb')
def point(o):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();v=[e.matrix_world@v.co for v in m.vertices];e.to_mesh_clear();return v
def cols(o):
 a=o.data.color_attributes.active_color;return [list(x.color) for x in a.data] if a.domain=='POINT' else {o.data.loops[i].vertex_index:list(c.color) for i,c in enumerate(a.data)}
def color(o,i):
 a=o.data.color_attributes.active_color
 if a.domain=='POINT':return list(a.data[i].color)
 return next(list(a.data[k].color) for k,lp in enumerate(o.data.loops) if lp.vertex_index==i)
def kd(v):
 t=KDTree(len(v))
 for i,p in enumerate(v):t.insert(p,i)
 t.balance();return t
def reflect(p):return Vector((-p.x,p.y,p.z))
L0=point(l);R0=point(r);k=kd(R0);ce=max(max(abs(a-b) for a,b in zip(color(l,i),color(r,k.find(reflect(v))[1]))) for i,v in enumerate(L0));assert ce<.005,ce
out=[]
for w in [i/10 for i in range(11)]:
 l.data.shape_keys.key_blocks['Open'].value=w;r.data.shape_keys.key_blocks['Open'].value=w;bpy.context.view_layer.update()
 L=[reflect(p) for p in point(l)];R=point(r);a=kd(L);b=kd(R);err=max(max(a.find(p)[2] for p in R),max(b.find(p)[2] for p in L));assert err<1e-6
 out.append(dict(weight=w,mirror_error_m=err))
l.data.shape_keys.key_blocks['Open'].value=0;bpy.context.view_layer.update();initial=point(l);r.data.shape_keys.key_blocks['Open'].value=1;bpy.context.view_layer.update();assert max((a-b).length for a,b in zip(initial,point(l)))<1e-8
raw=(P/'delivery/bamboo-panda-paw-r.glb').read_bytes();n,typ=struct.unpack_from('<II',raw,12);j=json.loads(raw[20:20+n]);assert j['meshes'][0]['extras']['targetNames']==['Open'];assert 'COLOR_0' in j['meshes'][0]['primitives'][0]['attributes']
(P/'delivery/mirror-check.json').write_text(json.dumps(dict(poses=out,vertex_color_max_error=ce,left_independent=True),indent=2))
print('PASS',ce,max(x['mirror_error_m'] for x in out))
