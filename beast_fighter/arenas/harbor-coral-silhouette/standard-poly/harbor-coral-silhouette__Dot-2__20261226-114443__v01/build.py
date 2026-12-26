import bpy,math,random,pathlib,bmesh
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery' if (P/'delivery').is_dir() else P
O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
c=bpy.data.collections.new('VISUAL_HARBOR_CORAL');s.collection.children.link(c)
def mat(n,h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)];rgb=tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
 m=bpy.data.materials.new(n);m.use_nodes=True;m.diffuse_color=rgb;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=rgb;p.inputs['Roughness'].default_value=.82;return m
mats=[mat('Reef slate','60757B'),mat('Sediment grey aqua','829394'),mat('Dusty rose coral','B09B9C'),mat('Muted lilac coral','9698AD'),mat('Sage coral','879D99')]
v=[];f=[];mi=[]
def face(p,i):f.append(tuple(p));mi.append(i)
def join(verts,faces,mat_idx):
 k=len(v);v.extend(verts)
 for p in faces:face([k+j for j in p],mat_idx)
# Low shallow rock bed at rear of the reserved boundary y=0; exact 1x0.55 footprint.
N=16;rock=[];R=random.Random(414)
for j,(rx,ry,z) in enumerate([(.45,.23,0),(.5,.275,.025),(.44,.226,.068),(.30,.16,.091)]):
 for i in range(N):
  a=math.tau*i/N;zz=z
  if j>1:zz+=R.uniform(-.008,.008)
  rock.append((rx*math.cos(a),-.275+ry*math.sin(a),zz))
faces=[tuple(reversed(range(N)))]
for j in range(3):
 for i in range(N):
  q=(i+1)%N;faces.append((j*N+i,j*N+q,(j+1)*N+q,(j+1)*N+i))
faces.append(tuple(range(3*N,4*N)))
k=len(v);v.extend(rock)
for i,p in enumerate(faces):face([k+x for x in p],0 if i==0 or i<=N else 1 if i>2*N or i%5==0 else 0)
# Basis from local tangent; tip is a point (closed hull), branch shell overlaps parent for silhouette.
def branch(points,radii,index,sides=7):
 pts=[Vector(p) for p in points];a=[];b=[]
 # Rounded tip profile: a shoulder ring close to the rounded terminal rather than a long single pointed cone.
 pts.insert(-1,pts[-2].lerp(pts[-1],.78));radii=list(radii)+[radii[-1]*.57]
 for j,(p,r) in enumerate(zip(pts[:-1],radii)):
  t=(pts[min(j+1,len(pts)-1)]-pts[max(0,j-1)]).normalized()
  ref=Vector((0,1,0)) if abs(t.y)<.93 else Vector((1,0,0))
  ux=t.cross(ref).normalized();uy=t.cross(ux).normalized()
  for i in range(sides):
   ang=i*math.tau/sides;rad=r*(1+.055*math.sin(i*2.4+j))
   a.append(tuple(p+rad*(math.cos(ang)*ux+math.sin(ang)*uy)))
 tip=len(a);a.append(tuple(pts[-1]));b.append(tuple(reversed(range(sides))))
 for j in range(len(radii)-1):
  for i in range(sides):
   q=(i+1)%sides;b.append((j*sides+i,j*sides+q,(j+1)*sides+q,(j+1)*sides+i))
 for i in range(sides):b.append(((len(radii)-1)*sides+i,(len(radii)-1)*sides+(i+1)%sides,tip))
 join(a,b,index)
