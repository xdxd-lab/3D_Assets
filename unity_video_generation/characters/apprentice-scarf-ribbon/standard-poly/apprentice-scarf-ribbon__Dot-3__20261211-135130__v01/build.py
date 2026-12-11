import bpy,bmesh,math,os,json
from mathutils import Vector
from math import sin,cos,pi
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
AS=bpy.data.collections.new('ASSET | Cheng scarf ribbon tails');s.collection.children.link(AS)
ST=bpy.data.collections.new('STUDIO | excluded');s.collection.children.link(ST)
def mat(n,c,r):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;return m
berry=mat('01 | Mulberry silk',(.43,.075,.22),.69)
wine=mat('02 | Plum back',(.223,.043,.117),.77)
hems=mat('03 | Rose piping',(.59,.154,.31),.73)
stage=mat('Backdrop | night lilac',(.061,.083,.125),.75)
root=bpy.data.objects.new('SCARF_MOUNT_ORIGIN',None);AS.objects.link(root);root.empty_display_size=.023
root['scope']='Two static scarf tails and their root locators only. No collar, person, rig or animation.'
root['orientation']='Mount zero at long tail root, +X trail, -Y forward, +Z up.'
N=5;L=23;points={}
for k in (0,1):
 name=('LONG','SHORT')[k]
 p0=Vector((0,0,0) if k==0 else (-.003,.028,-.036))
 o0=bpy.data.objects.new('SCARF_ATTACH_'+name,None);AS.objects.link(o0);o0.parent=root;o0.location=p0;o0.empty_display_type='ARROWS';o0.empty_display_size=.012
 def center(t):
  if k==0:return Vector((.355*t,.016*sin(pi*t)-.023*t*t,-.140*t-.058*sin(pi*t)+.059*t**6))
  return Vector((.279*t,.015*sin(pi*t)+.016*t,-.145*t-.067*sin(pi*t)+.017*t**7))
 vs=[];f=[];mis=[]
 def add(x,m):f.append(x);mis.append(m)
 for side in (-1,1):
  for j in range(L):
   t=j/(L-1)
   c=center(t)
   d=(center(min(1,t+.0001))-center(max(0,t-.0001))).normalized()
   across=d.cross(Vector((0,1,0))).normalized();toward=across.cross(d).normalized()
   roll=(.24*sin(pi*t)+.63*t**2)*(1 if not k else -.72)
   ww=across*cos(roll)+toward*sin(roll)
   nn=ww.cross(d).normalized()
   w=(.043 if not k else .036)*(1-.49*t)*(1+.17*sin(pi*t))
   for u in (-1,-.82,0,.82,1):
    tip_trim=(.012 if not k else .010)*max(0,t-.78)**2/.22**2*(1-abs(u))
    bow=.003*(1-u*u)*sin(pi*t)*(1 if not k else -.7)
    v=c+ww*u*w/2+nn*(bow+side*.00125)-d*tip_trim
    vs.append(tuple(v))
 Q=N*L
 for j in range(L-1):
  for i in range(N-1):
   a=j*N+i;b=a+1;c=b+N;d=a+N
   e=i in (0,N-2)
   add((a,b,c,d),2 if e else 0);add((a+Q,d+Q,c+Q,b+Q),2 if e else 1)
 boundary=list(range(N))+[j*N+N-1 for j in range(1,L)]+list(range(Q-2,(L-1)*N-1,-1))+[j*N for j in range(L-2,0,-1)]
 for j,a in enumerate(boundary):
  b=boundary[(j+1)%len(boundary)];add((b,a,a+Q,b+Q),2)
 m=bpy.data.meshes.new('Seamed taper '+name);m.from_pydata(vs,[],f);m.update()
 for matl in (berry,wine,hems):m.materials.append(matl)
 for p,i in zip(m.polygons,mis):p.material_index=i;p.use_smooth=len(p.vertices)==4
 bm=bmesh.new();bm.from_mesh(m)
 bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 if bm.calc_volume(signed=True)<0:bmesh.ops.reverse_faces(bm,faces=list(bm.faces))
 bm.to_mesh(m);bm.free()
 o=bpy.data.objects.new('RIBBON_'+name,m);AS.objects.link(o);o.parent=o0
 points[name]={'attach_m':list(p0),'nominal_centers_m':[list(center(j/(L-1))+p0) for j in range(L)]}
json.dump(points,open('ribbon-paths.json','w'),indent=2)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.215));plane=bpy.context.object
for c in list(plane.users_collection):c.objects.unlink(plane)
ST.objects.link(plane);plane.data.materials.append(stage)
def point(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,loc,pwr,sz,col):
 m=bpy.data.lights.new(n,'AREA');m.energy=pwr;m.size=sz;m.color=col;o=bpy.data.objects.new(n,m);ST.objects.link(o);o.location=loc;point(o,(.15,0,-.09))
light('Warm key',(-.09,-.36,.27),13,.27,(1,.87,.73))
light('Cool fill',(.37,-.37,.07),7.5,.24,(.70,.82,1))
light('Lilac rim',(.22,.29,.19),11,.22,(.74,.73,1))
def cam(n,loc,target,k):
 m=bpy.data.cameras.new(n);m.type='ORTHO';m.ortho_scale=k;o=bpy.data.objects.new(n,m);ST.objects.link(o);o.location=loc;point(o,target);return o
fr=cam('Front | trailing curves',(.177,-.63,-.089),(.177,0,-.089),.429)
ob=cam('Oblique | tape roll and roots',(.43,-.54,.11),(.176,0,-.093),.437)
s.camera=ob;s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Quiet twilight');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.26
s.view_settings.view_transform='AgX';s.view_settings.exposure=-.35
bpy.ops.object.select_all(action='DESELECT')
for o in AS.objects:o.select_set(True)
bpy.context.view_layer.objects.active=bpy.data.objects['RIBBON_LONG']
for screen in bpy.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   q=a.spaces.active.region_3d;q.view_rotation=ob.rotation_euler.to_quaternion();q.view_location=Vector((.175,0,-.09));q.view_distance=.44
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('apprentice-scarf-ribbon.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('apprentice-scarf-ribbon.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,n in [(fr,'front'),(ob,'oblique')]:
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+n+'.png');bpy.ops.render.render(write_still=True)
