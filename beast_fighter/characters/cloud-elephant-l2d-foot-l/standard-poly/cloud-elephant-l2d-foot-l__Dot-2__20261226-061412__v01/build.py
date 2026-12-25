import bpy, math, pathlib, json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import Counter
from bpy_extras.object_utils import world_to_camera_view
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def rgba(h):
    v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(name,h):
    m=bpy.data.materials.new(name);m.diffuse_color=rgba(h);m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=rgba(h);bs.inputs['Roughness'].default_value=.87;bs.inputs['Sheen Weight'].default_value=.2
    return m
m=mat('Elephant mist blue and subtle toe shading','91ACBF');nt=m.node_tree;vc=nt.nodes.new('ShaderNodeVertexColor');vc.layer_name='COLOR_0';nt.links.new(vc.outputs['Color'],nt.nodes.get('Principled BSDF').inputs['Base Color'])
gray=mat('QA gray actual shin','959BA1')
root=Vector((-.10,0,.05))
# Flat closed sole at world Z=0, broad forward toe and rounded upper ankle cap.
controls=[(-.05,.025,.045,.052),(-.047,.026,.055,.062),(-.039,.028,.061,.069),(-.029,.028,.063,.071),(-.019,.024,.061,.068),(-.009,.016,.055,.059),(0,.007,.049,.049),(.010,.002,.044,.041),(.020,0,.036,.034),(.025,0,.028,.026),(.029,0,.016,.015)]
N=18;R=18
def sample(i):
 q=i/(R-1)*(len(controls)-1);k=min(int(q),len(controls)-2);u=q-k
 return [(1-u)*a+u*b for a,b in zip(controls[k],controls[k+1])]
verts=[];faces=[]
for i in range(R):
 z,y,rx,ry=sample(i)
 for k in range(N):
  a=2*math.pi*k/N;cx=math.cos(a);cy=math.sin(a)
  # rounded toe lobes deliberately subtle, flush sole (no claws)
  toe=.0018*max(0,cy)**4*math.cos(3*math.pi*cx)**2*max(0,1-abs(z+.025)/.028)
  verts.append((rx*cx,y+ry*cy-toe,z))
for i in range(R-1):
 for k in range(N):
  q=(k+1)%N;faces.append((i*N+k,i*N+q,(i+1)*N+q,(i+1)*N+k))
bot=len(verts);verts.append((0,.023,-.05));top=len(verts);verts.append((0,0,.032))
for k in range(N):
 q=(k+1)%N;faces.extend([(bot,q,k),(top,(R-1)*N+k,(R-1)*N+q)])
mesh=bpy.data.meshes.new('elephant-left-foot-soft-solid');mesh.from_pydata(verts,[],faces);mesh.update();mesh.materials.append(m)
paw=bpy.data.objects.new('CE_Foot_L',mesh);s.collection.objects.link(paw);paw.location=root
col=mesh.color_attributes.new(name='COLOR_0',type='FLOAT_COLOR',domain='POINT');outer=rgba('91ACBF');cream=rgba('BCD0D9');cocoa=rgba('39485C')
for i in range(R):
 z,y,rx,ry=sample(i)
 for k in range(N):
  ang=2*math.pi*k/N;front=max(0,math.sin(ang));toe=.16*front**3*max(0,1-abs(z+.024)/.035)
  c=tuple(a+(b-a)*toe for a,b in zip(outer,cream))
  groove=.065*front**4*math.cos(3*math.pi*math.cos(ang))**2*max(0,1-abs(z+.021)/.025)
  col.data[i*N+k].color=tuple(a+(b-a)*groove for a,b in zip(c,cocoa))
col.data[top].color=col.data[bot].color=outer
for q in mesh.polygons:q.use_smooth=True
bpy.context.view_layer.objects.active=paw;paw.select_set(True)
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
paw['asset_part']='cloud elephant left foot (X<0)';paw['live2d_parameter']='ParamFootLAngle';paw['ankle_m']=list(root);paw['hidden_fill_m']=.032
paw.rotation_mode='XYZ'
for f,deg in [(1,0),(10,-30),(20,30),(30,0)]:
 paw.rotation_euler=(math.radians(deg),0,0);paw.keyframe_insert(data_path='rotation_euler',frame=f)
