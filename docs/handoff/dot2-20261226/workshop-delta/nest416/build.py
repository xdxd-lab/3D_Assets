import bpy,math,pathlib,random,bmesh
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery' if (P/'delivery').is_dir() else P
O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def collection(n):
 c=bpy.data.collections.new(n);s.collection.children.link(c);return c
vis=collection('VISUAL_NEST');cl=collection('COLLISION_OPTIONAL');qa=collection('QA_ONLY')
def material(n,h,rough=.7,metal=0):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)];rgb=tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
 m=bpy.data.materials.new(n);m.diffuse_color=rgb;m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=rgb;p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;return m
snow=material('Soft pearl snow','E8F5FA',.86);frost=material('Cool compacted snow','BDDDE9',.8);ice=material('Blue ice lining','7EADCA',.6);cloth=material('Woven petrol-blue curtain','416F81',.95);clothlight=material('Woven pale teal folds','719D9D',.9);stitch=material('Warm oat tie and seam','E8C38D',.9);proxy=material('QA collider','78C7C0')
def mesh(n,v,f,mats,mi,c=vis):
 m=bpy.data.meshes.new(n);m.from_pydata(v,[],f);m.update()
 for mat in mats:m.materials.append(mat)
 for p,i in zip(m.polygons,mi):p.material_index=i
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(m);bm.free();m.update();o=bpy.data.objects.new(n,m);c.objects.link(o);return o
N=12;z0=.09
# Left sole -> left spring -> crown -> right spring -> sole; 14 profile segments.
outer=[(-.175,0)]+[(-.175*math.cos(i*math.pi/N),z0+.16*math.sin(i*math.pi/N)) for i in range(N+1)]+[(.175,0)]
inner=[(-.08,0)]+[(-.08*math.cos(i*math.pi/N),z0+.08*math.sin(i*math.pi/N)) for i in range(N+1)]+[(.08,0)]
K=len(outer);Y=[-.10,-.065,0,.055,.084,.095];r=random.Random(416);v=[];f=[];mi=[]
def face(a,m): f.append(a);mi.append(m)
def idx(j,k,side):return 2*K*j+side*K+k
for j,y in enumerate(Y):
 for side,p in enumerate((outer,inner)):
  for k,(x,z) in enumerate(p):
   if side==0:
    # back/front and sole/crown retain exact design envelope.
    if j not in (0,len(Y)-1) and k not in (0,1,K-2,K-1,7):
     x*=1-r.uniform(.005,.055);z=max(0,z-r.uniform(.001,.009))
    # frontmost face ends at .095, curtains fit to .100.
   v.append((x,y,z))
for j in range(len(Y)-1):
 for k in range(K-1):
  for side in (0,1):
   a,b,c0,d=[idx(j,k,side),idx(j,k+1,side),idx(j+1,k+1,side),idx(j+1,k,side)]
   if side==0:
    mat=0 if r.random()>.17 else 1
   else: mat=2 if j<3 else 1
   face((a,b,c0),mat);face((a,c0,d),mat)
 for k in (0,K-1):
  face((idx(j,k,0),idx(j+1,k,0),idx(j+1,k,1),idx(j,k,1)),1)
for j in (0,len(Y)-1):
 for k in range(K-1):
  face((idx(j,k,0),idx(j,k+1,0),idx(j,k+1,1),idx(j,k,1)),0 if j else 1)
