import bpy,math,os
from mathutils import Vector
from math import exp,sin,pi
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
def mat(name,col,r=.48):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=r;return m
amber=mat('01 | Warm ochre toe lobes',(.48,.155,.028));web=mat('02 | Muted amber webbing',(.39,.106,.016),.56);sole=mat('03 | Tawny flat sole',(.247,.078,.024),.65)
bg=mat('Studio | powder blue',(.083,.176,.245),.65)
asset=bpy.data.collections.new('ASSET | penguin webbed foot');s.collection.children.link(asset)
studio=bpy.data.collections.new('STUDIO | not exported');s.collection.children.link(studio)
def st(o):
 for c in list(o.users_collection):c.objects.unlink(o)
 studio.objects.link(o)
def g(x,c,w):return exp(-((x-c)/w)**2)
def geo(u,t):
 width=.040+.082*sin(pi*.65*t)
 x=width*u
 back=.046+.022*(1-u*u)
 front=-.120+.024*abs(u)**3-.035*g(u,0,.26)-.028*(g(u,.67,.20)+g(u,-.67,.20))
 y=(1-t)*back+t*front
 ridge=max(g(u,0,.22),g(u,.67,.17),g(u,-.67,.17))
 heel=.045*g(t,.29,.25)*(1-.60*u*u)
 webheight=.009+.010*(1-u*u)*(1-t)
 toeheight=.024*ridge*g(t,.80,.29)*(1-abs(u)**6)
 z=(webheight+heel+toeheight)*(.77+.23*(1-u*u))*(1-.48*t**12)
 return (x,y,z)
n=25;k=9
coords=[geo((i-12)/12,j/(k-1)) for j in range(k) for i in range(n)]
v=coords+[(x,y,0) for x,y,z in coords]
faces=[];materials=[]
def f(p,m):faces.append(p);materials.append(m)
for j in range(k-1):
 for i in range(n-1):
  a=j*n+i;b=a+1;c=b+n;d=a+n
  u=(i+.5-12)/12;ma=1 if j>=4 and .19<abs(u)<.53 else 0
  f((a,d,c,b),ma)
  f(tuple(k*n+q for q in (a,b,c,d)),2)
# The upper perimeter travels clockwise (viewed from +Z); reverse side shares edge opposite.
outline=list(range(n))+[j*n+n-1 for j in range(1,k)]+list(range(k*n-2,(k-1)*n-1,-1))+[j*n for j in range(k-2,0,-1)]
for i,a in enumerate(outline):
 b=outline[(i+1)%len(outline)];f((a,b,b+k*n,a+k*n),1 if a//n>4 and .19<abs((a%n-12)/12)<.53 else 0)
me=bpy.data.meshes.new('Continuous webbed foot mesh');me.from_pydata(v,[],faces);me.update()
o=bpy.data.objects.new('PENGUIN_WEBBED_FOOT',me);asset.objects.link(o)
for m in [amber,web,sole]:me.materials.append(m)
for i,p in enumerate(me.polygons):p.material_index=materials[i];p.use_smooth=i<2*(k-1)*(n-1) and i%2==0
o['origin']='At ground plane under ankle centre: Z=0; -Y forward; +X right.'
o['scope']='One static modular foot, three rounded toes, two continuous web valleys; no character, rig or game integration.'
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.0003));p=bpy.context.object;st(p);p.data.materials.append(bg)
def point(ob,pos):ob.rotation_euler=(Vector(pos)-ob.location).to_track_quat('-Z','Y').to_euler()
def area(name,loc,w,sz,color):
 d=bpy.data.lights.new(name,'AREA');d.energy=w;d.size=sz;d.color=color;ob=bpy.data.objects.new(name,d);studio.objects.link(ob);ob.location=loc;point(ob,(0,-.05,.01))
area('Key | winter softbox',(-.29,-.28,.42),15,.28,(1,.93,.78))
area('Sky fill',(.30,-.07,.24),8,.30,(.69,.83,1))
area('Warm edge',(.02,.31,.31),13,.25,(1,.79,.54))
def cam(name,loc,target,sc):
 d=bpy.data.cameras.new(name);d.type='ORTHO';d.ortho_scale=sc;ob=bpy.data.objects.new(name,d);studio.objects.link(ob);ob.location=loc;point(ob,target);return ob
front=cam('Front | web valleys',(0,-.56,.26),(0,-.047,.020),.305)
oblique=cam('Oblique | flat sole',(.40,-.46,.24),(0,-.045,.015),.32)
top=cam('Plan | web outline',(0,-.051,.61),(0,-.05,0),.285)
s.camera=oblique
s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=40;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('World soft fill');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.28
s.view_settings.view_transform='AgX';s.view_settings.exposure=-.55
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
for sc in bpy.data.screens:
 for a in sc.areas:
  if a.type=='VIEW_3D':
   a.spaces.active.region_3d.view_rotation=oblique.rotation_euler.to_quaternion()
   a.spaces.active.region_3d.view_location=Vector((0,-.045,.010))
   a.spaces.active.region_3d.view_distance=.35
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('polar-penguin-webbed-foot.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('polar-penguin-webbed-foot.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,name in [(front,'front'),(oblique,'oblique'),(top,'top')]:
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+name+'.png');bpy.ops.render.render(write_still=True)
