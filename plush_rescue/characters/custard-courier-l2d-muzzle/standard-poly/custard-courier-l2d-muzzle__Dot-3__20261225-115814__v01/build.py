import bpy, math, os, json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from math import cos,sin,pi
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
head=imp('custard-courier-head.glb')[0]
H=BVHTree.FromPolygons([head.matrix_world@v.co for v in head.data.vertices],[tuple(p.vertices) for p in head.data.polygons])
def surface(x,z):
 p,*_=H.ray_cast(Vector((x,1,z)),Vector((0,-1,0)))
 if p is None:raise ValueError((x,z))
 return p.y
def lin(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
def material(name,h):
 m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*[lin(int(h[i:i+2],16)/255) for i in (0,2,4)],1);b.inputs['Roughness'].default_value=.86;b.inputs['Specular IOR Level'].default_value=.20;m.diffuse_color=b.inputs['Base Color'].default_value;return m
cream=material('Milk cream muzzle','F6E6C4');cocoa=material('Cocoa nose','694B37')
# Intersect the exact triangulated outward face with an oval in XZ.
# This wraps the head's actual facets with no interpolation across triangle seams.
def cross(a,b,p):return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
def clip(poly,a,b):
 out=[]
 for p,q in zip(poly,poly[1:]+poly[:1]):
  d,e=cross(a,b,p),cross(a,b,q);inside=d>=-1e-12;other=e>=-1e-12
  if inside:out.append(p)
  if inside!=other:
   t=d/(d-e);out.append(tuple(p[i]+t*(q[i]-p[i]) for i in range(2)))
 return out
rx,rz,zc=.079,.058,.709
boundary=[(rx*cos(2*pi*j/48),zc+rz*sin(2*pi*j/48)) for j in range(48)]
head.data.calc_loop_triangles()
verts=[];tri=[];lookup={}
def index(p):
 k=tuple(round(x,8) for x in p)
 if k not in lookup:lookup[k]=len(verts);verts.append(p)
 return lookup[k]
for t in head.data.loop_triangles:
 a,b,c=[head.matrix_world@head.data.vertices[i].co for i in t.vertices]
 if (b-a).cross(c-a).y<=0:continue
 poly=[(p.x,p.z) for p in (a,b,c)]
 for x,y in zip(boundary,boundary[1:]+boundary[:1]):
  if not poly:break
  poly=clip(poly,x,y)
 if len(poly)<3:continue
 inds=list(dict.fromkeys(index(p) for p in poly))
 for i in range(1,len(inds)-1):
  u,v,w=[verts[k] for k in (inds[0],inds[i],inds[i+1])]
  if abs(cross(u,v,w))>1e-12:tri.append((inds[0],inds[i],inds[i+1]))
# Build front, hidden rear, and side walls. Keep all vertices even at seams.
from collections import Counter
cnt=Counter(tuple(sorted((a,b))) for t in tri for a,b in zip(t,t[1:]+t[:1]))
assert max(cnt.values())==2
k=len(verts);v=[(x,surface(x,z)+off,z) for off in (.00032,-.0025) for x,z in verts]
f=tri+[tuple(k+i for i in reversed(t)) for t in tri]+[(a,b,k+b,k+a) for (a,b),n in cnt.items() if n==1]
pivot=Vector((0,surface(0,.70)+.00032,.70))
def obj(name,v,f,mat,pivot,smooth=False):
 m=bpy.data.meshes.new(name);m.from_pydata([Vector(p)-pivot for p in v],[],f);m.update()
 import bmesh
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));assert all(e.is_manifold for e in bm.edges);bm.to_mesh(m);bm.free()
 o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o);o.location=pivot;m.materials.append(mat)
 for p in m.polygons:p.use_smooth=smooth
 return o
patch=obj('CC_Muzzle_Base',v,f,cream,pivot)
# Smooth the visible skin plate while retaining a crisp material boundary.
for poly in patch.data.polygons:
 poly.use_smooth=poly.normal.y>.4
for edge in patch.data.edges:
 if tuple(sorted(edge.vertices)) in {q for q,n in cnt.items() if n==1}:edge.use_edge_sharp=True
# Small original soft oval nose, above the widest open mouth. Closed cap and buried underside.
nosepivot=Vector((0,surface(0,.755),.755));N=32;nv=[];nf=[]
def nosept(u,t,base=False):
 x=.020*u*cos(t);z=.755+.011*u*sin(t);y=surface(x,z)+(-.002 if base else .001+.012*(1-u*u))
 return (x,y,z)
nv.append(nosept(0,0))
for r in (.33,.66,1.0):nv.extend(nosept(r,2*pi*j/N) for j in range(N))
for j in range(N):nf.append((0,1+j,1+(j+1)%N))
for k in (0,1):
 a=1+k*N;b=a+N
 for j in range(N):nf.append((a+j,a+(j+1)%N,b+(j+1)%N,b+j))
back=len(nv);nv.extend(nosept(1,2*pi*j/N,True) for j in range(N));nv.append(nosept(0,0,True))
for j in range(N):
 a=1+2*N+j;b=1+2*N+(j+1)%N;nf.extend([(a,b,back+(j+1)%N,back+j),(len(nv)-1,back+(j+1)%N,back+j)])
nose=obj('CC_Nose',nv,nf,cocoa,nosepivot,True)
nose.shape_key_add(name='Basis');sk=nose.shape_key_add(name='Sniff')
for i in range(1+3*N):
 r=0 if i==0 else (.33,.66,1.)[(i-1)//N];sk.data[i].co.y+=.003*(1-r*r)
# preview lighting identical to head
s=bpy.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=160;s.cycles.adaptive_threshold=.012;s.render.film_transparent=True;s.render.dither_intensity=0;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),115,3.5,(1,.96,.90)),('Fill',(1.5,2,1.25),66,3,(.88,.94,1)),('Rim',(0,-1.7,2.2),72,2.8,(1,.95,.9))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
def render(name,res):
 s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
# Save asset only, all QA references removed before export.
bpy.data.objects.remove(head,do_unlink=True)
bpy.ops.object.select_all(action='DESELECT');patch.select_set(True);nose.select_set(True);bpy.context.view_layer.objects.active=patch;s.render.resolution_x=2048;s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('custard-courier-muzzle.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('custard-courier-muzzle.glb'),use_selection=True,export_format='GLB',export_morph=True)
render('muzzle-front.png',2048);sk.value=1;render('muzzle-sniff.png',2048);sk.value=0
# Separate transparent sources, allowing layered manipulation.
nose.hide_render=True;render('muzzle-base-layer.png',2048);nose.hide_render=False;patch.hide_render=True;render('nose-layer.png',2048);patch.hide_render=False
for deg in (-15,15):
 rad=math.radians(deg);cam.location=(3*sin(rad),3*cos(rad),.5);aim(cam,(0,0,.5));render('muzzle-yaw-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
for suffix in ('head','eye-l','eye-r','brow-l','brow-r','ear-l','ear-r'):imp('custard-courier-'+suffix+'.glb')
mouth=imp('custard-courier-mouth.glb')[0]
for state in ('Basis','Smile','A','I','U','E','O'):
 for key in mouth.data.shape_keys.key_blocks[1:]:key.value=float(key.name==state)
 render('qa-face-'+state.lower()+'.png',768)
print('BUILD_OK',len(patch.data.vertices),len(nose.data.vertices),len(tri),len(f),list(pivot),list(nosepivot))
