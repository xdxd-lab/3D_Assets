import bpy,math,pathlib,json
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view
from collections import Counter
P=pathlib.Path(__file__).parent;O=P/'delivery';O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def rgba(h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)];return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
m=bpy.data.materials.new('Cloud elephant mist-blue plush with warm pink palm');m.diffuse_color=rgba('91ACBF');m.use_nodes=True
bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=rgba('91ACBF');bs.inputs['Roughness'].default_value=.86;bs.inputs['Specular IOR Level'].default_value=.2
vc=m.node_tree.nodes.new('ShaderNodeVertexColor');vc.layer_name='COLOR_0';m.node_tree.links.new(vc.outputs['Color'],bs.inputs['Base Color'])
root=Vector((-.26,0,.27))
# Rounded elephant plush forepaw, three subtle distal scallops and restrained warm palm.
controls=[(.030,0,0,.016,.017),(.020,0,0,.026,.024),(.009,-.001,0,.033,.029),(0,-.003,.001,.037,.032),(-.013,-.005,.003,.043,.034),(-.028,-.007,.006,.052,.035),(-.043,-.007,.009,.056,.035),(-.056,-.006,.011,.056,.030),(-.068,-.004,.013,.047,.024),(-.078,-.003,.015,.030,.016),(-.083,-.002,.016,.013,.008)]
N=20;R=18
def sample(i):
 q=i/(R-1)*(len(controls)-1);k=min(int(q),len(controls)-2);u=q-k;return [(1-u)*a+u*b for a,b in zip(controls[k],controls[k+1])]
def ease(a,b,x):
 q=max(0,min(1,(x-a)/(b-a)));return q*q*(3-2*q)
verts=[];opened=[];faces=[]
for i in range(R):
 z,x,y,rx,ry=sample(i);t=i/(R-1);spread=ease(.36,.78,t)
 for k in range(N):
  a=2*math.pi*k/N;cx=math.cos(a);cy=math.sin(a);scallop=.003*ease(.64,.87,t)*math.cos(3*math.pi*cx)**2
  verts.append((x+rx*cx,y+ry*cy,z-scallop))
  opened.append((x+rx*cx*(1+.27*spread),y+ry*cy-.009*spread,z-scallop-.009*spread))
for i in range(R-1):
 for k in range(N):
  q=(k+1)%N;faces.append((i*N+k,i*N+q,(i+1)*N+q,(i+1)*N+k))
top=len(verts);verts.append((0,0,.034));opened.append((0,0,.034));bot=len(verts);verts.append((-.002,.016,-.09));opened.append((-.002,.007,-.099))
for k in range(N):
 q=(k+1)%N;faces.extend([(top,q,k),(bot,(R-1)*N+k,(R-1)*N+q)])
mesh=bpy.data.meshes.new('CE left front paw plush');mesh.from_pydata(verts,[],faces);mesh.update();mesh.materials.append(m);o=bpy.data.objects.new('CE_Hand_L',mesh);s.collection.objects.link(o);o.location=root
col=mesh.color_attributes.new(name='COLOR_0',type='FLOAT_COLOR',domain='POINT');white=rgba('91ACBF');pad=rgba('D7A9A3');crease=rgba('39485C')
for i in range(R):
 t=i/(R-1)
 for k in range(N):
  ang=2*math.pi*k/N;front=max(0,math.sin(ang));p=.68*ease(.29,.54,t)*(1-ease(.84,.98,t))*front**4
  c=tuple(a+(b-a)*p for a,b in zip(white,pad))
  groove=.07*ease(.65,.80,t)*(1-ease(.92,.99,t))*front**5*math.cos(3*math.pi*math.cos(ang))**2
  col.data[i*N+k].color=tuple(a+(b-a)*groove for a,b in zip(c,crease))
col.data[top].color=col.data[bot].color=white
for f in mesh.polygons:f.use_smooth=True
o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
mesh.calc_loop_triangles();assert len(mesh.loop_triangles)==720
assert all(n==2 for n in Counter(tuple(sorted((f.vertices[i],f.vertices[(i+1)%len(f.vertices)]))) for f in mesh.polygons for i in range(len(f.vertices))).values())
o.shape_key_add(name='Basis');shape=o.shape_key_add(name='Open')
for i,p in enumerate(opened):shape.data[i].co=p
shape.slider_min=0;shape.slider_max=1
o['artmesh']='CE_Hand_L';o['parameter']='ParamHandLOpen';o['wrist_m']=list(root);o['hidden_fill_m']=.034
def imp(fn):
 bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=str(P/fn));a=next(a for a in bpy.context.selected_objects if a.type=='MESH');a.name='QA_ONLY '+fn;a.hide_render=True;return a
