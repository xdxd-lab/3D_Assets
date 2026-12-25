import bpy,json,math,os
from mathutils import Vector
from collections import Counter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def load(name):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(name))
 obs=[o for o in bpy.context.selected_objects if o.type=='MESH'];assert len(obs)==1
 o=obs[0];bpy.context.view_layer.update();m=o.data;m.calc_loop_triangles()
 vs=[o.matrix_world@v.co for v in m.vertices]
 colors=[tuple(round(float(x),6) for x in v.diffuse_color) for v in m.materials]
 return o.location.copy(),vs,m.loop_triangles.__len__(),colors
lp,lv,lt,lmat=load('cloud-elephant-ear-l.glb');rp,rv,rt,rmat=load('cloud-elephant-ear-r.glb')
assert len(lv)==len(rv) and lt==rt==704 and lmat==rmat
mirror=lambda v:Vector((-v.x,v.y,v.z))
def key(v):return tuple(round(float(x),6) for x in v)
a=Counter(key(mirror(v)) for v in lv);b=Counter(key(v) for v in rv)
assert a==b,(len(a-b),len(b-a))
# Measure nearest reflected counterpart even if importer vertex ordering differs.
err=max(min((mirror(v)-q).length for q in rv) for v in lv);pe=(mirror(lp)-rp).length
assert max(err,pe)<.000001
r=dict(vertices=len(rv),triangles=rt,max_mirror_error_m=err,pivot_error_m=pe,material_rgba_linear=rmat,pivot_m=list(rp))
json.dump(r,open('mirror-check.json','w'),indent=2);print('MIRROR_OK',r)
