import bpy, math, pathlib
from mathutils import Vector
P=pathlib.Path(__file__).parent; O=P if (P/'metadata.md').exists() else P/'delivery';O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def col(n):
 c=bpy.data.collections.new(n);s.collection.children.link(c);return c
visual=col('VISUAL_SPANDREL');collision=col('COLLISION_SEPARATE_CONVEX_SECTIONS');clear=col('PASSAGE_CLEARANCE_NOT_COLLISION');qa=col('QA_ONLY')
def rgb(h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(n,h,rough=.65,metal=0):
 m=bpy.data.materials.new(n);m.diffuse_color=rgb(h);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=rgb(h);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;return m
sand=mat('Honey sandstone','C6A57B');cream=mat('Limestone arch ivory','F1DCB7');gold=mat('Champagne gold','C9A05C',.4,.35);teal=mat('Glazed aqua channel','70B1B4',.3,.12);shadow=mat('Burnt sandstone joints','8C7258');proxy=mat('Collision proxies','7AB4B2');passmat=mat('Passage witness only','62CBD2');qmat=mat('QA-column geometry','D1C5AA')
def mesh(n,v,f,m,c=visual):
 data=bpy.data.meshes.new(n);data.from_pydata(v,[],f);data.update();data.materials.append(m)
 o=bpy.data.objects.new(n,data);c.objects.link(o)
 import bmesh
 bm=bmesh.new();bm.from_mesh(data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(data);bm.free();data.update()
 return o
def solid(n,p,y0,y1,m,c=visual):
 N=len(p);v=[(x,y,z) for y in (y0,y1) for x,z in p];f=[tuple(range(N-1,-1,-1)),tuple(range(N,2*N))]
 for i in range(N):
  j=(i+1)%N;f.append((i,j,j+N,i+N))
 return mesh(n,v,f,m,c)
def box(n,x0,x1,y0,y1,z0,z1,m,c=visual):return solid(n,[(x0,z0),(x1,z0),(x1,z1),(x0,z1)],y0,y1,m,c)
N=14
def arc(rx,rz):return [(rx*math.cos(math.pi*i/N),rz*math.sin(math.pi*i/N)) for i in range(N+1)]
def ring(n,rx0,rz0,rx1,rz1,y0,y1,m):
 v=[]
 for (x0,z0),(x1,z1) in zip(arc(rx0,rz0),arc(rx1,rz1)):
  v.extend([(x0,y0,z0),(x1,y0,z1),(x0,y1,z0),(x1,y1,z1)])
 f=[]
 for i in range(N):
  j=i*4;k=j+4
  for l,r in ((0,1),(1,3),(3,2),(2,0)):f.append((j+l,j+r,k+r,k+l))
 f.extend([(0,2,3,1),(N*4,N*4+1,N*4+3,N*4+2)])
 return mesh(n,v,f,m)
# Right/left supports have x span 2.00..2.45, flat contact z=0; aperture spans4m.
# Arch inner rise 1.25, outer shoulder radius 2.30/rise1.48.
ring('Arch_Structural_Ring',2,1.25,2.30,1.48,-.39,.39,cream)
for side,lo,hi in [('Front',.39,.45),('Back',-.45,-.39)]:
 ring(side+'_IvoryVoussoir',2,1.25,2.08,1.31,lo,hi,cream)
 ring(side+'_GoldInlay',2.08,1.31,2.13,1.355,lo,hi,gold)
 ring(side+'_OuterVoussoir',2.13,1.355,2.30,1.48,lo,hi,cream)
# spandrel - individual convex trapezoids meeting at internal boundaries
outer=arc(2.30,1.48);inner=arc(2,1.25);top=1.78
for i in range(N):
 x0,z0=outer[i];x1,z1=outer[i+1]
 solid('Spandrel_%02d'%i,[(x0,z0),(x1,z1),(x1,top),(x0,top)],-.45,.45,sand)
 # independent convex understructure proxies, never combined into a single hull
 a,b=inner[i],inner[i+1]
 solid('COL_Section_%02d'%i,[a,b,(b[0],1.98),(a[0],1.98)],-.45,.45,proxy,collision)
for side,sgn in [('L',-1),('R',1)]:
 x0,x1=sorted([2.30*sgn,2.45*sgn]);box(side+'_OuterAbutment',x0,x1,-.45,.45,0,top,sand)
 x0,x1=sorted([2*sgn,2.45*sgn]);box('COL_'+side+'_ColumnCap',x0,x1,-.45,.45,0,1.98,proxy,collision)
# top trough: no fluid simulation; a visible glazed shallow channel and edge strips.
box('Deck_Coping',-2.45,2.45,-.45,.45,1.78,1.86,cream)
box('Water_Channel_Visual',-2.45,2.45,-.30,.30,1.86,1.875,teal)
for side,sgn in [('L',-1),('R',1)]:
 y0,y1=sorted([.30*sgn,.45*sgn]);box('Parapet_'+side,-2.45,2.45,y0,y1,1.86,1.96,sand)
 y0,y1=sorted([.31*sgn,.44*sgn]);box('Gold_Cap_'+side,-2.45,2.45,y0,y1,1.96,1.98,gold)
# actual positive clearance volume (hypothetical 4m columns); not a physics collider.
passage=solid('PASSAGE_POSITIVE_CLEARANCE_NOT_SOLID',[(-2,-4),(2,-4)]+inner,-.45,.45,passmat,clear)
passage['role']='positive clearance envelope; DO NOT add as collider';passage.display_type='WIRE';passage.hide_render=True
for o in collision.objects:o['role']='collision proxy segment; maintain separate nodes; never merge into hull';o.display_type='WIRE';o.hide_render=True
assets=list(visual.objects);colliders=list(collision.objects);clearance=list(clear.objects)
for group in [assets,colliders,clearance]:
 for o in group:o.data.calc_loop_triangles()
 print('TRI',len(group),sum(len(o.data.loop_triangles) for o in group),flush=True)
assert sum(len(o.data.loop_triangles) for o in assets)<=1400
# Studio only; exported asset has no lights.
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('QA_Camera');cam=bpy.data.objects.new('QA_Camera',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO'
def camera(loc,t=(0,0,1.0),scale=6.0):cam.location=loc;aim(cam,t);cd.ortho_scale=scale
def lamp(n,loc,p,size):
 d=bpy.data.lights.new('PREVIEW_'+n,'AREA');d.energy=p;d.shape='DISK';d.size=size;o=bpy.data.objects.new('PREVIEW_'+n,d);s.collection.objects.link(o);o.location=loc;aim(o,(0,0,1))
lamp('Key',(-4,7,6),700,5);lamp('Fill',(5,4,3),450,5);lamp('Rim',(0,-5,6),800,5)
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.22,.22,.22,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.55
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=24;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.resolution_x=s.render.resolution_y=960;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=4;s.view_settings.view_transform='AgX';s.view_settings.exposure=.0;s.unit_settings.system='METRIC'
def select(group):
 bpy.ops.object.select_all(action='DESELECT')
 for o in group:o.select_set(True)
 bpy.context.view_layer.objects.active=group[0]
def exp(group,name):
 select(group);bpy.ops.export_scene.gltf(filepath=str(O/name),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
camera((7,9,5));select(assets);bpy.ops.wm.save_as_mainfile(filepath=str(O/'dune-aqueduct-spandrel.blend'),compress=True)
exp(assets,'dune-aqueduct-spandrel.glb');exp(colliders,'dune-aqueduct-spandrel-collision.glb');exp(clearance,'dune-aqueduct-spandrel-clearance.glb')
def render(n,loc,t=(0,0,1),scale=6):
 camera(loc,t,scale);s.render.filepath=str(O/n);bpy.ops.render.render(write_still=True)
render('three-quarter.png',(7,9,5))
render('front.png',(0,10,1))
render('side.png',(10,0,1),scale=3.2)
# illustrate mounting on two placeholder column tops; omit from actual model.
for sg in (-1,1):
 a,b=sorted([2*sg,2.45*sg])
 box('QA_Column_'+str(sg),a,b,-.45,.45,-4,0,qmat,qa)
render('qa-column-join.png',(7,10,4),(0,0,-1),7.5)
print('BUILD_OK',flush=True)
