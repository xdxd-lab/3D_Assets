import bpy, math, os, json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from math import cos,sin,pi
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
head=imp('cloud-elephant-head.glb')[0]
H=BVHTree.FromPolygons([head.matrix_world@v.co for v in head.data.vertices],[tuple(p.vertices) for p in head.data.polygons])
def surface(x,z):
 p,*_=H.ray_cast(Vector((x,1,z)),Vector((0,-1,0)))
 if p is None:raise ValueError((x,z))
 return p.y
def lin(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
def material(name,h):
 m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*[lin(int(h[i:i+2],16)/255) for i in (0,2,4)],1);b.inputs['Roughness'].default_value=.86;b.inputs['Specular IOR Level'].default_value=.20;m.diffuse_color=b.inputs['Base Color'].default_value;return m
cream=material('Pale mist blue mouth base','A8BFCC');cocoa=material('Mist blue trunk','91ACBF');pink=material('Warm rose tip','D7A9A3');inner=material('Muted rose recess','9C7475')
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
rx,rz,zc=.070,.041,.699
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
patch=obj('CE_Muzzle_Base',v,f,cream,pivot)
# Smooth the visible skin plate while retaining a crisp material boundary.
for poly in patch.data.polygons:
 poly.use_smooth=poly.normal.y>.4
for edge in patch.data.edges:
 if tuple(sorted(edge.vertices)) in {q for q,n in cnt.items() if n==1}:edge.use_edge_sharp=True
# Flexible trunk: 13 smoothly swept rings, two inset tip rings, round root cap.
# Three separate morphs are weighted by longitudinal zones, preserving buried root.
controls=[(0,.148,.762,.032),(.018,.198,.764,.031),(.074,.235,.761,.028),(.102,.254,.735,.026),(.115,.269,.690,.023),(.114,.292,.655,.020),(.100,.318,.650,.018)]
def catmull(t):
 t=max(0,min(6,t));i=min(5,int(t));u=t-i
 a,b,c,d=[Vector(controls[k]) for k in (max(0,i-1),i,i+1,min(6,i+2))]
 return .5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u*u*u)
def smooth(a,b,t):
 u=max(0,min(1,(t-a)/(b-a)));return u*u*(3-2*u)
def center(t,state):
 p=catmull(t);x,y,z,r=p
 if state=='RootSway':
  w=smooth(.6,2.6,t);x+=.016*w; y+=.007*w
 if state=='MidLift':
  w=smooth(2.0,4.7,t);z+=.015*w; y+=.009*w
 if state=='TipCurl':
  w=smooth(4.1,6,t);z+=.025*w; y-=.005*w; x+=.005*w
 return Vector((x,y,z)),r
N=16;R=13;ts=[6*j/(R-1) for j in range(R)]
nosepivot=Vector((0,surface(0,.762),.762))
def trunkverts(state):
 v=[];frames=[]
 for t in ts:
  p,r=center(t,state);a=center(max(0,t-.02),state)[0];b=center(min(6,t+.02),state)[0];T=(b-a).normalized()
  U=T.cross(Vector((0,0,1))).normalized();V=T.cross(U).normalized();frames.append((p,r,T,U,V))
  v.extend(p+r*(cos(2*pi*j/N)*U+sin(2*pi*j/N)*V) for j in range(N))
 p,r,T,U,V=frames[-1]
 for factor,offset in ((.76,.003),(.48,-.001)):
  v.extend(p+offset*T+factor*r*(cos(2*pi*j/N)*U+sin(2*pi*j/N)*V) for j in range(N))
 v += [frames[0][0],p-.002*T]
 return v
faces=[]
for k in range(R+1):
 for j in range(N):faces.append((k*N+j,k*N+(j+1)%N,(k+1)*N+(j+1)%N,(k+1)*N+j))
for j in range(N):faces.append(((R+2)*N,j,(j+1)%N))
for j in range(N):faces.append(((R+2)*N+1,(R+1)*N+(j+1)%N,(R+1)*N+j))
nose=obj('CE_Trunk_ThreeZones',trunkverts('Basis'),faces,cocoa,nosepivot,True)
nose.data.materials.append(pink);nose.data.materials.append(inner)
# Mark tip rings and inner recess by geometry, irrespective of recalculated face ordering.
for p in nose.data.polygons:
 ids=set(p.vertices)
 if min(ids)>=(R-1)*N and max(ids)<(R+2)*N:p.material_index=1
 if (R+2)*N+1 in ids:p.material_index=2
nose.shape_key_add(name='Basis')
for name in ('RootSway','MidLift','TipCurl'):
 sk=nose.shape_key_add(name=name)
 for i,v in enumerate(trunkverts(name)):sk.data[i].co=v-nosepivot
def pose(state):
 for k in nose.data.shape_keys.key_blocks[1:]:k.value=float(k.name==state)
# preview lighting identical to head
s=bpy.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=160;s.cycles.adaptive_threshold=.012;s.render.film_transparent=True;s.render.dither_intensity=0;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96)),('Fill',(1.5,2,1.25),48,3,(.90,.96,1)),('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
def render(name,res):
 s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
# Save independent source.
bpy.data.objects.remove(head,do_unlink=True)
bpy.ops.object.select_all(action='DESELECT');patch.select_set(True);nose.select_set(True);bpy.context.view_layer.objects.active=patch;s.render.resolution_x=2048;s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('cloud-elephant-muzzle.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('cloud-elephant-muzzle.glb'),use_selection=True,export_format='GLB',export_morph=True)
render('muzzle-front.png',2048)
nose.hide_render=True;render('muzzle-base-layer.png',2048);nose.hide_render=False
patch.hide_render=True
for state in ('Basis','RootSway','MidLift','TipCurl'):
 pose(state);render('trunk-'+state.lower()+'.png',2048)
pose('Basis');patch.hide_render=False
for deg in (-15,15):
 rad=math.radians(deg);cam.location=(3*sin(rad),3*cos(rad),.5);aim(cam,(0,0,.5));render('muzzle-yaw-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
for suffix in ('head','eye-l','eye-r','brow-l','brow-r','ear-l','ear-r'):imp('cloud-elephant-'+suffix+'.glb')
mouth=imp('cloud-elephant-mouth.glb')[0]
for state in ('Basis','RootSway','MidLift','TipCurl'):
 pose(state)
 for key in mouth.data.shape_keys.key_blocks[1:]:key.value=float(key.name=='A' and state!='Basis')
 render('qa-face-'+state.lower()+'.png',768)
print('BUILD_OK',len(patch.data.vertices),len(nose.data.vertices),list(pivot),list(nosepivot))
