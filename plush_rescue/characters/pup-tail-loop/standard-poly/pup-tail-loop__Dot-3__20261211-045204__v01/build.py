import bpy as b, math
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC'
def mat(n,c,r=.8):
 m=b.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Sheen Weight'].default_value=.18
 return m
felt=mat('Caramel felt',(.37,.147,.058));cream=mat('Milk tea felt tip',(.67,.415,.206));joined=mat('Dark root attachment',(.21,.066,.027));thread=mat('Warm sewn thread',(.48,.259,.115));bg=mat('Slate studio',(.087,.113,.147))
parts=[]
def tube(n,rows,N,mats,mi,startfixed=False):
 v=[]
 for i,(c,wy,wz) in enumerate(rows):
  tg=(rows[min(i+1,len(rows)-1)][0]-rows[max(0,i-1)][0]).normalized()
  if i==0 and startfixed:tg=Vector((1,0,0))
  lat=(Vector((0,1,0))-tg*tg.y).normalized()
  up=tg.cross(lat).normalized()
  for j in range(N):
   a=j*2*math.pi/N;v.append(c+lat*(wy*math.cos(a))+up*(wz*math.sin(a)))
 f=[tuple(range(N))]
 for k in range(len(rows)-1):
  f.extend([(k*N+j,k*N+(j+1)%N,(k+1)*N+(j+1)%N,(k+1)*N+j) for j in range(N)])
 end=N*(len(rows)-1);f.append(tuple(range(end,end+N)))
 me=b.data.meshes.new(n);me.from_pydata(v,[],f);me.update()
 for m in mats:me.materials.append(m)
 for k in range(len(rows)-1):
  for j in range(N):
   p=me.polygons[1+k*N+j];p.material_index=mi[k];p.use_smooth=True
 me.polygons[0].material_index=mi[0];me.polygons[-1].material_index=mi[-1]
 o=b.data.objects.new(n,me);s.collection.objects.link(o);parts.append(o)
 b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');o.select_set(False)
 return o
rows=[((0,0,0),.030,.033),((.010,0,0),.034,.036),((.024,.001,.001),.035,.036),((.042,.003,.004),.034,.033),((.062,.005,.012),.031,.030),((.084,.008,.024),.028,.027),((.104,.010,.040),.026,.025),((.119,.012,.058),.024,.023),((.128,.015,.075),.023,.022),((.132,.018,.088),.021,.019),((.132,.021,.100),.019,.016),((.127,.024,.111),.016,.014),((.120,.027,.119),.011,.010),((.112,.028,.125),.0055,.005),((.107,.029,.127),.001,.001)]
tube('Curled felt tail',[(Vector(c),a,d) for c,a,d in rows],20,[felt,cream,joined],[2,0,0,0,0,0,0,0,0,0,1,1,1,1],True)
for i,angle in enumerate((-2.7,-2.1,-1.5,-.9,-.3,.3,.9,1.5,2.1,2.7)):
 a=[]
 for x,d,h in [(.012,-.052,0),(.016,0,.0011),(.021,.062,0)]:
  q=angle+d;c=Vector((x,.0348*math.cos(q),.0355*math.sin(q)))
  c.y+=h*math.cos(q);c.z+=h*math.sin(q);a.append((c,.00125,.00125))
 # Direct orientation for stitches almost parallel to tail axis
 tube('Saddle stitch %02d'%(i+1),a,5,[thread],[0,0])
root=b.data.objects.new('TAIL_root_datum_X0',None);s.collection.objects.link(root)
root['root_ellipse_mm']=[60,66]
for o in parts:o.parent=root
b.ops.mesh.primitive_plane_add(size=15,location=(0,0,-.058));b.context.object.data.materials.append(bg)
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
ctr=(.074,.007,.048)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=.246
for pos,e,sz in [((-.08,-.34,.28),4.2,.23),((.33,.06,.24),3.8,.18),((.05,.32,.20),4.5,.25)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=e;o.data.size=sz;look(o,ctr)
s.world=b.data.worlds.new('Studio soft fill');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.19,.22,.27,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.42
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
cam.location=(-.16,-.47,.18);look(cam,ctr)
b.ops.object.select_all(action='DESELECT');root.select_set(True)
for o in parts:o.select_set(True)
b.context.view_layer.objects.active=root
base='/tmp/dot3-tail125/'
b.ops.wm.save_as_mainfile(filepath=base+'pup-tail-loop.blend',compress=True);b.ops.export_scene.gltf(filepath=base+'pup-tail-loop.glb',use_selection=True,export_format='GLB')
for name,pos in [('front',(.074,-.48,.085)),('oblique',(-.16,-.47,.18))]:
 cam.location=pos;look(cam,ctr);s.render.filepath=base+'raw-'+name+'.png';b.ops.render.render(write_still=True)
