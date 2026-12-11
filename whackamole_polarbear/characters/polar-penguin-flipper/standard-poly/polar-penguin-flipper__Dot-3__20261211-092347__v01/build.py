import bpy, math, os
from mathutils import Vector
from math import pi, sin, cos
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
def mat(name,rgb,rough=.45):
 m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=rough;return m
slate=mat('01 | Slate blue dorsal',(.026,.091,.15),.46)
ivory=mat('02 | Frost ivory ventral',(.62,.75,.80),.52)
edge=mat('03 | Storm blue edge',(.079,.222,.31),.50)
ice=mat('Platform | ice mint',(.19,.40,.44),.68)
floor=mat('Backdrop | deep blue grey',(.040,.075,.103),.85)
col=bpy.data.collections.new('ASSET | right flipper · mirror X for left');s.collection.children.link(col)
root=bpy.data.objects.new('SHOULDER | mirror origin',None);col.objects.link(root);root.empty_display_size=.04
# (x, sweep along Z, half depth along Y, half chord along Z, surface roll)
rows=[
(0,0,.031,.055,0),(.013,.001,.037,.064,.045),(.032,.000,.040,.075,.10),
(.055,-.002,.038,.084,.15),(.080,-.007,.035,.088,.20),(.107,-.015,.033,.087,.24),
(.135,-.024,.030,.081,.27),(.162,-.034,.027,.074,.29),(.188,-.047,.024,.065,.29),
(.212,-.060,.021,.056,.28),(.233,-.074,.018,.046,.27),(.251,-.086,.015,.036,.25),
(.266,-.097,.012,.025,.22),(.277,-.105,.008,.016,.20),(.285,-.110,.004,.008,.17)]
n=24
v=[];f=[];mi=[]
for x,z,a,b,rot in rows:
 for j in range(n):
  t=2*pi*j/n; yy=a*cos(t); zz=b*sin(t)*(1+.12*sin(t))
  v.append((x,yy*cos(rot)-zz*sin(rot),z+zz*cos(rot)+yy*sin(rot)))
def face(poly,mid):f.append(poly);mi.append(mid)
face(tuple(reversed(range(n))),2)
for i in range(len(rows)-1):
 for j in range(n):
  k=(j+1)%n;t=2*pi*(j+.5)/n
  mid=1 if cos(t)<-.35 else 0 if cos(t)>.12 else 2
  face((i*n+j,i*n+k,(i+1)*n+k,(i+1)*n+j),mid)
v.append((.291,.000,-.114));end=len(v)-1
for j in range(n):
 t=2*pi*(j+.5)/n;c=cos(t)
 face(((len(rows)-1)*n+j,(len(rows)-1)*n+(j+1)%n,end),1 if c<-.35 else 0 if c>.12 else 2)
me=bpy.data.meshes.new('Closed taper mesh');me.from_pydata(v,[],f);me.update()
o=bpy.data.objects.new('PENGUIN_FLIPPER_R',me);col.objects.link(o);o.parent=root
for m in [slate,ivory,edge]:me.materials.append(m)
for p,i in zip(me.polygons,mi):p.material_index=i;p.use_smooth=len(p.vertices)!=n
o['fit']='Shoulder pivot at (0,0,0), +X outward, -Y front/light side, Z up. Mirror whole asset through shoulder local X for L.'
o['scope']='Static modular fin only; no body, rig, game integration, or external maps.'
def studio(obj):
 for c in list(obj.users_collection):c.objects.unlink(obj)
 backdrop.objects.link(obj)
backdrop=bpy.data.collections.new('STUDIO | excluded from GLB');s.collection.children.link(backdrop)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.169));pl=bpy.context.object;pl.data.materials.append(floor);studio(pl)
bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=.228,depth=.018,location=(.143,0,-.160));pl=bpy.context.object;pl.data.materials.append(ice);studio(pl)
bev=pl.modifiers.new('Soft base edges','BEVEL');bev.width=.004;bev.segments=3
pl.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
def point(obj,target):obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()
def light(name,pos,w,size,color):
 d=bpy.data.lights.new(name,'AREA');d.energy=w;d.shape='DISK';d.size=size;d.color=color;ob=bpy.data.objects.new(name,d);backdrop.objects.link(ob);ob.location=pos;point(ob,(.13,0,-.035))
light('Key | soft winter light',(-.14,-.40,.56),16,.37,(.81,.91,1))
light('Fill | amber',(.56,-.24,.12),6,.30,(1,.81,.65))
light('Rim | cold',(.24,.31,.44),18,.28,(.55,.78,1))
def cam(name,loc,look,scl):
 d=bpy.data.cameras.new(name);d.type='ORTHO';d.ortho_scale=scl;ob=bpy.data.objects.new(name,d);backdrop.objects.link(ob);ob.location=loc;point(ob,look);return ob
front=cam('Front | ventral profile',(.145,-.7,-.048),(.145,0,-.048),.43)
oblique=cam('Oblique | shoulder thickness',(-.30,.60,.28),(.130,0,-.030),.44)
s.camera=oblique
s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.use_denoising=False;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Atmosphere');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.27
s.view_settings.view_transform='AgX'
bpy.ops.object.select_all(action='DESELECT')
for q in [root,o]:q.select_set(True)
bpy.context.view_layer.objects.active=o
for sc in bpy.data.screens:
 for area in sc.areas:
  if area.type=='VIEW_3D':
   area.spaces.active.region_3d.view_rotation=oblique.rotation_euler.to_quaternion()
   area.spaces.active.region_3d.view_location=Vector((.14,0,-.04))
   area.spaces.active.region_3d.view_distance=.48
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('polar-penguin-flipper.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('polar-penguin-flipper.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
def render(c,name):
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+name+'.png');bpy.ops.render.render(write_still=True)
render(front,'front');render(oblique,'oblique')
# Independent neutral two-shoulder fit view, not written to the work file or GLB.
other=o.copy();other.data=o.data;backdrop.objects.link(other);other.parent=None;other.location.x=-.048;other.scale.x=-1
o.location.x=.048
pl.scale.x=1.60;pl.location.x=0
render(cam('Mirror check',(0,-.85,.09),(0,0,-.035),.76),'mirror-fit')
