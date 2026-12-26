import bpy, math, os, bmesh, random
from mathutils import Vector
from math import sin,cos,pi
O=os.path.dirname(os.path.abspath(__file__))
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,c,rough=.83):
 m=bpy.data.materials.new(name);m.use_nodes=True;m.diffuse_color=(*c,1);p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=rough;return m
wood=mat('Sodden wood | slate brown',(.072,.092,.092));grain=mat('Sodden wood | dark grain',(.035,.055,.056));raw=mat('Weathered fracture | muted umber',(.12,.137,.128));rope=mat('Waterlogged hemp | teal gray',(.14,.175,.169));algae=mat('Marine patina | moss teal',(.037,.118,.103))
def make(name,verts,faces,mats,indices,smooth=False):
 m=bpy.data.meshes.new(name);m.from_pydata(verts,[],faces);m.update()
 o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o)
 for ma in mats:m.materials.append(ma)
 for p,i in zip(m.polygons,indices):p.material_index=i;p.use_smooth=smooth
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(m);bm.free()
 return o
def center(z):return Vector((.052*z,.03*sin(z*1.1),z))
# Wooden stem with long alternating grain facets and recessed, jagged broken cap.
n=12;vs=[];fs=[];idx=[]
rng=random.Random(51)
radii=[.145,.142,.126,.117,.105,.091,.087]
zlist=[0,.39,.91,1.44,1.92,2.21,2.38]
jag=[.08,-.06,.12,.035,-.12,.05,-.03,.11,-.065,.015,-.08,.09]
radial=[1+rng.uniform(-.11,.11) for _ in range(n)]
for l,(z,r) in enumerate(zip(zlist,radii)):
 for k in range(n):
  a=k*2*pi/n
  zi=z+(jag[k] if l==6 else (.02*sin(k*1.3+l) if l not in (0,6) else 0))
  c=center(zi);vs.append(tuple(c+Vector((cos(a)*r*radial[k],sin(a)*r*radial[k],0))))
fs.append(tuple(reversed(range(n))));idx.append(1)
for l in range(6):
 for k in range(n):
  fs.append((l*n+k,l*n+(k+1)%n,(l+1)*n+(k+1)%n,(l+1)*n+k));idx.append(1 if k in (1,5,9) else (3 if l==0 and k in (3,4,7,8,10) else 0))
# fracture cap triangulated into dark valleys/light splinters; sloped and recessed center
vs.append(tuple(center(2.31)));cidx=len(vs)-1
for k in range(n):fs.append((6*n+k,6*n+(k+1)%n,cidx));idx.append(2 if k%3 else 1)
mast=make('Mast__jagged_fracture',vs,fs,[wood,grain,raw,algae],idx)
def tube(name,pts,radii,n,materials,closed_end=True,roughness=0):
 pts=[Vector(p) for p in pts];vs=[];fs=[];ix=[]
 for j,(p,r) in enumerate(zip(pts,radii)):
  t=(pts[min(j+1,len(pts)-1)]-pts[max(j-1,0)]).normalized()
  u=t.cross(Vector((0,0,1)))
  if u.length<.05:u=t.cross(Vector((1,0,0)))
  u.normalize();v=t.cross(u).normalized()
  for k in range(n):
   a=k*2*pi/n;rr=r*(1+roughness*sin(k*6.92+j*3.43));vs.append(tuple(p+rr*(cos(a)*u+sin(a)*v)))
 fs.append(tuple(reversed(range(n))));ix.append(len(materials)-1)
 for j in range(len(pts)-1):
  for k in range(n):
   fs.append((j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k));ix.append(k%2 if len(materials)>1 else 0)
 fs.append(tuple((len(pts)-1)*n+k for k in range(n)));ix.append(len(materials)-1)
 return make(name,vs,fs,materials,ix,True)
# Broken short yardarm, diagonal receding into dark harbor.
yard=tube('Yardarm__broken_ends',[(-.19,-.19,1.66),(-.092,-.10,1.7),(.095,.028,1.74),(.27,.198,1.77)],[.048,.053,.057,.035],8,[wood,grain,raw],roughness=.14)
# weathered lashing encircles joint, single helix, not mechanical rigging 
helix=[]
for j in range(37):
 a=2*pi*3*j/36;z=1.61+.20*j/36;c=center(z);r=.118+.018*sin(a+1)**2
 helix.append(c+Vector((r*cos(a),r*sin(a),0)))
