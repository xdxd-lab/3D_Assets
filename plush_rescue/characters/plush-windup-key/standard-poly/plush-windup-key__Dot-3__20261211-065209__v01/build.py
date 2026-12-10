import bpy as b,math
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC'
def mat(n,c,r=.45,m=0):
 o=b.data.materials.new(n);o.diffuse_color=(*c,1);o.use_nodes=True
 p=o.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m
 return o
bronze=mat('Antique honey brass',(.50,.263,.066),.31,.59)
edge=mat('Polished gold bevel',(.64,.39,.113),.27,.67)
core=mat('Blued bronze shaft',(.123,.18,.204),.36,.54)
bg=mat('Studio graphite',(.094,.119,.152))
def mesh(n,v,f,mats,idx):
 me=b.data.meshes.new(n);me.from_pydata(v,[],f);me.update()
 for m in mats:me.materials.append(m)
 for q,i in zip(me.polygons,idx):q.material_index=i
 o=b.data.objects.new(n,me);s.collection.objects.link(o)
 b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');o.select_set(False)
 return o
def annular(x):
 N=18;pts=[(.0205,-.073),(.030,-.073),(.033,-.070),(.033,-.058),(.030,-.055),(.0205,-.055),(.0185,-.058),(.0185,-.070)]
 v=[]
 for r,y in pts:
  for j in range(N):
   a=j*2*math.pi/N;v.append((x+.96*r*math.cos(a),y,.026+1.04*r*math.sin(a)))
 f=[(k*N+j,k*N+(j+1)%N,((k+1)%len(pts))*N+(j+1)%N,((k+1)%len(pts))*N+j) for k in range(len(pts)) for j in range(N)]
 return mesh('Ring',v,f,[bronze,edge],[int(k in (1,3,5,7)) for k in range(len(pts)) for j in range(N)])
l,r=annular(-.044),annular(.044)
p=[(-.018,.008),(.018,.008),(.021,.020),(.018,.041),(.011,.047),(-.011,.047),(-.018,.041),(-.021,.020)]
N=len(p);f=[tuple(range(N)),tuple(range(N,2*N))]+[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)]
key=mesh('Double-loop winding handle',[(x,y,z) for y in (-.0715,-.0565) for x,z in p],f,[bronze,edge],[0]*len(f))
for o in (l,r):
 b.context.view_layer.objects.active=key
 m=key.modifiers.new('Fused ring joint','BOOLEAN');m.operation='UNION';m.solver='EXACT';m.object=o;b.ops.object.modifier_apply(modifier=m.name);b.data.objects.remove(o,do_unlink=True)
def shaft():
 N=12;rings=[(.0065,0),(.008,-.003),(.008,-.014),(.013,-.015),(.014,-.020),(.011,-.024),(.011,-.051),(.016,-.054),(.016,-.062),(.012,-.064)]
 v=[(r*math.cos(j*2*math.pi/N),y,.026+r*math.sin(j*2*math.pi/N)) for r,y in rings for j in range(N)]
 f=[tuple(range(N))]+[(k*N+j,k*N+(j+1)%N,(k+1)*N+(j+1)%N,(k+1)*N+j) for k in range(len(rings)-1) for j in range(N)]+[tuple(range((len(rings)-1)*N,len(rings)*N))]
 return mesh('Separate insertion shaft',v,f,[core,edge],[0]+[int(k in (2,3,6,8)) for k in range(len(rings)-1) for j in range(N)]+[0])
stem=shaft()
root=b.data.objects.new('KEY_insertion_axis_Y',None);s.collection.objects.link(root);root.location.z=.026;b.context.view_layer.update()
for o in (key,stem):
 w=o.matrix_world.copy();o.parent=root;o.matrix_world=w
root['insertion_diameter_mm']=16
b.ops.mesh.primitive_plane_add(size=10,location=(0,0,-.034));b.context.object.data.materials.append(bg)
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
ctr=(0,-.041,.026)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=.214
for pos,e,sz in [((-.17,-.22,.26),3.2,.20),((.12,.08,.14),2.2,.15),((.025,.28,.21),2.6,.22)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=e;o.data.size=sz;look(o,ctr)
s.world=b.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.19,.23,.27,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.39
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
cam.location=(.27,-.24,.12);look(cam,ctr)
b.ops.object.select_all(action='DESELECT');root.select_set(True)
for o in (key,stem):o.select_set(True)
b.context.view_layer.objects.active=root
for o in s.objects:
 if o.parent is None:o.location.z-=.026
b.context.view_layer.update();ctr=(0,-.041,0)
base='/tmp/dot3-key133/'
b.ops.wm.save_as_mainfile(filepath=base+'plush-windup-key.blend',compress=True);b.ops.export_scene.gltf(filepath=base+'plush-windup-key.glb',use_selection=True,export_format='GLB')
for name,pos in [('front',(0,-.40,.054)),('oblique',(.27,-.24,.12))]:
 cam.location=Vector(pos)-Vector((0,0,.026));look(cam,ctr);s.render.filepath=base+'raw-'+name+'.png';b.ops.render.render(write_still=True)
