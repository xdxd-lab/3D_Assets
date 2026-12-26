import bpy,math,random,pathlib
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P if (P/'metadata.md').exists() else P/'delivery';O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def col(n):
 c=bpy.data.collections.new(n);s.collection.children.link(c);return c
vis=col('VISUAL_ICE_EDGE');coll=col('COLLISION_PROXY');qa=col('QA_ONLY')
def rgb(h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(n,h,rough=.6,metal=0):
 m=bpy.data.materials.new(n);m.diffuse_color=rgb(h);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=rgb(h);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;return m
snow=mat('Powder snow pearl','E9F5FA',.82);frost=mat('Frosted blue ice','B5DCEB',.48);aqua=mat('Glacial aqua','72BCD2',.35,.05);deep=mat('Deep blue fracture','4C8AAE',.42,.04);lav=mat('Aurora lilac ice','9EADDC',.4);proxy=mat('Collision proxy','9DD7CC');water=mat('QA dark water','1D4562',.29)
def mesh(n,v,f,mats,mi,c=vis):
 data=bpy.data.meshes.new(n);data.from_pydata(v,[],f);data.update()
 for m in mats:data.materials.append(m)
 for poly,i in zip(data.polygons,mi):poly.material_index=i
 o=bpy.data.objects.new(n,data);c.objects.link(o)
 import bmesh
 bm=bmesh.new();bm.from_mesh(data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(data);bm.free();data.update()
 return o
def box(n,x0,x1,y0,y1,z0,z1,m,c):
 v=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]
 return mesh(n,v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],[m],[0]*6,c)
# 17 cross-sections, seven rows, faceted top. All inner edges at or behind y=0.
N=16;M=6;r=random.Random(412)
V=[];F=[];MI=[]
def add_face(f,i):F.append(tuple(f));MI.append(i)
def topidx(i,j):return i*(M+1)+j
yr=[-.5,-.42,-.33,-.24,-.15,-.075,0]
zr=[.19,.22,.23,.20,.19,.158,.105]
for i in range(N+1):
 x=-.5+i/N
 for j in range(M+1):
  if i in(0,N):
   y=yr[j];z=zr[j] # paired exact seam profile
  else:
   y=yr[j] if j==0 else yr[j]-(r.uniform(0,.028) if j==M else r.uniform(-.024,.024))
   if j==M and i in(4,12):y=0
   z=zr[j]+r.uniform(-.024,.017)
   if (i,j)==(8,2):z=.25
  V.append((x,y,z))
# triangulate top independent material assignment; restrained variation.
for i in range(N):
 for j in range(M):
  a,b,c,d=topidx(i,j),topidx(i+1,j),topidx(i+1,j+1),topidx(i,j+1)
  matBase=0 if j<2 else 1 if j<4 else 2
  m1=matBase if r.random()>.18 else (1 if j<4 else 4)
  m2=matBase if r.random()>.20 else (1 if j<4 else 4)
  if (i+j)%2:add_face([a,b,d],m1);add_face([b,c,d],m2)
  else:add_face([a,b,c],m1);add_face([a,c,d],m2)
# perimeter ordered around top; side fracture belt then bottom ring.
boundary=[topidx(i,0) for i in range(N+1)]+[topidx(N,j) for j in range(1,M+1)]+[topidx(i,M) for i in range(N-1,-1,-1)]+[topidx(0,j) for j in range(M-1,0,-1)]
B=len(boundary);mid=[];bottom=[]
for k in boundary:
 x,y,z=V[k];i=k//(M+1);j=k%(M+1)
 # terminal shape shared exactly; inner side slopes back from top.
 ymid=y-.025 if j==M else y
 ybot=y-.045 if j==M else y
 if i in(0,N):
  zm=.055 if j==M else .092
 else:zm=min(z*.7,.055+r.uniform(-.01,.015) if j==M else .090+r.uniform(-.012,.017))
 mid.append(len(V));V.append((x,ymid,zm))
 bottom.append(len(V));V.append((x,ybot,0))
for k in range(B):
 l=(k+1)%B;front=(boundary[k]%(M+1)==M and boundary[l]%(M+1)==M)
 add_face([boundary[k],boundary[l],mid[l]],2 if front else 1)
 add_face([boundary[k],mid[l],mid[k]],4 if front and k%5==0 else 2 if front else 1)
 add_face([mid[k],mid[l],bottom[l]],3 if front else 2)
 add_face([mid[k],bottom[l],bottom[k]],3 if front else 2)
# triangulated planar bottom; no fan over a non-convex perimeter. bmesh tessellates ngon.
add_face(list(reversed(bottom)),3)
o=mesh('Aurora_Ice_Edge_Chunk',V,F,[snow,frost,aqua,deep,lav],MI)
o['role']='original seam piece; positive Y is opening; y<=0 required'
q=box('COL_IceEdgeConservative',-.5,.5,-.5,0,0,.25,proxy,coll);q.hide_render=True;q.display_type='WIRE';q['role']='optional separate collider; does not cross y=0'
for g in (o,q):g.data.calc_loop_triangles();print('TRI',g.name,len(g.data.loop_triangles),flush=True)
assert len(o.data.loop_triangles)<=850
def aim(a,t):a.rotation_euler=(Vector(t)-a.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('QA_Camera');cam=bpy.data.objects.new('QA_Camera',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO'
def camera(loc,t=(0,-.25,.11),scale=1.25):cam.location=loc;aim(cam,t);cd.ortho_scale=scale
def lamp(n,loc,p,size):
 d=bpy.data.lights.new('PREVIEW_'+n,'AREA');d.energy=p;d.shape='DISK';d.size=size;a=bpy.data.objects.new('PREVIEW_'+n,d);s.collection.objects.link(a);a.location=loc;aim(a,(0,-.25,.1))
lamp('Key',(-1.2,1.2,1.7),65,1.6);lamp('Fill',(1.5,.4,1),34,1.2);lamp('Rim',(0,-1.1,1.1),38,1.2)
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.22,.22,.22,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.6
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.resolution_x=s.render.resolution_y=960;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=4;s.view_settings.view_transform='AgX';s.unit_settings.system='METRIC'
def select(group):
 bpy.ops.object.select_all(action='DESELECT')
 for a in group:a.select_set(True)
 bpy.context.view_layer.objects.active=group[0]
def exp(group,name):
 select(group);bpy.ops.export_scene.gltf(filepath=str(O/name),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
camera((.8,1.5,1.15),scale=1.30);select([o]);bpy.ops.wm.save_as_mainfile(filepath=str(O/'aurora-icehole-edge-chunk.blend'),compress=True)
exp([o],'aurora-icehole-edge-chunk.glb');exp([q],'aurora-icehole-edge-chunk-collision.glb')
def render(n,loc,t=(0,-.25,.11),scale=1.3):
 camera(loc,t,scale);s.render.filepath=str(O/n);bpy.ops.render.render(write_still=True)
render('three-quarter.png',(.8,1.5,1.15))
render('front.png',(0,2,.35))
render('side.png',(2,-.25,.27),scale=.75)
for dx in(-1,1):
 du=o.copy();du.data=o.data;du.location.x=dx;qa.objects.link(du)
# water reference lies strictly on the positive Y side. Not in GLB or BLEND.
box('QA_WaterOpening',-1.5,1.5,0,.8,-.018,-.002,water,qa)
render('qa-edge-join.png',(2.1,2.4,2.9),(0,.05,.05),3.8)
print('BUILD_OK',flush=True)