binding=tube('Hemp__three_turn_lashing',helix,[.016]*len(helix),6,[rope])
# Hanging loose rope from tie to a partially broken end, not a straight line.
cordpts=[(.12,.14,1.77),(.15,.175,1.70),(.155,.194,1.59),(.14,.19,1.46),(.112,.20,1.35),(.11,.21,1.21),(.15,.225,1.10),(.173,.245,1.06)]
cord=tube('Hemp__loose_frayed_tail',cordpts,[.017,.017,.016,.015,.015,.014,.013,.006],6,[rope])
# Fragment of a secondary short broken spar, silhouette at bottom near root.
stub=tube('Mast__lower_stump',[(-.065,-.015,.36),(-.115,-.085,.45),(-.16,-.14,.63)],[.07,.055,.032],8,[wood,grain,raw],roughness=.18)
# Small marine patina ridges at foot: retain same muted palette 
patches=[]
for i,(ang,h) in enumerate([(0,.48),(1.35,.32),(2.7,.56),(4.1,.38),(5.25,.44)]):
 cs=[center(z)+Vector((.138*cos(ang),.138*sin(ang),0)) for z in [.012,h*.39,h*.78,h]]
 patches.append(tube('Marine_patina_%02d'%i,cs,[.018,.029,.022,.004],6,[algae],roughness=.12))
objs=[mast,yard,binding,cord,stub]+patches
# Exact oriented bounds, preserving a root at base center; no collider.
mins=[min(v.co[k] for o in objs for v in o.data.vertices) for k in range(3)];maxs=[max(v.co[k] for o in objs for v in o.data.vertices) for k in range(3)]
s=[d/(b-a) for d,a,b in zip((.5,.6,2.5),mins,maxs)]
for o in objs:
 for v in o.data.vertices:
  v.co.x*=s[0];v.co.y*=s[1];v.co.z=(v.co.z-mins[2])*s[2]
 o.data.update()
root=bpy.data.objects.new('ROOT__seabed_anchor',None);bpy.context.collection.objects.link(root);root.empty_display_type='ARROWS';root.empty_display_size=.16;root['collision']='None; distant scenery only'
for o in objs:o.parent=root
sc=bpy.context.scene;sc.unit_settings.system='METRIC';sc.render.engine='CYCLES';sc.cycles.samples=96;sc.cycles.use_denoising=False;sc.cycles.adaptive_threshold=.03;sc.render.resolution_x=sc.render.resolution_y=920;sc.render.resolution_percentage=100;sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.view_settings.view_transform='AgX';sc.world.color=(.28,.28,.28)
target=Vector((0,0,1.25))
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def area(name,loc,power,color,size):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.color=color;d.size=size;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;aim(o,target)
area('Blue-green underwater key',(2,3,4),350,(.53,.86,1),3);area('Neutral soft fill',(-3,1,2),160,(.8,.92,1),3);area('Muted rim',(1,-2,3),210,(.49,.79,.83),2.4)
cam=bpy.data.objects.new('Preview camera',bpy.data.cameras.new('Preview camera'));bpy.context.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=2.85
def pose(pos):cam.location=pos;aim(cam,target)
pose((-2,5,2.35))
bpy.ops.wm.save_as_mainfile(filepath=O+'/harbor-submerged-mast.blend')
bpy.ops.object.select_all(action='DESELECT')
for o in objs+[root]:o.select_set(True)
bpy.context.view_layer.objects.active=root
bpy.ops.export_scene.gltf(filepath=O+'/harbor-submerged-mast.glb',export_format='GLB',use_selection=True,export_animations=False)
def render(name,pos,at=None,scale=2.85):
 cam.location=pos;aim(cam,at or target);cam.data.ortho_scale=scale;sc.render.filepath=O+'/'+name+'.png';bpy.ops.render.render(write_still=True)
render('preview',(-2,5,2.35));render('front',(0,5,1.25));render('side',(5,0,1.25));render('fracture-closeup',(1.7,2.1,3.3),(0.10,0,2.26),1.05)
print('BUILD_OK')
