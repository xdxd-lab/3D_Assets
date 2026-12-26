import bpy,math,os,bmesh
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.unit_settings.system='METRIC'
def mat(name,c,r,metal=0):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=metal;return m
stone=mat('Ivory violet stone',(.8468732238,.7912979126,.9046611786),.58)
gold=mat('Champagne gold',(.6938717365,.4178850651,.0975873470),.34,.48)
lav=mat('Pale lavender porcelain',(.5520114303,.4735314846,.7379103899),.58)
dark=mat('Twilight lavender inset',(.2622506618,.2269658744,.4125426114),.63)
root=bpy.data.objects.new('Pilaster_Origin',None);s.collection.objects.link(root)
def rect(w,d,ch):
 l=-w/2;r=w/2;b=-.4;f=b+d
 return [(l+ch,b),(r-ch,b),(r,b+ch),(r,f-ch),(r-ch,f),(l+ch,f),(l,f-ch),(l,b+ch)]
def solid(name,rings,materials,bands):
 N=len(rings[0]);V=[v for r in rings for v in r];F=[]
 for j in range(len(rings)-1):
  for i in range(N):
   k=(i+1)%N;F.append((j*N+i,j*N+k,(j+1)*N+k,(j+1)*N+i))
 F.extend([tuple(range(N-1,-1,-1)),tuple(range((len(rings)-1)*N,len(rings)*N))])
 m=bpy.data.meshes.new(name);m.from_pydata(V,[],F);m.update()
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(m);bm.free();m.update()
 o=bpy.data.objects.new(name,m);s.collection.objects.link(o);o.parent=root
 for x in materials:m.materials.append(x)
 for j,p in enumerate(m.polygons):
  p.material_index=bands[j//N] if j<(len(rings)-1)*N else 0
 return o
def mould(name,prof,bands):
 return solid(name,[[(x,y,z) for x,y in rect(w,d,c)] for z,w,d,c in prof],[stone,gold,lav,dark],bands)
base=mould('Stepped plinth',[(0,.8,.8,.025),(.055,.8,.8,.025),(.075,.77,.77,.025),(.105,.77,.77,.024),(.115,.73,.73,.023),(.17,.73,.73,.023),(.19,.67,.67,.021),(.205,.67,.67,.021),(.215,.64,.64,.020),(.255,.64,.64,.020),(.29,.59,.60,.018),(.48,.56,.58,.015),(.5,.56,.58,.015)],[0,0,2,1,0,0,1,2,0,0,0,1])
# Fluted flat-backed shaft; four shallow channels on front surface.
def outline(w,d,amp):
 r=[(-w/2,-.4),(w/2,-.4),(w/2,-.4+d)]
 for i in range(1,25):
  t=i/24;x=w/2-w*t;y=-.4+d-amp*(1-math.cos(8*math.pi*t))/2;r.append((x,y))
 return r
S=[(.5,.56,.58,0),(.56,.56,.58,0),(.66,.51,.51,.026),(3.34,.51,.51,.026),(3.44,.56,.58,0),(3.5,.56,.58,0)]
shaft=solid('Fluted shaft',[[(x,y,z) for x,y in outline(w,d,a)] for z,w,d,a in S],[stone,lav], [0,1,0,1,0])
# Smooth only front facets in long fluted section; rear remains flat.
for p in shaft.data.polygons:
 if .66-1e-6<=p.center.z<=3.34+1e-6 and p.normal.y>.2:p.use_smooth=True
cap=mould('Crown and cornice',[(3.5,.56,.58,.015),(3.53,.56,.58,.015),(3.56,.60,.61,.018),(3.62,.63,.64,.020),(3.64,.63,.64,.020),(3.66,.68,.69,.022),(3.70,.68,.69,.022),(3.74,.75,.75,.024),(3.76,.75,.75,.024),(3.79,.78,.78,.025),(3.84,.78,.78,.025),(3.86,.8,.8,.025),(4,.8,.8,.025)],[1,0,2,1,0,2,0,1,0,2,0,0])
# Small original star seal on front of shaft. Front shaft at z=3.05 has maximum Y=.11.
bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.133,depth=.046,location=(0,.10,3.03),rotation=(math.pi/2,0,0));seal=bpy.context.object;seal.name='Twilight medallion';bpy.ops.object.transform_apply(location=False,rotation=True,scale=True);seal.parent=root;seal.data.materials.append(dark)
for p in seal.data.polygons:p.use_smooth=len(p.vertices)==4
V=[];F=[]
for y in (.120,.136):
 for i in range(16):
  a=math.tau*i/16;rad=.108 if i%2==0 else .040;V.append((rad*math.sin(a),y,3.03+rad*math.cos(a)))
