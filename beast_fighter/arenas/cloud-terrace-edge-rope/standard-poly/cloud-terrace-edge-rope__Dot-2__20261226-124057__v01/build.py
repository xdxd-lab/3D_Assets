import bpy,math,pathlib,bmesh
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery' if (P/'delivery').is_dir() else P
O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
c=bpy.data.collections.new('VISUAL_EDGE_ROPE');s.collection.children.link(c)
def mat(n,h,metal=0,rough=.8):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)];rgb=tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
 m=bpy.data.materials.new(n);m.diffuse_color=rgb;m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=rgb;p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;return m
mats=[mat('Deep vermilion braid','9F493D'),mat('Warm vermilion raised fibre','BF6650'),mat('Aged muted brass','B79A63',.55,.46),mat('Dark indigo lacquer bracket','495262',.12,.65),mat('Tassel cord dark red','753D37')]
v=[];f=[];mi=[]
def add(vs,fs,ids):
 k=len(v);v.extend(vs)
 for m,p in zip(ids,fs):f.append(tuple(k+i for i in p));mi.append(m)
def box(x0,x1,y0,y1,z0,z1,m):
 vs=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]
 fs=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]
 add(vs,fs,[m]*6)
# mounting shoes: their upper plane defines the floor reference Z=0.
for sign in [-1,1]:
 a,b=sorted([sign*.35,sign*.275]);box(a,b,-.175,-.125,-.094,0,3)
 a,b=sorted([sign*.337,sign*.288]);box(a,b,-.125,.030,-.075,-.018,2)
# two continuous rope strands: over/under bow loops; ends terminate below on brass ferrules.
def sample(ps,n):
 p=[Vector(x) for x in ps];out=[]
 for j in range(n+1):
  k=(len(p)-1)*j/n;i=min(int(k),len(p)-2);t=k-i
  a,b,c,d=p[max(i-1,0)],p[i],p[i+1],p[min(i+2,len(p)-1)]
  out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t))
 return out
def tube(points,r,n,side):
 pts=sample(points,n);vs=[];fs=[];ids=[]
 for j,p in enumerate(pts):
  tang=(pts[min(j+1,n)]-pts[max(j-1,0)]).normalized()
  # project front direction to prevent obvious frame flips along the loop
  norm=Vector((0,1,0));norm=(norm-tang*tang.dot(norm)).normalized();binorm=tang.cross(norm).normalized()
  for i in range(side):
   ang=2*math.pi*i/side;vs.append(tuple(p+r*(norm*math.cos(ang)+binorm*math.sin(ang))))
 fs.append(tuple(reversed(range(side))));ids.append(4)
 for j in range(n):
  for i in range(side):
   q=(i+1)%side;fs.append((j*side+i,j*side+q,(j+1)*side+q,(j+1)*side+i));ids.append(1 if (i+j//2)%4==0 else 0)
 fs.append(tuple(n*side+i for i in range(side)));ids.append(4)
 add(vs,fs,ids)
# Each cord turns from shoe into opposite loop and down. The center paths cross at distinct Y.
base=[(-.31,.014,-.047),(-.22,.066,-.103),(-.080,.105,-.146),(.108,.101,-.106),(.194,.090,-.155),(.115,.093,-.204),(.016,.118,-.163),(-.078,.114,-.256),(-.098,.115,-.313)]
tube(base,.022,24,8)
mirror=[(-x,y-(.045 if 2<=i<=6 else 0),z+(.010 if i==4 else 0)) for i,(x,y,z) in enumerate(base)]
tube(mirror,.022,24,8)
# Brass binding at the crossing, deliberately short; max Y is .175.
def cylinder(cx,cy,z0,z1,r,n,mat):
 vs=[(cx+r*math.cos(i*2*math.pi/n),cy+r*math.sin(i*2*math.pi/n),z) for z in(z0,z1) for i in range(n)]
 fs=[tuple(reversed(range(n))),tuple(n+i for i in range(n))]
 fs += [(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
 add(vs,fs,[mat]*len(fs))
cylinder(0,.115,-.185,-.145,.060,12,2)
for sign in [-1,1]:
 cylinder(sign*.098,.115,-.35,-.300,.027,8,2)
m=bpy.data.meshes.new('Cloud_Terrace_Edge_Rope');m.from_pydata(v,[],f);m.update()
for ma in mats:m.materials.append(ma)
for p,i in zip(m.polygons,mi):p.material_index=i
bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(m);bm.free();m.update()
o=bpy.data.objects.new('Cloud_Terrace_Edge_Rope',m);c.objects.link(o);o['role']='decorative rope fixture below floor z=0; non-collision';m.calc_loop_triangles();print('TRI',len(m.loop_triangles),flush=True);assert len(m.loop_triangles)<=950
def aim(a,t):a.rotation_euler=(Vector(t)-a.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('QA_Camera');cam=bpy.data.objects.new('QA_Camera',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO'
def camera(loc,t=(0,0,-.175),scale=.91):cam.location=loc;aim(cam,t);cd.ortho_scale=scale
def lamp(n,loc,p,size):
 d=bpy.data.lights.new('QA_'+n,'AREA');d.energy=p;d.shape='DISK';d.size=size;a=bpy.data.objects.new('QA_'+n,d);s.collection.objects.link(a);a.location=loc;aim(a,(0,0,-.175))
lamp('Key',(-.7,.8,.6),30,.8);lamp('Fill',(.85,.6,.2),16,.7);lamp('Rim',(0,-.8,.65),20,.8)
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.25,.25,.25,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.7
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=40;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.resolution_x=s.render.resolution_y=960;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=4;s.view_settings.view_transform='AgX';s.unit_settings.system='METRIC'
camera((.65,1.4,.5));bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.wm.save_as_mainfile(filepath=str(O/'cloud-terrace-edge-rope.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'cloud-terrace-edge-rope.glb'),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
def render(n,loc,t=(0,0,-.175),scale=.91):
 camera(loc,t,scale);s.render.filepath=str(O/n);bpy.ops.render.render(write_still=True)
render('three-quarter.png',(.65,1.4,.5));render('front.png',(0,1.5,-.175));render('side.png',(1.5,0,-.175),scale=.62);render('below.png',(.5,1.4,-.8))