fore=imp('reference-forearm-l.glb');upper=imp('reference-upper-arm-l.glb');bpy.context.view_layer.update()
foremat=fore.matrix_world.copy();uppermat=upper.matrix_world.copy();pmat=o.matrix_world.copy()
def tree(a):return BVHTree.FromObject(a,bpy.context.evaluated_depsgraph_get())
def inside(a,b,p,d):
 inv=a.matrix_world.inverted();p=inv@p;d=(inv.to_3x3()@Vector(d)).normalized();n=0
 for i in range(20):
  h,*_=b.ray_cast(p,d)
  if h is None:break
  p=h+d*1e-6;n+=1
 return n%2==1
def points(o):
 ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh();pts=[ev.matrix_world@v.co for v in me.vertices];ev.to_mesh_clear();return pts
def overlap():
 pts=points(o);b=tree(fore);c=sum(inside(fore,b,p,(.831,.371,.191)) for p in pts);d=sum(inside(fore,b,p,(-.261,1,.311)) for p in pts);assert c==d and c>20,(c,d)
 return c
stats=[]
for i in range(11):
 shape.value=i/10;bpy.context.view_layer.update();stats.append({'open':i/10,'forearm_overlap_vertices':overlap(),'dimensions_m':list(o.evaluated_get(bpy.context.evaluated_depsgraph_get()).dimensions)})
# Parent transformations apply to both forearm and paw, then independent wrist flex.
def about(p,deg):
 return Matrix.Translation(p)@Matrix.Rotation(math.radians(deg),4,'Y')@Matrix.Translation(-p)
def posed(elbow,wrist):
 T=about(Vector((-.245,0,.40)),elbow);fore.matrix_world=T@foremat;o.matrix_world=T@about(root,wrist)@pmat;bpy.context.view_layer.update()
rows=[]
for e in (-30,0,30):
 for w in (-30,0,30):
  for v in (0,1):
   shape.value=v;posed(e,w);c=overlap();err=(o.matrix_world.translation-about(Vector((-.245,0,.40)),e)@root).length;assert err<1e-6
   rows.append({'elbow_deg':e,'wrist_deg':w,'open':v,'overlapping_vertices':c,'pivot_error_m':err})
posed(0,0);shape.value=0
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96)),('Fill',(1.5,2,1.25),48,3,(.90,.96,1)),('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=48;s.cycles.use_denoising=False;s.render.dither_intensity=0;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1;s.render.threads_mode='FIXED';s.render.threads=4;s.unit_settings.system='METRIC'
s.render.resolution_x=s.render.resolution_y=2048;s.render.resolution_percentage=100;bpy.context.view_layer.update()
q=world_to_camera_view(s,cam,root)
(O/'geometry.json').write_text(json.dumps({'triangles':720,'vertices':len(verts),'pivot_m':list(root),'pivot_px':[q.x*2048,(1-q.y)*2048],'morph':stats,'chain':rows},indent=2));print('PASS overlap',min(t['forearm_overlap_vertices'] for t in stats),min(t['overlapping_vertices'] for t in rows),flush=True)
def render(name,res,samples,deg=0):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5));s.render.resolution_x=s.render.resolution_y=res;s.cycles.samples=samples;s.render.filepath=str(O/name);bpy.ops.render.render(write_still=True)
fore.hide_render=False;upper.hide_render=False
for val,e,w,name in [(0,0,0,'qa-relaxed.png'),(1,0,0,'qa-open.png'),(1,30,25,'qa-chain.png')]:
 shape.value=val;posed(e,w);render(name,1024,24)
posed(0,0);shape.value=0
for a in (fore,upper):bpy.data.objects.remove(a,do_unlink=True)
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;s.render.resolution_x=s.render.resolution_y=2048;s.cycles.samples=48
bpy.ops.wm.save_as_mainfile(filepath=str(O/'cloud-elephant-hand-l.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'cloud-elephant-hand-l.glb'),use_selection=True,export_format='GLB',export_morph=True,export_animations=False)
render('front.png',2048,48);shape.value=1;render('open-front.png',2048,48);shape.value=0
render('angle-minus15.png',768,32,-15);render('angle-plus15.png',768,32,15)
print('DONE',flush=True)