for i in range(16):
 j=(i+1)%16;F.append((i,j,j+16,i+16))
F.extend([tuple(range(15,-1,-1)),tuple(range(16,32))]);me=bpy.data.meshes.new('Eight point seal');me.from_pydata(V,[],F);me.update();bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
star=bpy.data.objects.new('Champagne star',me);s.collection.objects.link(star);star.parent=root;me.materials.append(gold)
asset=[base,shaft,cap,seal,star]
s.render.engine='CYCLES';s.cycles.samples=96;s.cycles.adaptive_threshold=.02;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.dither_intensity=0;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='AgX';s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.25,.25,.28,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.3
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
d=bpy.data.cameras.new('Studio camera');cam=bpy.data.objects.new('Studio camera',d);s.collection.objects.link(cam);s.camera=cam;d.type='ORTHO'
for name,pos,power,size,col in [('Key',(-3,5,6),800,4,(.98,.96,1)),('Fill',(3,3,2.5),450,3,(.85,.90,1)),('Rim',(0,-3,5),700,3,(1,.93,.81))]:
 l=bpy.data.lights.new(name,'AREA');l.energy=power;l.shape='DISK';l.size=size;l.color=col;o=bpy.data.objects.new(name,l);s.collection.objects.link(o);o.location=pos;aim(o,(0,0,2))
def camera(pos,target,scale):
 cam.location=pos;aim(cam,target);d.ortho_scale=scale
def render(name,pos,target=(0,0,2),scale=4.7,res=900):
 camera(pos,target,scale);s.render.resolution_x=s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
camera((3,8,3.8),(0,0,2),4.7);s.render.resolution_x=s.render.resolution_y=900
bpy.ops.object.select_all(action='DESELECT')
for o in [root]+asset:o.select_set(True)
bpy.context.view_layer.objects.active=root;bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('starlane-marble-pilaster.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('starlane-marble-pilaster.glb'),use_selection=True,export_format='GLB',export_animations=False)
render('preview.png',(3,8,3.8));render('front.png',(0,8,2));render('side.png',(8,0,2))
# Separate conservative collision proxy; excluded from visual blend and GLB.
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,2));p=bpy.context.object;p.name='COL_Pilaster_bounds';p.dimensions=(.8,.8,4);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('starlane-marble-pilaster-collision.glb'),use_selection=True,export_format='GLB',export_animations=False);bpy.data.objects.remove(p,do_unlink=True)
# Exact 4m repeat along X against a flat wall. Vertical contact at Z=4 checked independently.
for o in asset:
 q=o.copy();q.data=o.data;s.collection.objects.link(q);q.parent=None;q.location.x+=4;q.name='QA_repeat_'+o.name
wallmat=mat('QA wall',(.35,.33,.46),.72);bpy.ops.mesh.primitive_cube_add(size=1,location=(2,-.50,2));w=bpy.context.object;w.name='QA_wall';w.dimensions=(4.8,.2,4);w.data.materials.append(wallmat)
render('qa-4m-repeat.png',(3.6,10,4.8),(2,-.1,2),6.6,960)
print('BUILD_OK',[(o.name,len(o.data.vertices),len(o.data.polygons)) for o in asset])
