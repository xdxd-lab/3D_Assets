import bpy as b,math
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC'
def mat(n,c,r=.49,m=0):
 o=b.data.materials.new(n);o.diffuse_color=(*c,1);o.use_nodes=True;p=o.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m
 return o
bronze=mat('Oxidized golden brass',(.333,.175,.059),.37,.62)
rim=mat('Polished coupling rim',(.48,.29,.113),.32,.68)
grip=mat('Moss green grip',(.066,.239,.16),.61,.15)
shade=mat('Dark brass bore',(.166,.079,.033),.56,.57)
bg=mat('Slate studio',(.085,.114,.152))
profile=[(-.046,.014),(-.038,.014),(-.014,.012),(.012,.010),(.044,.010),(.044,.017),(.038,.017),(.034,.019),(.018,.019),(.015,.025),(-.012,.025),(-.016,.020),(-.035,.020),(-.041,.022),(-.046,.022)]
N=18
v=[]
for k,(x,r) in enumerate(profile):
 for j in range(N):
  a=j*2*math.pi/N
  rr=r*(1-.035*(j%3==1)) if k in (9,10) else r
  v.append((x,rr*math.cos(a),rr*math.sin(a)))
f=[(k*N+j,k*N+(j+1)%N,((k+1)%len(profile))*N+(j+1)%N,((k+1)%len(profile))*N+j) for k in range(len(profile)) for j in range(N)]
me=b.data.meshes.new('Reducing coupler open bore');me.from_pydata(v,[],f);me.update()
for m in (bronze,rim,grip,shade):me.materials.append(m)
mi=[3,3,3,3,1,0,1,0,1,2,1,0,0,0,1]
for k,p in enumerate(me.polygons):p.material_index=mi[k//N]
o=b.data.objects.new('Garden hose reducing coupler',me);s.collection.objects.link(o)
b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');o.select_set(False)
o['large_bore_nominal_mm']=28.;o['small_bore_nominal_mm']=20.;o['axis']='X, large opening toward -X'
b.ops.mesh.primitive_plane_add(size=10,location=(0,0,-.034));b.context.object.data.materials.append(bg)
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
ctr=(-.001,0,-.003)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=.131
for pos,e,sz in [((-.11,-.14,.12),1.45,.104),((.12,-.04,.095),.76,.085),((.01,.12,.12),1.1,.11)]:
 b.ops.object.light_add(type='AREA',location=pos);a=b.context.object;a.data.energy=e;a.data.size=sz;look(a,ctr)
s.world=b.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.19,.23,.27,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.42
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
cam.location=(-.14,-.19,.09);look(cam,ctr)
b.ops.object.select_all(action='DESELECT');o.select_set(True);b.context.view_layer.objects.active=o
base='/tmp/dot3-coupler139/'
b.ops.wm.save_as_mainfile(filepath=base+'garden-hose-coupler.blend',compress=True);b.ops.export_scene.gltf(filepath=base+'garden-hose-coupler.glb',use_selection=True,export_format='GLB')
def label(txt,x,y,size):
 d=b.data.curves.new(txt,'FONT');d.body=txt;d.size=size;d.align_x='CENTER'
 a=b.data.objects.new(txt,d);s.collection.objects.link(a);a.parent=cam;a.location=(x,y,-.10);return a
m=b.data.materials.new('Preview label');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear()
e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.013,.023,.037,1);e.inputs[1].default_value=.9
z=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],z.inputs[0])
for name,pos,txt in [('front',(0,-.26,.051),None),('oblique',(-.14,-.19,.09),'LARGE INLET  /  Ø28 mm'),('small',(.14,-.19,.09),'SMALL OUTLET  /  Ø20 mm')]:
 cam.location=pos;look(cam,ctr)
 a=[]
 if txt:a=[label(txt,0,-.050,.0083)]
 else:a=[label('Ø28 mm',-.041,-.044,.008),label('Ø20 mm',.040,-.044,.008)]
 for ob in a:ob.data.materials.append(m)
 s.render.filepath=base+'raw-'+name+'.png';b.ops.render.render(write_still=True)
 for ob in a:b.data.objects.remove(ob,do_unlink=True)
