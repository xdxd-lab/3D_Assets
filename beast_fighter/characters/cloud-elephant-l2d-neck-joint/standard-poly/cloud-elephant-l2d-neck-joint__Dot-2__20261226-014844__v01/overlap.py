import bpy,math,json,pathlib
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view
from collections import Counter
P=pathlib.Path(__file__).parent
O=P/'delivery'; O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def rgb(h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
m=bpy.data.materials.new('Mist blue 91ACBF');m.diffuse_color=rgb('91ACBF');m.use_nodes=True
bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=rgb('91ACBF');bs.inputs['Roughness'].default_value=.86;bs.inputs['Specular IOR Level'].default_value=.20
# Hidden collar under both volumes: narrow waist, rounded ends, neutral seam at Z .65.
root=Vector((0,0,.65));N=24;R=12
profile=[(-.069,.035,.035),(-.061,.063,.057),(-.050,.089,.075),(-.037,.107,.090),(-.024,.114,.095),(-.011,.111,.098),(.002,.109,.100),(.016,.110,.101),(.030,.110,.099),(.044,.102,.091),(.056,.083,.078),(.065,.048,.045)]
verts=[];faces=[]
for z,rx,ry in profile:
 for n in range(N):
  a=2*math.pi*n/N;verts.append((rx*1.06*math.cos(a),ry*1.04*math.sin(a),z))
for i in range(R-1):
 for n in range(N):
  q=(n+1)%N;faces.append((i*N+n,i*N+q,(i+1)*N+q,(i+1)*N+n))
bot=len(verts);verts.append((0,0,-.073));top=len(verts);verts.append((0,0,.070))
for n in range(N):
 q=(n+1)%N;faces.extend([(bot,q,n),(top,(R-1)*N+n,(R-1)*N+q)])
mesh=bpy.data.meshes.new('CE_Neck_QuadRings');mesh.from_pydata(verts,[],faces);mesh.update();mesh.materials.append(m)
o=bpy.data.objects.new('CE_Neck_Joint',mesh);s.collection.objects.link(o);o.location=root
for p in mesh.polygons:p.use_smooth=True
o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
mesh.calc_loop_triangles();assert len(mesh.loop_triangles)==576
assert all(n==2 for n in Counter(tuple(sorted((p.vertices[i],p.vertices[(i+1)%len(p.vertices)]))) for p in mesh.polygons for i in range(len(p.vertices))).values())
o.shape_key_add(name='Basis')
params=[('TurnLeft','Z',15),('TurnRight','Z',-15),('TiltLeft','Y',10),('TiltRight','Y',-10)]
for name,ax,deg in params:
 k=o.shape_key_add(name=name);rot=Matrix.Rotation(math.radians(deg),3,ax)
 for i,v in enumerate(verts):
  p=Vector(v);w=max(0,min(1,(p.z+.04)/.09));w=w*w*(3-2*w)
  k.data[i].co=p.lerp(rot@p,w)
o['pivot_m']=list(root);o['live2d_artmesh']='CE_Neck_Joint';o['parameters']='ParamAngleX ±15, ParamAngleZ ±10; morph preview only';o['hidden_overlap_m']=.025
def load_ref(fn):
 bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=str(P/fn))
 a=next(a for a in bpy.context.selected_objects if a.type=='MESH');a.name='QA_ONLY '+fn;a.hide_render=True
 return a
head=load_ref('reference-head.glb');torso=load_ref('reference-torso.glb');bpy.context.view_layer.update()
hmat=head.matrix_world.copy();tmat=torso.matrix_world.copy()
def tree(a):return BVHTree.FromObject(a,bpy.context.evaluated_depsgraph_get())
def inside(a,b,p,d):
 inv=a.matrix_world.inverted();p=inv@p;d=(inv.to_3x3()@Vector(d)).normalized();n=0
 while n<20:
  hit,*_=b.ray_cast(p,d)
  if hit is None:break
  p=hit+d*1e-6;n+=1
 return n%2==1
def set_pose(yaw,tilt):
 for name,ax,deg in params:
  o.data.shape_keys.key_blocks[name].value=max(0,min(1,(yaw if ax=='Z' else tilt)/deg))
 head.matrix_world=Matrix.Translation(root)@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'Y')@Matrix.Translation(-root)@hmat
 bpy.context.view_layer.update()

def interval(obj,b,x,y):
 inv=obj.matrix_world.inverted(); direction=(inv.to_3x3()@Vector((0,0,-1))).normalized(); p=inv@Vector((x,y,1.3)); vals=[]
 for i in range(4):
  hit,*_=b.ray_cast(p,direction)
  if hit is None: break
  vals.append((obj.matrix_world@hit).z);p=hit+direction*1e-6
 return (min(vals),max(vals)) if len(vals)==2 else None
rows=[]
for yaw in range(-15,16,5):
 for tilt in range(-10,11,5):
  set_pose(yaw,tilt);hb=tree(head);tb=tree(torso);nb=tree(o)
  for x in [-.02,0,.02]:
   for y in [-.02,0,.02]:
    a=interval(head,hb,x,y);b=interval(torso,tb,x,y);n=interval(o,nb,x,y)
    assert a and b and n,(yaw,tilt,x,y,a,b,n)
    overlap=lambda u,v:min(u[1],v[1])-max(u[0],v[0])
    rows.append(dict(yaw=yaw,tilt=tilt,x=x,y=y,head_overlap_m=overlap(a,n),torso_overlap_m=overlap(b,n)))
h=min(r["head_overlap_m"] for r in rows);t=min(r["torso_overlap_m"] for r in rows)
assert min(h,t)>=.025
(O/"overlap-depth.json").write_text(json.dumps(dict(min_head_m=h,min_torso_m=t,rows=rows),indent=2))
print("DEPTH",len(rows),h,t)
