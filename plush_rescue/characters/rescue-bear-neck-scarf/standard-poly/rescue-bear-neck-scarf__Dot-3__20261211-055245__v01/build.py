import bpy as b,math
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC'
def mat(n,c):
 m=b.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=.78;p.inputs['Sheen Weight'].default_value=.22
 return m
rust=mat('Persimmon wool',(.44,.087,.031));van=mat('Warm oat stripe',(.76,.50,.245));shade=mat('Burnt umber hem',(.22,.042,.022));bg=mat('Slate studio',(.09,.116,.15))
parts=[]
def mesh(n,v,f,mi):
 me=b.data.meshes.new(n);me.from_pydata(v,[],f);me.update()
 for m in (rust,van,shade):me.materials.append(m)
 for q,k in zip(me.polygons,mi):q.material_index=k;q.use_smooth=True
 o=b.data.objects.new(n,me);s.collection.objects.link(o);parts.append(o)
 b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');o.select_set(False)
 return o
N=32
profile=[(0,-.020),(0,.021),(.006,.027),(.019,.026),(.026,.018),(.028,.007),(.028,.002),(.025,-.006),(.022,-.019),(.007,-.027)]
v=[]
for e,z in profile:
 for j in range(N):
  t=j*2*math.pi/N
  puff=(.0015*math.cos(5*t)+.0009*math.sin(9*t))*e/.028
  v.append(((.107+e+puff)*math.cos(t),(.092+e+puff)*math.sin(t),z+.004*math.cos(2*t+.5)+.0025*math.sin(3*t)))
f=[(k*N+j,k*N+(j+1)%N,((k+1)%len(profile))*N+(j+1)%N,((k+1)%len(profile))*N+j) for k in range(len(profile)) for j in range(N)]
mesh('Scarf neck wrap',v,f,[([2,0,2,0,0,1,0,0,2,2][k]) for k in range(len(profile)) for j in range(N)])
rows=[(.028,-.113,.014,.023),(.028,-.121,-.011,.025),(.031,-.132,-.036,.026),(.041,-.136,-.067,.030),(.053,-.139,-.097,.031),(.062,-.147,-.119,.032),(.064,-.149,-.126,.032),(.069,-.153,-.137,.031),(.070,-.153,-.143,.030),(.072,-.153,-.149,.029)]
sec=[(-1,0),(-.76,-.0045),(0,-.0065),(.76,-.0045),(1,0),(.76,.004),(0,.0048),(-.76,.004)]
v=[]
for i,(x,y,z,w) in enumerate(rows):
 for u,d in sec:v.append((x+u*w,y+d+.006*u,.007*u*i/9+z))
k=len(sec);sides=[];m=[]
for i in range(len(rows)-1):
 for j in range(k):
  sides.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j));m.append(1 if i in (5,7) else 2 if i==8 else 0)
start=tuple(range(k));end=tuple(range((len(rows)-1)*k,len(rows)*k))
o=mesh('Separate hanging cloth tail',v,sides+[start,end],m+[0,2]);o.data.polygons[-1].use_smooth=False;o.data.polygons[-2].use_smooth=False
root=b.data.objects.new('SCARF_center_neck_datum',None);s.collection.objects.link(root)
root['nominal_inner_XY_mm']=[214,184]
for o in parts:o.parent=root
b.ops.mesh.primitive_plane_add(size=12,location=(0,0,-.179));b.context.object.data.materials.append(bg)
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
ctr=(0,-.01,-.045)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=.397
for pos,e,sz in [((-.26,-.33,.40),7.8,.26),((.39,-.07,.23),5.6,.31),((.025,.33,.31),8,.38)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=e;o.data.size=sz;look(o,ctr)
s.world=b.data.worlds.new('Studio soft fill');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.21,.25,.29,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.44
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
cam.location=(.34,-.52,.27);look(cam,ctr)
b.ops.object.select_all(action='DESELECT');root.select_set(True)
for o in parts:o.select_set(True)
b.context.view_layer.objects.active=root
base='/tmp/dot3-scarf129/'
b.ops.wm.save_as_mainfile(filepath=base+'rescue-bear-neck-scarf.blend',compress=True);b.ops.export_scene.gltf(filepath=base+'rescue-bear-neck-scarf.glb',use_selection=True,export_format='GLB')
for name,pos in [('front',(0,-.65,.075)),('oblique',(.34,-.52,.27))]:
 cam.location=pos;look(cam,ctr);s.render.filepath=base+'raw-'+name+'.png';b.ops.render.render(write_still=True)
