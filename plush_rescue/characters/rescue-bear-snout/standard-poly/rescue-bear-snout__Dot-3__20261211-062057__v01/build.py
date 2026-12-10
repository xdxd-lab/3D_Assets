import bpy as b,math
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC'
def mat(n,c,r=.78):
 m=b.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Sheen Weight'].default_value=.18
 return m
fur=mat('Snow linen',(.68,.74,.77));back=mat('Cool grey mounting fabric',(.31,.40,.47));nose=mat('Ink blue soft nose',(.044,.069,.096),.49);thread=mat('Smoky blue embroidery',(.063,.078,.095));bg=mat('Slate studio',(.092,.126,.168))
parts=[]
def surface(n,rows,mats,inner=0):
 N=len(rows[0]);v=[p for row in rows for p in row];last=(len(rows)-1)*N
 f=[tuple(range(N))]+[(k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i) for k in range(len(rows)-1) for i in range(N)]+[tuple(range(last,last+N))]
 me=b.data.meshes.new(n);me.from_pydata(v,[],f);me.update()
 for m in mats:me.materials.append(m)
 me.polygons[0].material_index=inner
 for p in me.polygons[1:-1]:p.use_smooth=True
 o=b.data.objects.new(n,me);s.collection.objects.link(o);parts.append(o)
 b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');o.select_set(False)
 return o
def rings(spec,N,isnose=False):
 rows=[]
 for y,xr,zr,zc in spec:
  row=[]
  for i in range(N):
   a=i*2*math.pi/N;u,w=math.cos(a),math.sin(a)
   if isnose:
    x=xr*u*(.91+.31*w);z=zc+zr*(math.copysign(abs(w)**.85,w))
   else:
    x=xr*math.copysign(abs(u)**.83,u)*(1+.051*w);z=zc+zr*math.copysign(abs(w)**.78,w)
   row.append((x,y,z))
  rows.append(row)
 return rows
front=surface('Single broad polar bear muzzle',rings([(0,.062,.035,0),(-.006,.065,.038,0),(-.023,.063,.036,.001),(-.040,.055,.0315,.002),(-.053,.041,.025,.003),(-.060,.028,.019,.005),(-.064,.015,.012,.006),(-.065,.005,.004,.006)],24),[fur,back],1)
surface('Removable broad triangular nose',rings([(-.048,.026,.014,.019),(-.054,.030,.015,.019),(-.063,.029,.014,.020),(-.073,.024,.010,.021),(-.078,.012,.005,.021)],20,True),[nose])
def seam(n,xz):
 centers=[]
 for x,z in xz:
  hit,p,normal,index=front.ray_cast(Vector((x,-.15,z)),Vector((0,1,0)))
  assert hit,(x,z)
  centers.append(Vector((x,p.y-.00055,z)))
 rows=[]
 for i,c in enumerate(centers):
  tangent=(centers[min(i+1,len(centers)-1)]-centers[max(i-1,0)]).normalized()
  side=tangent.cross(Vector((0,1,0))).normalized();up=tangent.cross(side).normalized()
  r=.0011 if i in (0,len(centers)-1) else .00165
  rows.append([c+r*(side*math.cos(j*math.pi/3)+up*math.sin(j*math.pi/3)) for j in range(6)])
 surface(n,rows,[thread])
seam('Smile center stitch',[(0,.008),(0,.002),(0,-.005),(0,-.011),(0,-.014)])
for sg in (-1,1):
 seam('Smile side stitch '+str(sg),[(sg*x,z) for x,z in [(0,-.014),(.005,-.016),(.012,-.017),(.020,-.016),(.026,-.012),(.030,-.008)]])
root=b.data.objects.new('SNOUT_contact_Y0',None);s.collection.objects.link(root)
for o in parts:o.parent=root
b.ops.mesh.primitive_plane_add(size=10,location=(0,0,-.060));b.context.object.data.materials.append(bg)
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
ctr=(0,-.033,.001);b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=.188
for pos,e,sz in [((-.20,-.26,.27),2.25,.19),((.19,-.12,.15),1.2,.16),((.025,.23,.21),2.1,.19)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=e;o.data.size=sz;look(o,ctr)
s.world=b.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.19,.23,.27,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.39
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
cam.location=(.18,-.28,.095);look(cam,ctr)
b.ops.object.select_all(action='DESELECT');root.select_set(True)
for o in parts:o.select_set(True)
b.context.view_layer.objects.active=root
base='/tmp/dot3-snout131/'
b.ops.wm.save_as_mainfile(filepath=base+'rescue-bear-snout.blend',compress=True);b.ops.export_scene.gltf(filepath=base+'rescue-bear-snout.glb',use_selection=True,export_format='GLB')
for name,pos in [('front',(0,-.37,.03)),('oblique',(.18,-.28,.095))]:
 cam.location=pos;look(cam,ctr);s.render.filepath=base+'raw-'+name+'.png';b.ops.render.render(write_still=True)
