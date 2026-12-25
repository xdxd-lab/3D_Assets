import bpy,pathlib,json,math
from mathutils import Vector,Matrix
from mathutils.kdtree import KDTree
P=pathlib.Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(fn):
 bpy.ops.import_scene.gltf(filepath=str(P/fn));return next(o for o in bpy.context.selected_objects if o.type=='MESH')
l=imp('aurora-bear-upper-arm-l.glb');r=imp('delivery/aurora-bear-upper-arm-r.glb');bpy.context.view_layer.update()
def pts(o):return [o.matrix_world@v.co for v in o.data.vertices]
def mirror(p):return Vector((-p.x,p.y,p.z))
def dist(A,B):
 kd=KDTree(len(B))
 for i,p in enumerate(B):kd.insert(p,i)
 kd.balance();return max(kd.find(p)[2] for p in A)
L=pts(l);R=pts(r)
err=max(dist(R,[mirror(p) for p in L]),dist([mirror(p) for p in L],R));assert err<1e-6
rows=[]
lp=l.matrix_world.copy();rp=r.matrix_world.copy()
for deg in range(-30,31,2):
 r.matrix_world=Matrix.Translation(rp.translation)@Matrix.Rotation(math.radians(deg),4,"Y")@Matrix.Translation(-rp.translation)@rp;bpy.context.view_layer.update()
 assert max((a-b).length for a,b in zip(L,pts(l)))<1e-8
 # Compare pose by applying mirrored left rotation around actual left pivot.
 desired=[mirror(lp.translation+Matrix.Rotation(math.radians(-deg),3,'Y')@(p-lp.translation)) for p in L]
 R=pts(r);e=max(dist(R,desired),dist(desired,R));assert e<1e-6
 elbow=rp.translation+Matrix.Rotation(math.radians(deg),3,"Y")@Vector((.045,0,-.17));assert abs((elbow-r.location).length-math.sqrt(.045**2+.17**2))<1e-6
 rows.append({'angle_y_deg':deg,'mirror_err_m':e,'elbow_world':list(elbow),'left_unchanged':True})
(P/'delivery/mirror.json').write_text(json.dumps({'neutral_bidirectional_max_m':err,'poses':rows},indent=2));print('PASS',err,max(x['mirror_err_m'] for x in rows))
