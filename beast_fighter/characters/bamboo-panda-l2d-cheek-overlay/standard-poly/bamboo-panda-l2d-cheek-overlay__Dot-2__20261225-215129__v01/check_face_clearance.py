import bpy,math,json,pathlib
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=str(f))
 return [o for o in bpy.context.selected_objects if o.type=='MESH']
cheeks=imp(O/'bamboo-panda-cheeks.glb')
face=[]
for p in ('eye-l.glb','eye-r.glb','brow-l.glb','brow-r.glb','mouth.glb','muzzle.glb'):face+=imp(P/p)
def points(o):
 if o.data.shape_keys:
  return [o.matrix_world@v.co for key in o.data.shape_keys.key_blocks for v in key.data]
 return [o.matrix_world@v.co for v in o.data.vertices]
def bbox(o,angle):
 a=math.radians(angle);x=[v.x*math.cos(a)-v.y*math.sin(a) for v in points(o)];z=[v.z for v in points(o)]
 return [min(x),max(x),min(z),max(z)]
out=[]
for a in (-15,0,15):
 for c in cheeks:
  C=bbox(c,a)
  for f in face:
   F=bbox(f,a)
   gap=max(F[0]-C[1],C[0]-F[1],F[2]-C[3],C[2]-F[3])
   out.append(dict(angle=a,cheek=c.name,face=f.name,conservative_gap_m=gap))
   assert gap>0,(a,c.name,f.name,gap)
(O/'face-clearance.json').write_text(json.dumps(out,indent=2))
print('PASS',len(out),min(x['conservative_gap_m'] for x in out))
