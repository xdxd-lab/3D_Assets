import bpy,math,pathlib,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view
P=pathlib.Path(__file__).parent;O=P/'delivery';O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def imp(file):
 bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=str(P/file));return [o for o in bpy.context.selected_objects if o.type=='MESH']
head=imp('aurora-bear-head.glb');bpy.context.view_layer.update()
def bvh(obs):
 vs=[];fs=[]
 for o in obs:
  off=len(vs);vs.extend(o.matrix_world@v.co for v in o.data.vertices);fs.extend(tuple(off+i for i in p.vertices) for p in o.data.polygons)
 return BVHTree.FromPolygons(vs,fs)
H=bvh(head)
def surface(x,z):
 p,*_=H.ray_cast(Vector((x,1,z)),Vector((0,-1,0)))
 assert p is not None,(x,z)
 return p.y
def rgb(h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)];return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)
N=24;rs=(.28,.61,1.0);objects=[]
for side,sign in [('L',-1),('R',1)]:
 cx=sign*.140;cz=.741;rx=.038;rz=.020;lift=.0022;pivot=Vector((cx,surface(cx,cz)+lift,cz))
 verts=[(0,0,0)];alphas=[.48]
 for r in rs:
  for n in range(N):
   a=2*math.pi*n/N;x=cx+rx*r*math.cos(a);z=cz+rz*r*math.sin(a)
   verts.append(tuple(Vector((x,surface(x,z)+lift,z))-pivot))
   alphas.append(.48*(1-r*r)**2)
 faces=[]
 for n in range(N):faces.append((0,1+(n+1)%N,1+n))
 for i in range(len(rs)-1):
  a=1+N*i;b=a+N
  for n in range(N):q=(n+1)%N;faces.append((a+n,a+q,b+q,b+n))
 m=bpy.data.meshes.new('AB cheek soft radial '+side);m.from_pydata(verts,[],faces);m.update();m.calc_loop_triangles();assert len(m.loop_triangles)==120
 o=bpy.data.objects.new('AB_Cheek_'+side,m);s.collection.objects.link(o);o.location=pivot
 # Independent material and alpha gradient vertex data; glTF exports COLOR_0 alpha.
 mat=bpy.data.materials.new('Snow rose blush '+side);mat.use_nodes=True;mat.surface_render_method='BLENDED';mat.use_transparency_overlap=False
 bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Roughness'].default_value=.86;bs.inputs['Specular IOR Level'].default_value=.2
 col=m.color_attributes.new(name='COLOR_0',type='FLOAT_COLOR',domain='POINT');h=rgb('DDA2AE')
 for i,a in enumerate(alphas):col.data[i].color=(*h,a)
 vc=mat.node_tree.nodes.new('ShaderNodeVertexColor');vc.layer_name='COLOR_0';mat.node_tree.links.new(vc.outputs['Color'],bs.inputs['Base Color']);mat.node_tree.links.new(vc.outputs['Alpha'],bs.inputs['Alpha']);m.materials.append(mat);mat.diffuse_color=(*h,.48)
 o['artmesh']='AB_Cheek_'+side;o['parameter']='ParamCheek'+side+'Opacity';o['source_color_srgb']='DDA2AE';o['alpha_center']=.48;o['alpha_edge']=0
 objects.append(o)
bpy.context.view_layer.update()
def samples(o):
 m=o.data;vs=[o.matrix_world@v.co for v in m.vertices];m.calc_loop_triangles();dist=[]
 for t in m.loop_triangles:
  A,B,C=[vs[i] for i in t.vertices]
  for u in range(6):
   for v in range(6-u):
    p=(A*(5-u-v)+B*u+C*v)/5;dist.append(p.y-surface(p.x,p.z))
 return dist
for o in objects:
 d=samples(o);assert min(d)>.0004,(o.name,min(d))
 print('clearance',o.name,min(d),max(d),len(d),flush=True)
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96)),('Fill',(1.5,2,1.25),48,3,(.90,.96,1)),('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=48;s.cycles.use_denoising=False;s.render.dither_intensity=0;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1;s.render.threads_mode='FIXED';s.render.threads=4;s.unit_settings.system='METRIC'
s.render.resolution_x=s.render.resolution_y=2048;s.render.resolution_percentage=100;bpy.context.view_layer.update()
meta=[]
for o in objects:
 q=world_to_camera_view(s,cam,o.location);d=samples(o)
 meta.append({'name':o.name,'triangles':120,'dimensions_m':list(o.dimensions),'pivot_m':list(o.location),'pivot_px':[q.x*2048,(1-q.y)*2048],'head_clearance_min_m':min(d),'head_clearance_max_m':max(d),'surface_samples':len(d),'vertex_alpha_min':min(v.color[3] for v in o.data.color_attributes['COLOR_0'].data),'vertex_alpha_max':max(v.color[3] for v in o.data.color_attributes['COLOR_0'].data)})
(O/'geometry.json').write_text(json.dumps(meta,indent=2))
def render(name,res,samples,deg=0):
 rad=math.radians(deg);cam.location=(3*math.sin(rad),3*math.cos(rad),.5);aim(cam,(0,0,.5));s.render.resolution_x=s.render.resolution_y=res;s.cycles.samples=samples;s.render.filepath=str(O/name);bpy.ops.render.render(write_still=True)
qa=head[:]
for fn in ('aurora-bear-torso.glb','aurora-bear-neck.glb','aurora-bear-ear-l.glb','aurora-bear-ear-r.glb','aurora-bear-eye-l.glb','aurora-bear-eye-r.glb','aurora-bear-brow-l.glb','aurora-bear-brow-r.glb','aurora-bear-mouth.glb','aurora-bear-muzzle.glb'):qa+=imp(fn)
def set_visibility(l,r):objects[0].hide_render=not l;objects[1].hide_render=not r
# Identical render setup/head geometry for independent-opacity QA.
set_visibility(0,0);render('qa-no-blush.png',768,32)
set_visibility(1,0);render('qa-left-only.png',768,32)
set_visibility(1,1);render('qa-both.png',768,32)
render('qa-both-minus15.png',768,32,-15);render('qa-both-plus15.png',768,32,15)
for o in qa:bpy.data.objects.remove(o,do_unlink=True)
cam.location=(0,3,.5);aim(cam,(0,0,.5));s.render.resolution_x=s.render.resolution_y=2048;s.cycles.samples=48
bpy.ops.object.select_all(action='DESELECT')
for o in objects:o.select_set(True)
bpy.context.view_layer.objects.active=objects[0]
set_visibility(1,1);bpy.ops.wm.save_as_mainfile(filepath=str(O/'aurora-bear-cheeks.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'aurora-bear-cheeks.glb'),use_selection=True,export_format='GLB',export_animations=False)
render('front-both.png',2048,48)
set_visibility(1,0);render('front-left.png',2048,48)
set_visibility(0,1);render('front-right.png',2048,48)
set_visibility(1,1);render('angle-minus15.png',768,32,-15);render('angle-plus15.png',768,32,15)
print('DONE',flush=True)