frame=mesh('Snowbank_Arch_Mouth',v,f,[snow,frost,ice],mi);frame['opening_width_m']=.16;frame['opening_crown_m']=.17
# A pair of independent tied-back curtains. Rounded corrugated panels outside the full mouth.
curtains=[]
for side,label in [(-1,'L'),(1,'R')]:
 V=[];F=[];M=[]
 # Each row bottom to top has hem breadth, folds and a gently curved panel.
 # Full curtain x starts .082 (clearance at opening 0.080); thin y .075-.100.
 for j,(z,low,high) in enumerate([(0.018,.085,.124),(.044,.082,.139),(.078,.086,.138),(.110,.094,.131),(.145,.095,.142),(.178,.085,.131)]):
  for i in range(9):
   x=side*(low+(high-low)*i/8);y=.087+(.007 if i%2==0 else .001)+.003*math.sin(j*.9)
   V.append((x,y,z+.003*math.cos(i*math.pi/4) if j not in (0,5) else z))
 # thin closed back shell, 3mm thick
 C=len(V);V += [(x,y-.004,z) for x,y,z in V]
 for j in range(5):
  for i in range(8):
   a=j*9+i;b=a+1;cc=b+9;d=a+9
   for off in (0,C):F.append((a+off,b+off,cc+off,d+off));M.append(1 if i%2==0 else 0)
 for j in range(5):
  for i in (0,8):
   a=j*9+i;b=a+9;F.append((a,b,b+C,a+C));M.append(0)
 for j in (0,5):
  for i in range(8):
   a=j*9+i;b=a+1;F.append((a,b,b+C,a+C));M.append(2)
 # Tie band: detached small warm oat cylinder-like closed eight-sided strip, within panel envelope.
 x0=side*.112;z=.107;y=.094;w=.022
 q=len(V)
 for yy in (.088,.1):
  for i in range(8):
   a=i*math.tau/8;V.append((x0+w*math.cos(a),yy,z+.007*math.sin(a)))
 for i in range(8):
  j=(i+1)%8;F.append((q+i,q+j,q+8+j,q+8+i));M.append(2)
 F.extend([tuple(q+i for i in range(7,-1,-1)),tuple(q+8+i for i in range(8))]);M.extend([2,2])
 o=mesh('Curtain_'+label,V,F,[cloth,clothlight,stitch],M);o['role']='detachable tied-back curtain; no collider';curtains.append(o)
# Optional segmented collider: 14 separate closed convex trapezoid wedges; never convex-hull whole arch.
cols=[]
for k in range(K-1):
 v0=[outer[k],outer[k+1],inner[k+1],inner[k]]
 cv=[(x,y,z) for y in (-.10,.095) for x,z in v0]
 cf=[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
 o=mesh(f'COL_NestSegment_{k:02d}',cv,cf,[proxy],[0]*6,cl);o.hide_render=True;o.display_type='WIRE';cols.append(o)
objects=[frame]+curtains
for o in objects+cols:o.data.calc_loop_triangles();print(o.name,len(o.data.loop_triangles),flush=True)
assert sum(len(o.data.loop_triangles) for o in objects)<=850
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('QA_Camera');cam=bpy.data.objects.new('QA_Camera',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO';cd.ortho_scale=.48
def camera(loc,t=(0,0,.125),scale=.48):cam.location=loc;aim(cam,t);cd.ortho_scale=scale
def lamp(n,loc,p,size):
 d=bpy.data.lights.new('QA_'+n,'AREA');d.energy=p;d.shape='DISK';d.size=size;o=bpy.data.objects.new('QA_'+n,d);s.collection.objects.link(o);o.location=loc;aim(o,(0,0,.12))
lamp('Key',(-.4,.55,.65),18,.5);lamp('Fill',(.5,.3,.4),10,.5);lamp('Rim',(0,-.55,.5),15,.35)
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.22,.25,.30,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.6
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=40;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.resolution_x=s.render.resolution_y=960;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=4;s.view_settings.view_transform='AgX';s.unit_settings.system='METRIC'
def select(group):
 bpy.ops.object.select_all(action='DESELECT')
 for o in group:o.select_set(True)
 bpy.context.view_layer.objects.active=group[0]
def export(group,name):
 select(group);bpy.ops.export_scene.gltf(filepath=str(O/name),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
camera((.36,.65,.35));select(objects);bpy.ops.wm.save_as_mainfile(filepath=str(O/'snowbank-shelter-nest.blend'),compress=True)
export(objects,'snowbank-shelter-nest.glb');export(cols,'snowbank-shelter-nest-collision.glb')
def render(n,loc,scale=.48):
 camera(loc,scale=scale);s.render.filepath=str(O/n);bpy.ops.render.render(write_still=True)
render('three-quarter.png',(.36,.65,.35));render('front.png',(0,.7,.125));render('side.png',(.7,0,.125),.39)
# Detached front curtain layer; same camera, alpha preserved.
frame.hide_render=True
render('curtains-only.png',(0,.7,.125))
