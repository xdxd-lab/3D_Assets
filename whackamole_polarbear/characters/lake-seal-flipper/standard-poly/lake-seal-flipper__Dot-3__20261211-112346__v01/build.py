import bpy,math,os
from mathutils import Vector
from math import pi,cos,sin
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
a=bpy.data.collections.new('ASSET | ice lake seal foreflipper');s.collection.children.link(a)
studio=bpy.data.collections.new('STUDIO | not exported');s.collection.children.link(studio)
def mat(n,c,rough):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*c,1);bs.inputs['Roughness'].default_value=rough;return m
upper=mat('01 | Rain slate dorsal',(.043,.091,.130),.58)
lower=mat('02 | Fog grey underside',(.195,.269,.293),.67)
root=mat('03 | Storm grey shoulder seat',(.094,.130,.145),.72)
ground=mat('Stage | desaturated ice',(.045,.085,.132),.78)
rows=[
(0,0,0,.042,.025,0),(.009,0,0,.044,.026,.02),(.018,-.001,.000,.047,.025,.05),
(.034,-.003,-.001,.053,.024,.09),(.056,-.007,-.004,.059,.024,.11),
(.081,-.012,-.008,.064,.023,.14),(.108,-.022,-.013,.063,.022,.17),
(.136,-.036,-.019,.059,.020,.18),(.164,-.049,-.025,.053,.018,.20),
(.191,-.062,-.030,.044,.015,.22),(.216,-.075,-.034,.035,.013,.23),
(.235,-.084,-.036,.028,.011,.23),(.251,-.090,-.038,.021,.009,.23),
(.263,-.095,-.039,.014,.007,.23),(.271,-.098,-.0395,.008,.004,.23),
(.275,-.100,-.040,.004,.002,.23)]
N=24;v=[];f=[];mi=[]
for x,y,z,w,h,angle in rows:
 for j in range(N):
  t=2*pi*j/N;c=cos(t);sn=sin(t)
  yy=w*c*(1+.08*c);zz=h*sn*(1+.08*c)
  v.append((x,y+yy*cos(angle)-zz*sin(angle),z+zz*cos(angle)+yy*sin(angle)))
def face(p,m):f.append(p);mi.append(m)
face(tuple(reversed(range(N))),2)
for i in range(len(rows)-1):
 for j in range(N):
  k=(j+1)%N;t=2*pi*(j+.5)/N
  face((i*N+j,i*N+k,(i+1)*N+k,(i+1)*N+j),0 if sin(t)>-.26 else 1)
v.append((.277,-.101,-.040));end=len(v)-1
for j in range(N):
 t=2*pi*(j+.5)/N
 face(((len(rows)-1)*N+j,(len(rows)-1)*N+(j+1)%N,end),0 if sin(t)>-.26 else 1)
me=bpy.data.meshes.new('Editable closed round-tip foreflipper');me.from_pydata(v,[],f);me.update()
o=bpy.data.objects.new('SEAL_FOREFLIPPER_R',me);a.objects.link(o)
for m in (upper,lower,root):me.materials.append(m)
for j,(p,i) in enumerate(zip(me.polygons,mi)):p.use_smooth=j!=0;p.material_index=i
o['orientation']='Flat shoulder plane X=0, origin at shoulder center, +X outward, Z up.'
o['scope']='Short root and gently swept blunt tip. Static single insert, no body or rig.'
o['short_root_m']=.018
def move(o):
 for c in list(o.users_collection):c.objects.unlink(o)
 studio.objects.link(o)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.058));fl=bpy.context.object;move(fl);fl.data.materials.append(ground)
def point(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,pt,e,sz,col):
 d=bpy.data.lights.new(n,'AREA');d.energy=e;d.size=sz;d.color=col;o=bpy.data.objects.new(n,d);studio.objects.link(o);o.location=pt;point(o,(.128,-.043,-.002))
light('Soft highlight',(-.15,-.27,.40),10,.26,(.82,.92,1))
light('Low ivory fill',(.20,-.27,.10),5.2,.22,(1,.88,.68))
light('Blue edge',(.32,.18,.23),8,.22,(.66,.86,1))
def cam(n,loc,t,scale):
 d=bpy.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=scale;o=bpy.data.objects.new(n,d);studio.objects.link(o);o.location=loc;point(o,t);return o
fr=cam('Front | rounded silhouette',(.136,-.49,.54),(.136,-.043,-.012),.360)
ob=cam('Oblique | flat shoulder',(-.22,-.50,.28),(.129,-.045,-.015),.356)
bt=cam('Underside | pale edge',(.20,-.36,-.39),(.132,-.043,-.014),.357)
s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.use_denoising=False;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Ice lake studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.27
s.view_settings.view_transform='AgX';s.view_settings.exposure=-.52;s.camera=ob
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   q=area.spaces.active.region_3d;q.view_rotation=ob.rotation_euler.to_quaternion();q.view_location=Vector((.13,-.04,-.01));q.view_distance=.32
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lake-seal-flipper.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('lake-seal-flipper.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,n in [(fr,'front'),(ob,'oblique'),(bt,'underside')]:
 if n=='underside':
  fl.hide_render=True;light('Belly fill',(.15,-.18,-.22),6,.23,(.83,.91,1))
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+n+'.png');bpy.ops.render.render(write_still=True)
