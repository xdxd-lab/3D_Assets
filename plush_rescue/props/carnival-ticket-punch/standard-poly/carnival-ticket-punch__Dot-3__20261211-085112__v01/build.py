import bpy as b,math
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC'
def mat(n,c,r=.48,m=0):
 o=b.data.materials.new(n);o.diffuse_color=(*c,1);o.use_nodes=True;p=o.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m
 return o
iron=mat('Midnight teal steel',(.047,.175,.180),.38,.51);grip=mat('Mulberry handle sleeves',(.213,.056,.109),.65);brass=mat('Brushed warm brass trim',(.53,.30,.086),.32,.58);bg=mat('Neutral slate',(.092,.114,.151))
parts=[]
def mesh(n,v,f,m,bevel=0):
 me=b.data.meshes.new(n);me.from_pydata(v,[],f);me.update();me.materials.append(m)
 o=b.data.objects.new(n,me);s.collection.objects.link(o);parts.append(o)
 b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT')
 if bevel:
  mod=o.modifiers.new('Soft toy edge bevel','BEVEL');mod.width=bevel;mod.segments=1;b.ops.object.modifier_apply(modifier=mod.name)
 o.select_set(False);return o
def prism(n,p,d,m,bv):
 N=len(p);f=[tuple(range(N)),tuple(range(N,2*N))]+[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)]
 return mesh(n,[(x,y,z) for y in (-d/2,d/2) for x,z in p],f,m,bv)
upper=prism('Moving upper punch jaw',[(-.116,.038),(-.076,.037),(-.034,.023),(-.012,.008),(.008,.008),(.022,.016),(.057,.014),(.066,.018),(.066,.027),(.054,.035),(.025,.032),(-.019,.027),(-.075,.050),(-.109,.052),(-.119,.047)],.020,iron,.0017)
lower=prism('Fixed lower punch jaw',[(-.112,-.052),(-.074,-.046),(-.031,-.032),(-.005,-.028),(.029,-.028),(.059,-.021),(.065,-.017),(.065,-.009),(.052,-.008),(.027,-.013),(.006,-.011),(-.011,-.004),(-.033,-.015),(-.078,-.027),(-.113,-.033),(-.122,-.043)],.024,iron,.0014)
gt=prism('Upper plum grip',[(-.122,.038),(-.109,.033),(-.082,.034),(-.065,.043),(-.077,.051),(-.110,.056),(-.122,.051)],.027,grip,.0022)
gb=prism('Lower plum grip',[(-.124,-.045),(-.115,-.055),(-.083,-.050),(-.068,-.041),(-.080,-.029),(-.113,-.029),(-.124,-.036)],.028,grip,.0022)
def lathe(n,N,x,y,prof,m,axis='Y'):
 def v(r,w,a):return (x+r*math.cos(a),w,r*math.sin(a)) if axis=='Y' else (x+r*math.cos(a),y+r*math.sin(a),w)
 rows=[[v(r,w,j*2*math.pi/N) for j in range(N)] for r,w in prof]
 f=[tuple(range(N))]+[(k*N+j,k*N+(j+1)%N,(k+1)*N+(j+1)%N,(k+1)*N+j) for k in range(len(rows)-1) for j in range(N)]+[tuple(range((len(rows)-1)*N,len(rows)*N))]
 return mesh(n,[v for row in rows for v in row],f,m)
pin=lathe('Bronze pivot pin',20,0,0,[(.012,-.014),(.014,-.0115),(.014,.0115),(.012,.014)],brass)
tooth=lathe('Blunt decorative punch tip',12,.049,0,[(.0038,.007),(.005,.011),(.0065,.015),(.0065,.019)],brass,'Z')
root=b.data.objects.new('TICKET_PUNCH_origin',None);s.collection.objects.link(root)
pivot=b.data.objects.new('TICKET_PUNCH_upper_hinge_Y',None);s.collection.objects.link(pivot);pivot.parent=root
for o in (upper,gt,tooth):o.parent=pivot
for o in (lower,gb,pin):o.parent=root
b.ops.mesh.primitive_plane_add(size=10,location=(0,0,-.073));b.context.object.data.materials.append(bg)
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
ctr=(-.029,0,.0)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=.242
for pos,e,sz in [((-.12,-.24,.27),4.0,.23),((.18,-.03,.15),2.3,.15),((.03,.23,.20),3.4,.21)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=e;o.data.size=sz;look(o,ctr)
s.world=b.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.19,.23,.27,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.42
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
cam.location=(.14,-.31,.17);look(cam,ctr)
b.ops.object.select_all(action='DESELECT')
for o in parts+[root,pivot]:o.select_set(True)
b.context.view_layer.objects.active=root
base='/tmp/dot3-punch141/'
b.ops.wm.save_as_mainfile(filepath=base+'carnival-ticket-punch.blend',compress=True);b.ops.export_scene.gltf(filepath=base+'carnival-ticket-punch.glb',use_selection=True,export_format='GLB')
for name,pos in [('front',(-.029,-.40,.037)),('oblique',(.14,-.31,.17))]:
 cam.location=pos;look(cam,ctr);s.render.filepath=base+'raw-'+name+'.png';b.ops.render.render(write_still=True)