s.frame_start=1;s.frame_end=30;s.frame_set(1)
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Common layered orthographic 1.25m');cam=bpy.data.objects.new('Camera_CommonFront',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
def light(name,loc,power,size,color):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o,(0,0,.75))
light('Key softbox',(-1.8,2,2.8),88,3.5,(1,.99,.96));light('Fill softbox',(1.5,2,1.25),48,3,(.90,.96,1));light('Edge softbox',(0,-1.7,2.2),58,2.8,(.94,.97,1))
s.world=bpy.data.worlds.new('Neutral ambient');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=48;s.cycles.use_denoising=False
s.render.dither_intensity=0;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.film_transparent=True;s.render.resolution_x=s.render.resolution_y=2048;s.render.resolution_percentage=100
s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.unit_settings.system='METRIC';s.unit_settings.scale_length=1;s.render.threads_mode='FIXED';s.render.threads=4
bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=str(P/'reference-shin-l.glb'));fore=next(o for o in bpy.context.selected_objects if o.type=='MESH');fore.name='QA_ONLY actual shin 395';fore.animation_data_clear();fore.rotation_euler=(0,0,0);fore.data=fore.data.copy();fore.data.materials.clear();fore.data.materials.append(gray);fore.hide_render=True;fore.hide_viewport=False
bpy.context.view_layer.update();tree=BVHTree.FromObject(fore,bpy.context.evaluated_depsgraph_get())
def inside(p,d):
 p=fore.matrix_world.inverted()@p;d=Vector(d).normalized();n=0
 for i in range(20):
  hit,_,_,_=tree.ray_cast(p,d)
  if hit is None:break
  n+=1;p=hit+d*1e-6
 return n%2==1
mesh.calc_loop_triangles();edges=Counter(tuple(sorted((q.vertices[k],q.vertices[(k+1)%len(q.vertices)]))) for q in mesh.polygons for k in range(len(q.vertices)))
assert all(n==2 for n in edges.values()) and len(mesh.loop_triangles)==648
pts=[paw.matrix_world@v.co for v in mesh.vertices];sole=[p for p in pts if abs(p.z)<1e-7];assert len(sole)==19 and min(p.z for p in pts)>=-1e-7
action=paw.animation_data.action;paw.animation_data.action=None;stats=[]
for ax in (0,1):
 for deg in range(-30,31,5):
  r=[0,0,0];r[ax]=math.radians(deg);paw.rotation_euler=r;bpy.context.view_layer.update()
  pts=[paw.matrix_world@v.co for v in mesh.vertices];c=sum(inside(p,(.831,.371,.191)) for p in pts);d=sum(inside(p,(-.261,1,.311)) for p in pts)
  assert c==d and c>5,(ax,deg,c,d)
  stats.append({'axis':'XY'[ax],'angle_deg':deg,'actual_shin_overlap_vertices':c,'min_z_m':min(p.z for p in pts)})
paw.animation_data.action=action;s.frame_set(1);bpy.context.view_layer.update();q=world_to_camera_view(s,cam,root)
(O/'validation-geometry.json').write_text(json.dumps({'triangles':648,'vertices':len(verts),'faces':len(faces),'edges':len(edges),'pivot':list(root),'pivot_px_top_left':[q.x*2048,(1-q.y)*2048],'dimensions_m':list(paw.dimensions),'neutral_sole_vertices':len(sole),'neutral_ground_z_m':min(p.z for p in [paw.matrix_world@v.co for v in mesh.vertices]),'poses':stats},indent=2))
print('STATS',stats,flush=True)
def select_paw():
 bpy.ops.object.select_all(action='DESELECT');paw.select_set(True);bpy.context.view_layer.objects.active=paw
bpy.data.objects.remove(fore,do_unlink=True);select_paw();bpy.ops.wm.save_as_mainfile(filepath=str(O/'cloud-elephant-foot-l.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'cloud-elephant-foot-l.glb'),export_format='GLB',use_selection=True,export_animations=False)
def render(name,deg=0,pct=100,samples=32):
 a=math.radians(deg);cam.location=(3*math.sin(a),3*math.cos(a),.5);aim(cam,(0,0,.5));s.render.resolution_percentage=100;s.render.resolution_x=s.render.resolution_y=round(2048*pct/100);s.cycles.samples=samples;s.render.filepath=str(O/name);bpy.ops.render.render(write_still=True)
render('front.png');render('angle-minus15.png',-15,37.5);render('angle-plus15.png',15,37.5)
bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=str(P/'reference-shin-l.glb'));fore=next(o for o in bpy.context.selected_objects if o.type=='MESH')
for f,name in [(1,'qa-neutral.png'),(10,'qa-minus30.png'),(20,'qa-plus30.png')]:
 s.frame_set(f);render(name,30 if f!=1 else 0,50,16)
