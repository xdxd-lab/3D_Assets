import bpy as b,math
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC'
def mat(n,c,r=.77):
 m=b.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Sheen Weight'].default_value=.24
 return m
felt=mat('Dried sage velour',(.139,.324,.267))
rim=mat('Dark folded binding',(.051,.147,.131))
back=mat('Pale muslin backing',(.53,.48,.35))
thread=mat('Honey repair thread',(.70,.40,.103))
bg=mat('Warm slate',(.102,.116,.152))
parts=[]
def make(n,rows,mats,mi):
 N=len(rows[0]);T=(len(rows)-1)*N
 f=[tuple(range(N))]+[(k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i) for k in range(len(rows)-1) for i in range(N)]+[tuple(range(T,T+N))]
 me=b.data.meshes.new(n);me.from_pydata([p for ring in rows for p in ring],[],f);me.update()
 for m in mats:me.materials.append(m)
 for poly,i in zip(me.polygons,mi):poly.material_index=i
 o=b.data.objects.new(n,me);s.collection.objects.link(o);parts.append(o)
 b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');o.select_set(False)
 return o
N=32
rows=[]
for rx,ry,z in [(.057,.038,0),(.061,.042,.0015),(.061,.042,.0038),(.0585,.0395,.0057),(.0555,.0365,.0063)]:
 row=[]
 for j in range(N):
  a=j*2*math.pi/N
  c=math.cos(a);t=math.sin(a)
  row.append((rx*math.copysign(abs(c)**.46,c),ry*math.copysign(abs(t)**.46,t),z))
 rows.append(row)
make('Rounded velour patch with flat muslin back',rows,[felt,rim,back],[2]+[2]*N+[1]*N+[1]*N+[0]*N+[0])
def tack(name,x,y,ax,ay,bump):
 tangent=Vector((ax,ay,0)).normalized();side=Vector((-tangent.y,tangent.x,0))
 rows=[]
 for d,z,r in [(-.006,.0061,.00070),(-.0035,.00775+bump,.00100),(0,.00815+bump,.00110),(.0035,.00775+bump,.00100),(.006,.0061,.00070)]:
  c=Vector((x+tangent.x*d,y+tangent.y*d,z))
  rows.append([c+r*(side*math.cos(j*2*math.pi/7)+Vector((0,0,math.sin(j*2*math.pi/7)))) for j in range(7)])
 return make(name,rows,[thread],[0]*30)
for i,(sx,sy) in enumerate([(-1,-1),(-1,1),(1,-1),(1,1)],1):
 tack('Corner %d tack A'%i,sx*.045,sy*.026,.80,.60,0)
 tack('Corner %d tack B'%i,sx*.045,sy*.026,.72,-.70,.0011)
root=b.data.objects.new('PATCH_center_muslin_datum_Z0',None);s.collection.objects.link(root)
for o in parts:o.parent=root
b.ops.mesh.primitive_plane_add(size=10,location=(0,0,-.007));b.context.object.data.materials.append(bg)
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
ctr=(0,0,.003)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=.158
for pos,e,sz in [((-.14,-.15,.18),1.35,.15),((.15,-.01,.17),.9,.12),((.025,.16,.14),1.45,.16)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=e;o.data.size=sz;look(o,ctr)
s.world=b.data.worlds.new('Soft studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.19,.23,.28,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.38
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
cam.location=(.105,-.18,.18);look(cam,ctr)
b.ops.object.select_all(action='DESELECT');root.select_set(True)
for o in parts:o.select_set(True)
b.context.view_layer.objects.active=root
base='/tmp/dot3-patch135/'
b.ops.wm.save_as_mainfile(filepath=base+'rescue-patch-kit.blend',compress=True);b.ops.export_scene.gltf(filepath=base+'rescue-patch-kit.glb',use_selection=True,export_format='GLB')
for name,pos in [('front',(0,-.002,.28)),('oblique',(.105,-.18,.18))]:
 cam.location=pos;look(cam,ctr);s.render.filepath=base+'raw-'+name+'.png';b.ops.render.render(write_still=True)
