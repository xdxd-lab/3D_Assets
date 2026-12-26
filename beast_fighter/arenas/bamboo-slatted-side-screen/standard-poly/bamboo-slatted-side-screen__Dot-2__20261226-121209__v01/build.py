import bpy,math,pathlib,bmesh
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery' if (P/'delivery').is_dir() else P
O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
c=bpy.data.collections.new('VISUAL_WOVEN_BAMBOO');s.collection.children.link(c)
qa=bpy.data.collections.new('QA_ONLY');s.collection.children.link(qa)
def mat(n,h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)];rgb=tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
 m=bpy.data.materials.new(n);m.diffuse_color=rgb;m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=rgb;p.inputs['Roughness'].default_value=.85;return m
mats=[mat('Muted aged bamboo frame','80785C'),mat('Woven bamboo warm straw','9B9171'),mat('Woven bamboo soft olive','91886B'),mat('Bamboo edge shadow','857D61')]
v=[];f=[];mi=[]
def add(vs,fs,ids):
 k=len(v);v.extend(vs)
 for m,p in zip(ids,fs):f.append(tuple(k+i for i in p));mi.append(m)
def box(x0,x1,y0,y1,z0,z1,m,cap=None):
 vs=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]
 fs=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]
 add(vs,fs,[m if cap is None else cap,m if cap is None else cap,m,m,m,m])
# Continuous end profiles. End half-posts pair into one 0.10m post at repeated seam.
box(-1,-.95,-.06,.06,.075,1.425,0);box(.95,1,-.06,.06,.075,1.425,0)
box(-1,1,-.06,.06,0,.075,0);box(-1,1,-.06,.06,1.425,1.5,0)
# 8 upright slats / 8 transverse strips; physically alternating y at all intersections.
centers=[(i-3.5)*.225 for i in range(8)];half=.0525
for i,x in enumerate(centers):box(x-half,x+half,-.009,.009,.075,1.425,1 if i%3 else 2,3)
for row in range(8):
 z=.18+row*(1.14/7);height=.110;thick=.008
 pts=[(-.95,0)]
 for col,x in enumerate(centers):
  y=.017 if (row+col)%2==0 else -.017
  # plateau spans complete width of upright
  pts.extend([(x-half-.004,y),(x+half+.004,y)])
 pts.append((.95,0))
 vs=[];fs=[];ids=[]
 for x,y in pts:
  vs.extend([(x,y-thick/2,z-height/2),(x,y+thick/2,z-height/2),(x,y+thick/2,z+height/2),(x,y-thick/2,z+height/2)])
 fs.append((0,3,2,1));ids.append(3)
 for j in range(len(pts)-1):
  for i in range(4):
   q=(i+1)%4;fs.append((4*j+i,4*j+q,4*(j+1)+q,4*(j+1)+i))
   ids.append((1 if row%2==0 else 2) if i in (1,3) else 3)
 fs.append(tuple(range(4*(len(pts)-1),4*len(pts))));ids.append(3)
 add(vs,fs,ids)
m=bpy.data.meshes.new('Bamboo_Woven_Screen');m.from_pydata(v,[],f);m.update()
for ma in mats:m.materials.append(ma)
for p,i in zip(m.polygons,mi):p.material_index=i
bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(m);bm.free();m.update()
o=bpy.data.objects.new('Bamboo_Woven_Screen',m);c.objects.link(o);o['role']='decorative foreground layer; tile x by 2m; no collider';m.calc_loop_triangles();print('TRI',len(m.loop_triangles),flush=True);assert len(m.loop_triangles)<=1400
def aim(a,t):a.rotation_euler=(Vector(t)-a.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('QA_Camera');cam=bpy.data.objects.new('QA_Camera',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO'
def camera(loc,t=(0,0,.75),scale=2.40):cam.location=loc;aim(cam,t);cd.ortho_scale=scale
def lamp(n,loc,p,size):
 d=bpy.data.lights.new('QA_'+n,'AREA');d.energy=p;d.shape='DISK';d.size=size;a=bpy.data.objects.new('QA_'+n,d);s.collection.objects.link(a);a.location=loc;aim(a,(0,0,.75))
lamp('Key',(-1.45,2.1,2.4),125,2.2);lamp('Fill',(1.8,1,1.4),70,1.7);lamp('Rim',(0,-1.5,2.1),60,2)
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.22,.22,.20,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.65
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.resolution_x=s.render.resolution_y=960;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=4;s.view_settings.view_transform='AgX';s.unit_settings.system='METRIC'
camera((1.7,3.5,2.0));bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.wm.save_as_mainfile(filepath=str(O/'bamboo-slatted-side-screen.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'bamboo-slatted-side-screen.glb'),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
def render(n,loc,t=(0,0,.75),scale=2.40):
 camera(loc,t,scale);s.render.filepath=str(O/n);bpy.ops.render.render(write_still=True)
render('three-quarter.png',(1.7,3.5,2.0));render('front.png',(0,4,.75));render('side.png',(3,0,.75),scale=1.75)
# Two-module repeat, center seam at x=0, copies as QA only, not part of blend/GLB.
o.location.x=-1;du=o.copy();du.data=o.data;qa.objects.link(du);du.location.x=1
render('qa-side-repeat.png',(0,5,.75),scale=4.5)
