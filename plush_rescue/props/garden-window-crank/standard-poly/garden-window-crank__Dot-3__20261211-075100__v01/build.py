import bpy as b, math
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC'
def mat(n,c,r=.5,m=0):
 o=b.data.materials.new(n);o.diffuse_color=(*c,1);o.use_nodes=True;p=o.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m
 return o
iron=mat('Weathered green iron',(.105,.235,.183),.56,.45)
bronze=mat('Worn bronze pivot',(.41,.219,.075),.32,.58)
wood=mat('Dark oiled walnut',(.155,.073,.034),.55)
bg=mat('Slate studio',(.092,.116,.155))
def rings(n,rows,mats,ids=None):
 N=len(rows[0]);last=(len(rows)-1)*N
 f=[tuple(range(N))]+[(k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i) for k in range(len(rows)-1) for i in range(N)]+[tuple(range(last,last+N))]
 me=b.data.meshes.new(n);me.from_pydata([p for row in rows for p in row],[],f);me.update()
 for m in mats:me.materials.append(m)
 if ids:
  for p,j in zip(me.polygons,ids):p.material_index=j
 o=b.data.objects.new(n,me);s.collection.objects.link(o)
 b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');o.select_set(False)
 return o
def lathe(n,N,x,y,prof,mats,layer=None):
 rows=[[(x+r*math.cos(i*2*math.pi/N),y+r*math.sin(i*2*math.pi/N),z) for i in range(N)] for r,z in prof]
 return rings(n,rows,mats,([0]+[j for j in layer for _ in range(N)]+[0]) if layer else None)
D=[(-.026,-.056),(.026,-.056),(.034,-.048),(.034,.048),(.026,.056),(-.026,.056),(-.034,.048),(-.034,-.048)]
plate=rings('Skylight mounting plate', [[(x*sc,y*sc,z) for x,y in D] for sc,z in ((.95,0),(1,.0025),(1,.008),(.96,.011))],[iron])
for y in (-.040,.040):
 hole=lathe('Temporary cutter',16,0,y,[(.006,-.012),(.006,.019)],[iron])
 b.context.view_layer.objects.active=plate
 m=plate.modifiers.new('Through mounting hole','BOOLEAN');m.operation='DIFFERENCE';m.solver='EXACT';m.object=hole;b.ops.object.modifier_apply(modifier=m.name)
 b.data.objects.remove(hole,do_unlink=True)
hub=lathe('Fixed bronze pivot collar',16,0,0,[(.018,.010),(.020,.013),(.019,.022),(.015,.027)],[bronze])
path=[((0,0,.024),.010,.010),((0,0,.034),.012,.010),((.005,0,.046),.013,.010),((.016,0,.053),.011,.009),((.046,0,.055),.0085,.0075),((.085,0,.056),.008,.0075),((.113,0,.062),.008,.007),((.134,0,.063),.009,.007)]
rows=[]
for i,(p,wy,wz) in enumerate(path):
 c=Vector(p);t=(Vector(path[min(i+1,len(path)-1)][0])-Vector(path[max(0,i-1)][0])).normalized();y=Vector((0,1,0));up=t.cross(y).normalized()
 rows.append([c+y*wy*math.cos(j*2*math.pi/12)+up*wz*math.sin(j*2*math.pi/12) for j in range(12)])
arm=rings('Bent green crank arm',rows,[iron])
knob=lathe('Walnut grip with bronze caps',16,.128,0,[(.009,.063),(.010,.073),(.015,.079),(.017,.089),(.016,.112),(.013,.122),(.008,.125)],[wood,bronze],[1,1,0,0,0,1])
root=b.data.objects.new('CRANK_mount_Z0',None);s.collection.objects.link(root)
for o in (plate,hub):o.parent=root
pin=b.data.objects.new('CRANK_swivel_Z',None);s.collection.objects.link(pin);pin.parent=root;pin.location.z=.024
b.context.view_layer.update()
for o in (arm,knob):
 w=o.matrix_world.copy();o.parent=pin;o.matrix_world=w
b.ops.mesh.primitive_plane_add(size=10,location=(0,0,-.014));b.context.object.data.materials.append(bg)
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
ctr=(.045,0,.049)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=.269
for pos,e,sz in [((-.14,-.25,.28),5.1,.21),((.27,-.01,.16),2.7,.15),((.045,.25,.21),3.8,.21)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=e;o.data.size=sz;look(o,ctr)
s.world=b.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.19,.23,.27,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.40
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
cam.location=(.28,-.30,.24);look(cam,ctr)
b.ops.object.select_all(action='DESELECT')
for o in (plate,hub,arm,knob,root,pin):o.select_set(True)
b.context.view_layer.objects.active=root
base='/tmp/dot3-crank137/'
b.ops.wm.save_as_mainfile(filepath=base+'garden-window-crank.blend',compress=True);b.ops.export_scene.gltf(filepath=base+'garden-window-crank.glb',use_selection=True,export_format='GLB')
for name,pos in [('front',(.045,-.38,.16)),('oblique',(.28,-.3,.24))]:
 cam.location=pos;look(cam,ctr);s.render.filepath=base+'raw-'+name+'.png';b.ops.render.render(write_still=True)
