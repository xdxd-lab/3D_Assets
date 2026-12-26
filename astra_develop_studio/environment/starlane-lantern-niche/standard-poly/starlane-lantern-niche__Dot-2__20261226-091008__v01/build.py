import bpy, math, pathlib
from mathutils import Vector
P=pathlib.Path(__file__).parent; O=P if (P/'metadata.md').exists() else P/'delivery';O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def col(n):
 c=bpy.data.collections.new(n);s.collection.children.link(c);return c
body=col('VISUAL_BODY');glow=col('VISUAL_EMISSIVE');collision=col('COLLISION_PROXY')
def rgb(h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(n,h,rough=.58,metal=0,emission=0):
 m=bpy.data.materials.new(n);m.diffuse_color=rgb(h);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=rgb(h);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
 if emission:p.inputs['Emission Color'].default_value=rgb(h);p.inputs['Emission Strength'].default_value=emission
 return m
stone=mat('Pale lavender stone','C6B7DC');white=mat('Ivory porcelain','EFE6E8');gold=mat('Champagne gold','CDA658',.34,.55);dark=mat('Twilight inset','6B668D',.6);lightmat=mat('Warm ivory emissive glass','FFCD85',.35,0,2.5);proxymat=mat('Collision proxy not visible','79B4B1')
def mesh(n,v,f,m,c=body):
 data=bpy.data.meshes.new(n);data.from_pydata(v,[],f);data.update();data.materials.append(m)
 ob=bpy.data.objects.new(n,data);c.objects.link(ob)
 import bmesh
 bm=bmesh.new();bm.from_mesh(data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(data);bm.free();data.update()
 return ob
def solid(n,p,y0,y1,m,c=body):
 N=len(p);v=[(x,y,z) for y in (y0,y1) for x,z in p];f=[tuple(range(N-1,-1,-1)),tuple(range(N,2*N))]
 for i in range(N):
  j=(i+1)%N;f.append((i,j,j+N,i+N))
 return mesh(n,v,f,m,c)
def box(n,x0,x1,y0,y1,z0,z1,m,c=body):
 return solid(n,[(x0,z0),(x1,z0),(x1,z1),(x0,z1)],y0,y1,m,c)
# Profile consists of base + vertical sides + 12-segment semi-elliptical crown.
def prof(rx,bottom,spring,top,seg=12):
 return [(-rx,bottom),(rx,bottom)]+[(rx*math.cos(math.pi*i/seg),spring+(top-spring)*math.sin(math.pi*i/seg)) for i in range(seg+1)]
def ring(n,outer,inner,y0,y1,m):
 N=len(outer);v=[(x,y,z) for y in (y0,y1) for p in (outer,inner) for x,z in p];f=[]
 for i in range(N):
  j=(i+1)%N
  f.extend([(i,j,N+j,N+i),(2*N+i,3*N+i,3*N+j,2*N+j),(i,2*N+i,2*N+j,j),(N+i,N+j,3*N+j,3*N+i)])
 return mesh(n,v,f,m)
# back plate and frame; z=0 at base, rear y=0 flush wall.
outer=prof(.275,0,.625,.9)
p1=prof(.253,.037,.625,.875)
p2=prof(.224,.065,.625,.844)
p3=prof(.205,.087,.625,.817)
p4=prof(.18,.112,.625,.788)
solid('Stone_Backplate',outer,0,.05,stone)
ring('Porcelain_OuterFrame',outer,p1,.05,.155,white)
ring('Lavender_Framed_Reveal',p1,p2,.05,.167,stone)
ring('Gold_Inlay',p2,p3,.05,.193,gold)
ring('Dark_Recess_Walls',p3,p4,.05,.175,dark)
# true independent emissive face, recessed with a flat transparent-free material
em=solid('EMISSIVE_WarmGlass',p4,.091,.13,lightmat,glow)
em['role']='emissive independent mesh; no runtime lights';em['swappable_emission']=True
# A sculpted Art Deco bottom shelf + gold pedestal: depths exactly 0.25.
solid('Ivory_BaseSill',[(-.245,.0),(.245,.0),(.245,.06),(.211,.095),(-.211,.095),(-.245,.06)],.055,.248,white)
box('Gold_BaseBand',-.228,.228,.25-.018,.25,.062,.083,gold)
# Three delicate filigree lines; center small diamond around the inset.
solid('Center_Diamond_Frame',[(-.033,.42),(0,.375),(.033,.42),(0,.465)],.13,.158,gold)
for sign in (-1,1):
 x=sign*.111
 box('Gold_VerticalRail_'+str(sign),x-.007,x+.007,.13,.149,.126,.596,gold)
# top gold keystone small geometry in front of arch, no protrusion past 0.25.
solid('Crown_Knot',[(-.034,.82),(0,.786),(.034,.82),(0,.864)],.195,.218,gold)
box('COL_WallNiche',-.275,.275,0,.25,0,.9,proxymat,collision)
for o in collision.objects:o.hide_render=True;o.display_type='WIRE';o['role']='independent conservative wall collision proxy; optional'
assets=list(body.objects)+list(glow.objects);proxies=list(collision.objects)
for o in assets:o['location_contract']='meters +Z up +Y front; rear plane y=0'
for g in [assets,proxies]:
 for o in g:o.data.calc_loop_triangles()
 print('TRI',len(g),sum(len(o.data.loop_triangles) for o in g),flush=True)
assert sum(len(o.data.loop_triangles) for o in assets)<=900
# studio lighting is preview only and exports omit all lamps.
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('QA_Camera');cam=bpy.data.objects.new('QA_Camera',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO'
def camera(loc,target=(0,.12,.45),scale=1.14):cam.location=loc;aim(cam,target);cd.ortho_scale=scale
def lamp(n,loc,p,size):
 d=bpy.data.lights.new('PREVIEW_'+n,'AREA');d.energy=p;d.shape='DISK';d.size=size;o=bpy.data.objects.new('PREVIEW_'+n,d);s.collection.objects.link(o);o.location=loc;aim(o,(0,.1,.45));return o
lights=[lamp('Key',(-1.1,1.8,1.7),70,1.25),lamp('Fill',(1.25,1.3,.65),42,1.3),lamp('Rim',(.5,-.6,1.5),30,1.1)]
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.17,.17,.17,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.55
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.resolution_x=s.render.resolution_y=960;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=4;s.view_settings.view_transform='AgX';s.view_settings.exposure=0;s.unit_settings.system='METRIC'
def select(group):
 bpy.ops.object.select_all(action='DESELECT')
 for o in group:o.select_set(True)
 bpy.context.view_layer.objects.active=group[0]
def exp(group,name):
 select(group);bpy.ops.export_scene.gltf(filepath=str(O/name),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
camera((1.3,2.2,1.2));select(assets);bpy.ops.wm.save_as_mainfile(filepath=str(O/'starlane-lantern-niche.blend'),compress=True)
exp(assets,'starlane-lantern-niche.glb');exp(proxies,'starlane-lantern-niche-collision.glb')
def render(name,loc,target=(0,.12,.45),scale=1.14):
 camera(loc,target,scale);s.render.filepath=str(O/name);bpy.ops.render.render(write_still=True)
render('three-quarter.png',(1.3,2.2,1.2))
render('front.png',(0,2.6,.45))
render('side.png',(2.4,.1,.45))
# standalone test with all true lights off, ambient zero. No exposure trick.
for o in lights:o.hide_render=True
s.world.node_tree.nodes['Background'].inputs[1].default_value=0
render('emission-only.png',(0,2.6,.45))
print('BUILD_OK',flush=True)
