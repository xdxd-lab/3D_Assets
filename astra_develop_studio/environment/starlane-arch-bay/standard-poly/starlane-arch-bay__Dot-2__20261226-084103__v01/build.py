import bpy, math, pathlib, json
from mathutils import Vector
P=pathlib.Path(__file__).parent; O=P if (P/'metadata.md').exists() else P/'delivery'
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def col(n):
 c=bpy.data.collections.new(n);s.collection.children.link(c);return c
visual=col('ARCH_VISUAL');collision=col('ARCH_COLLISION');qa=col('PREVIEW_ONLY')
def rgb(h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(n,h,rough=.58,metal=0):
 m=bpy.data.materials.new(n);m.diffuse_color=rgb(h);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=rgb(h);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;return m
stone=mat('Pale lavender porcelain','C4B7DF');white=mat('Ivory violet stone','EDE6F4');gold=mat('Champagne gold','D9AD58',.34,.48);shade=mat('Twilight lavender inset','8C83AC',.63);proxy=mat('Collision proxy (exclude from visual)','77CBBC')
def mesh(n,v,f,m,c=visual):
 data=bpy.data.meshes.new(n);data.from_pydata(v,[],f);data.update();data.materials.append(m)
 o=bpy.data.objects.new(n,data);c.objects.link(o)
 import bmesh
 bm=bmesh.new();bm.from_mesh(data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(data);bm.free();data.update()
 return o
def box(n,x0,x1,y0,y1,z0,z1,m,c=visual,bevel=0):
 v=[(x,y,z) for z in (z0,z1) for y in (y0,y1) for x in (x0,x1)]
 o=mesh(n,v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,c)
 if bevel and 'Plinth' in n:
  b=o.modifiers.new('Restrained chamfer','BEVEL');b.width=bevel;b.segments=1
  bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier=b.name)
 return o
def arch(n,rx0,rz0,rx1,rz1,y0,y1,m,c=visual,segments=10):
 v=[]
 for i in range(segments+1):
  a=math.pi*i/segments
  for y in (y0,y1):
   for rx,rz in ((rx0,rz0),(rx1,rz1)):
    v.append((rx*math.cos(a),y,5+rz*math.sin(a)))
 f=[]
 for i in range(segments):
  j=i*4;k=j+4
  for l,r in ((0,1),(1,3),(3,2),(2,0)):
   f.append((j+l,j+r,k+r,k+l))
 f.extend([(0,2,3,1),(segments*4,segments*4+1,segments*4+3,segments*4+2)])
 return mesh(n,v,f,m,c)
# origin center at entrance ground; seams y=0 and y=4.
for sign,side in [(-1,'L'),(1,'R')]:
 def piece(n,inner,outer,y0,y1,z0,z1,m,b=0):
  x0,x1=(inner,outer) if sign>0 else (-outer,-inner)
  return box(side+'_'+n,x0,x1,y0,y1,z0,z1,m,bevel=b)
 # pier plinth and capital at each portal; slim continuous longitudinal beam.
 for idx,y in enumerate((0.5,3.5)):
  p=f'Portal{idx+1}'
  piece(p+'_Plinth',3,3.62,y-.5,y+.5,0,.26,white,.035)
  piece(p+'_BaseGold',3.02,3.57,y-.45,y+.45,.26,.34,gold,.012)
  piece(p+'_Shaft',3.08,3.49,y-.31,y+.31,.34,4.67,stone,.045)
  piece(p+'_FrontFlute',3.10,3.44,y-.34,y-.31,.55,4.45,white,.012)
  piece(p+'_ReverseFlute',3.10,3.44,y+.31,y+.34,.55,4.45,white,.012)
  piece(p+'_Capital',3,3.59,y-.44,y+.44,4.67,4.94,white,.03)
  piece(p+'_GoldNeck',3,3.63,y-.48,y+.48,4.94,5,gold,.012)
 piece('UpperLongitudinalTie',3.25,3.55,0,4,4.2,4.48,shade,.025)
 piece('LongitudinalGold',3.25,3.58,0,4,4.48,4.55,gold,.01)
# handsome pale vault ribs plus edge gold insets, repeated with compact spacing
for idx,y in enumerate((.5,3.5)):
 p=f'Portal{idx+1}'
 arch(p+'_ArchBody',3,1.55,3.61,2.06,y-.42,y+.42,stone)
 for end,y0,y1 in [('Front',y-.5,y-.42),('Back',y+.42,y+.5)]:
  arch(p+'_'+end+'_IvoryInner',3,1.55,3.45,1.92,y0,y1,white)
  arch(p+'_'+end+'_GoldOuter',3.45,1.92,3.55,2.01,y0,y1,gold)
  arch(p+'_'+end+'_IvoryRim',3.55,2.01,3.61,2.06,y0,y1,white)
# two slimmer longitudinal ties across portals at the crown and shoulders
box('Crown_Link',-.16,.16,.5,3.5,6.78,7.06,white,bevel=.02)
box('Crown_Gold_Ribbon',-.08,.08,.5,3.5,7.06,7.10,gold,bevel=.01)
# collision intentionally sparse, conservatively covers traversable aperture. exact body arch profile.
for sign,side in [(-1,'L'),(1,'R')]:
 for idx,y in enumerate((.5,3.5)):
  x0,x1=(3,3.63) if sign>0 else (-3.63,-3)
  box('COL_'+side+'_Pier'+str(idx+1),x0,x1,y-.5,y+.5,0,5,proxy,collision)
 x0,x1=(3.25,3.58) if sign>0 else (-3.58,-3.25)
 box('COL_'+side+'_LongitudinalTie',x0,x1,0,4,4.2,4.55,proxy,collision)
for idx,y in enumerate((.5,3.5)):
 arch('COL_Arch'+str(idx+1),3,1.55,3.61,2.06,y-.5,y+.5,proxy,collision,10)
box('COL_Crown',-.16,.16,.5,3.5,6.78,7.10,proxy,collision)
assets=list(visual.objects);colliders=list(collision.objects)
for o in assets:o['role']='visual';o['seam_y_m']=[0,4]
for o in colliders:
 o['role']='collision proxy; separate import';o.display_type='WIRE';o.hide_render=True
for group in (assets,colliders):
 for o in group:o.data.calc_loop_triangles()
 print('TRI',len(group),sum(len(o.data.loop_triangles) for o in group),flush=True)
assert sum(len(o.data.loop_triangles) for o in assets)<=1800
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Camera');cam=bpy.data.objects.new('Camera',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO'
def camera(loc,target,scale):cam.location=loc;aim(cam,target);cd.ortho_scale=scale
def light(n,loc,p,size):
 d=bpy.data.lights.new(n,'AREA');d.energy=p;d.shape='DISK';d.size=size;o=bpy.data.objects.new(n,d);s.collection.objects.link(o);o.location=loc;aim(o,(0,2,3.5))
light('Key',(4,-8,12),2400,9);light('Fill',(-8,-2,7),1700,9);light('Rim',(0,7,11),2800,7)
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.24,.24,.24,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.55
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=40;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.resolution_x=s.render.resolution_y=960;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=4;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=-.65;s.unit_settings.system='METRIC'
def select(group):
 bpy.ops.object.select_all(action='DESELECT')
 for o in group:o.select_set(True)
 bpy.context.view_layer.objects.active=group[0]
def exp(group,name):
 select(group);bpy.ops.export_scene.gltf(filepath=str(O/name),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
camera((11,-15,10),(0,2,3.5),12)
select(assets);bpy.ops.wm.save_as_mainfile(filepath=str(O/'starlane-arch-bay.blend'),compress=True)
exp(assets,'starlane-arch-bay.glb');exp(colliders,'starlane-arch-bay-collision.glb')
def render(name,loc,target,scale):
 camera(loc,target,scale);s.render.filepath=str(O/name);bpy.ops.render.render(write_still=True)
render('three-quarter.png',(11,-15,10),(0,2,3.5),12)
render('front.png',(0,-20,3.55),(0,0,3.55),9.2)
render('side.png',(18,2,5),(0,2,3.55),9.2)
# exact modular duplicate at Y+4, separately previewed; not saved or exported.
for a in assets:
 b=a.copy();b.data=a.data;b.location.y+=4;qa.objects.link(b)
render('join-preview.png',(14,-14,11),(0,4,3.55),15)
print('BUILD_OK',flush=True)
