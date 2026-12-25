import bpy,math,json,pathlib
from mathutils import Vector,Matrix
from mathutils.kdtree import KDTree
P=pathlib.Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
def load(f):
 bpy.ops.object.select_all(action='DESELECT')
 bpy.ops.import_scene.gltf(filepath=str(P/f))
 return next(o for o in bpy.context.selected_objects if o.type=='MESH')
l=load('reference-left.glb');r=load('bamboo-panda-ear-r.glb')
bpy.context.view_layer.update()
pL=l.matrix_world.copy();pR=r.matrix_world.copy()
assert abs(l.location.x+.20)<1e-6 and abs(r.location.x-.20)<1e-6
def geom(o): return [o.matrix_world@v.co for v in o.data.vertices]
def mirror(v):return Vector((-v.x,v.y,v.z))
def err(a,b):
 kd=KDTree(len(b))
 for i,p in enumerate(b):kd.insert(p,i)
 kd.balance()
 return max(kd.find(p)[2] for p in a)
def rot(p, x,y): return Matrix.Translation(p)@Matrix.Rotation(math.radians(y),4,'Y')@Matrix.Rotation(math.radians(x),4,'X')@Matrix.Translation(-p)
stats=[]
for x in (-35,-17.5,0,17.5,35):
 for y in (-25,-12.5,0,12.5,25):
  l.matrix_world=rot(pL.translation,x,y)@pL;r.matrix_world=rot(pR.translation,x,-y)@pR;bpy.context.view_layer.update()
  a=[mirror(v) for v in geom(l)];b=geom(r)
  e=max(err(a,b),err(b,a));assert e<1e-6,(x,y,e)
  stats.append({'x':x,'left_y':y,'right_y':-y,'mirror_error_m':e})
l.matrix_world=pL;r.matrix_world=pR;bpy.context.view_layer.update();before=geom(l)
r.matrix_world=rot(pR.translation,35,25)@pR;bpy.context.view_layer.update();after=geom(l)
drift=max((a-b).length for a,b in zip(before,after));assert drift<1e-7
(P/'mirror-check.json').write_text(json.dumps({'poses':stats,'max_error_m':max(s['mirror_error_m'] for s in stats),'left_independent_drift_m':drift},indent=2))
print('PASS',max(s['mirror_error_m'] for s in stats),drift)