# Rose staghorn with asymmetric fork geometry.
branch([(-.24,-.30,.055),(-.25,-.30,.176),(-.21,-.31,.325),(-.18,-.315,.46),(-.16,-.317,.5)],[.070,.056,.042,.023],2)
branch([(-.25,-.30,.16),(-.34,-.31,.235),(-.385,-.32,.34),(-.366,-.335,.403)],[.043,.033,.020],2)
branch([(-.22,-.31,.29),(-.11,-.31,.338),(-.06,-.30,.427),(-.074,-.292,.463)],[.039,.027,.016],2)
branch([(-.34,-.31,.235),(-.395,-.29,.25),(-.435,-.275,.316)],[.025,.015],2)
branch([(-.215,-.31,.32),(-.267,-.25,.382),(-.286,-.21,.435)],[.028,.018],2)
# Lilac multi-fork, at lower height to avoid dominating the sightline.
branch([(.20,-.331,.058),(.20,-.335,.157),(.22,-.345,.275),(.24,-.355,.408)],[.066,.050,.034],3)
branch([(.21,-.336,.15),(.32,-.34,.206),(.38,-.33,.284),(.391,-.315,.335)],[.042,.031,.018],3)
branch([(.215,-.34,.19),(.115,-.345,.248),(.085,-.352,.337)],[.043,.025],3)
branch([(.33,-.339,.22),(.36,-.39,.29),(.34,-.42,.353)],[.027,.015],3)
branch([(.22,-.345,.26),(.275,-.305,.322),(.288,-.28,.360)],[.026,.017],3)
# Three shorter, broad sage fronds front/mid depth.
branch([(-.025,-.14,.05),(-.06,-.145,.125),(-.084,-.13,.207),(-.073,-.117,.267)],[.045,.033,.020],4)
branch([(-.06,-.145,.12),(.02,-.155,.18),(.039,-.16,.238)],[.030,.018],4)
branch([(.10,-.16,.05),(.14,-.155,.115),(.17,-.138,.205),(.15,-.12,.25)],[.044,.031,.018],4)
branch([(.14,-.155,.12),(.225,-.14,.175),(.26,-.13,.215)],[.026,.014],4)
# Sediment pebbles at base; two small shapes are intentionally part of same visual mesh.
def pebble(x,y,z,rx,ry,rz,idx):
 a=[(x,y,z-rz)];N=8
 for i in range(N):
  t=i*math.tau/N;a.append((x+rx*math.cos(t),y+ry*math.sin(t),z))
 a.append((x,y,z+rz));b=[]
 for i in range(N):j=(i+1)%N;b.extend([(0,j+1,i+1),(N+1,i+1,j+1)])
 join(a,b,idx)
pebble(-.36,-.15,.055,.071,.048,.028,0);pebble(.34,-.17,.054,.075,.060,.032,1)
m=bpy.data.meshes.new('Harbor_Coral_Silhouette');m.from_pydata(v,[],f);m.update()
for ma in mats:m.materials.append(ma)
for p,i in zip(m.polygons,mi):p.material_index=i;p.use_smooth=(i>=2)
bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(m);bm.free();m.update()
o=bpy.data.objects.new('Harbor_Coral_Silhouette',m);c.objects.link(o);o['role']='decorative rear-side module; all y<=0; no collider';m.calc_loop_triangles()
print('TRIANGLES',len(m.loop_triangles),flush=True)
assert len(m.loop_triangles)<=1050, len(m.loop_triangles)
def aim(a,t):a.rotation_euler=(Vector(t)-a.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('QA_Camera');cam=bpy.data.objects.new('QA_Camera',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO'
def camera(loc,t=(0,-.275,.23),scale=1.17):cam.location=loc;aim(cam,t);cd.ortho_scale=scale
def lamp(n,loc,p,size):
 d=bpy.data.lights.new('QA_'+n,'AREA');d.energy=p;d.shape='DISK';d.size=size;a=bpy.data.objects.new('QA_'+n,d);s.collection.objects.link(a);a.location=loc;aim(a,(0,-.2,.23))
lamp('Key',(-1.2,1.25,1.2),60,1.4);lamp('Fill',(1.3,.5,.7),26,1.2);lamp('Rim',(0,-1.2,1.4),40,.9)
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.20,.27,.29,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.60
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.resolution_x=s.render.resolution_y=960;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=4;s.view_settings.view_transform='AgX';s.unit_settings.system='METRIC'
camera((1.1,1.7,.85));bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.wm.save_as_mainfile(filepath=str(O/'harbor-coral-silhouette.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'harbor-coral-silhouette.glb'),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
def render(n,loc,t=(0,-.275,.23),scale=1.17):
 camera(loc,t,scale);s.render.filepath=str(O/n);bpy.ops.render.render(write_still=True)
render('three-quarter.png',(1.1,1.7,.85));render('front.png',(0,2,.20));render('side.png',(2,-.275,.23),scale=.73);render('top.png',(0,-.275,2.0),(0,-.275,.23),1.17)
