import bpy, math, os, random, bmesh
from mathutils import Vector
from mathutils import geometry
from math import sin,cos,pi
O=os.path.dirname(os.path.abspath(__file__))
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,c,rough=.85):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=rough;return m
rock=mat('Lavender basalt | base',(.20,.183,.265));shadow=mat('Lavender basalt | deep facet',(.158,.149,.219));light=mat('Lavender basalt | soft facet',(.245,.223,.311));strata=mat('Lavender basalt | weathered stratum',(.276,.254,.346));topmat=mat('Mist slate | flat weathered crown',(.292,.295,.355))
mats=[rock,shadow,light,strata,topmat]
rng=random.Random(418);n=36
# Uneven radial silhouette; same base angles at all levels ensure a simple closed shell.
angles=[2*pi*k/n for k in range(n)]
ridge=[1+.10*sin(3*a+.6)+.075*cos(7*a-.3)+rng.uniform(-.035,.035) for a in angles]
levels=[(0,.95,0,0),(-.095,.98,0,0),(-.29,1.,.015,.01),(-.54,.91,-.015,-.045),(-.70,.86,-.035,-.065),(-1.1,.72,-.11,-.07),(-1.54,.49,-.18,.04),(-2.02,.27,-.25,.10),(-2.4,.085,-.31,.13)]
vs=[];fs=[];idx=[]
for j,(z,r,cx,cy) in enumerate(levels):
 for k,a in enumerate(angles):
  fac=ridge[k]*(1+.035*sin(5*a+j*1.7)+.022*cos(11*a-2*j))
  zz=z if j==0 else z+.055*sin(4*a+j*1.8)+.028*cos(7*a-j)
  vs.append((cx+2*r*fac*cos(a),cy+1.5*r*fac*sin(a),zz))
# Crown and inner flat concentric ring allow true flat occlusion-free top; no tall spires.
for k,a in enumerate(angles):
 vs.append((1.21*cos(a),.88*sin(a),0))
# top triangles: radial ring with cloudy stone tones on annulus, flat central fan
inner=len(levels)*n;ct=len(vs);vs.append((0,0,0))
for k in range(n):
 kn=(k+1)%n
 fs.extend([(k,kn,inner+kn),(k,inner+kn,inner+k),(inner+k,inner+kn,ct)])
 idx.extend([4 if k%7 else 3,4,4])
for j in range(len(levels)-1):
 for k in range(n):
  kn=(k+1)%n;a=j*n+k;b=j*n+kn;c=(j+1)*n+kn;d=(j+1)*n+k
  if (j+k)%2: pair=[(a,b,d),(b,c,d)]
  else:pair=[(a,b,c),(a,c,d)]
  fs+=pair
  # subdued facet variation; sparse weathered upper strata
  q=.5+.5*sin(k*1.91+j*.67)
  mi=3 if j==1 and q>.25 else 2 if q>.72 else 1 if q<.18 else 0
  mi2=mi if rng.random()<.72 else (0 if mi!=0 else 1)
  idx += [mi,mi2]
bottom=len(vs);vs.append((-.32,.13,-2.5))
for k in range(n):
 fs.append(((len(levels)-1)*n+k,(len(levels)-1)*n+(k+1)%n,bottom));idx.append(1)
# Scale precisely, top anchor centered by coordinate extent in XY and Z unchanged top 0.
mins=[min(v[k] for v in vs) for k in range(3)];maxs=[max(v[k] for v in vs) for k in range(3)]
vs=[((x-(mins[0]+maxs[0])/2)*4/(maxs[0]-mins[0]),(y-(mins[1]+maxs[1])/2)*3/(maxs[1]-mins[1]),z*2.5/(maxs[2]-mins[2])) for x,y,z in vs]
m=bpy.data.meshes.new('Islet__basalt_strata');m.from_pydata(vs,[],fs);m.update()
ob=bpy.data.objects.new('Distant_Islet__crown_pivot',m);bpy.context.collection.objects.link(ob)
for mat_ in mats:m.materials.append(mat_)
for p,i in zip(m.polygons,idx):p.material_index=i;p.use_smooth=False
bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(m);bm.free()
ob['placement']='Distant background only; top Z=0, base Z=-2.5m; no collision; place outside blocking silhouette or composite behind roles'
sc=bpy.context.scene;sc.unit_settings.system='METRIC';sc.render.engine='CYCLES';sc.cycles.samples=64;sc.cycles.use_denoising=False;sc.cycles.adaptive_threshold=.03;sc.render.resolution_x=sc.render.resolution_y=920;sc.render.resolution_percentage=100;sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.view_settings.view_transform='AgX';sc.world.color=(.30,.30,.30)
target=Vector((0,0,-1.0))
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def area(name,loc,power,color,size):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.color=color;d.size=size;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;aim(o,target)
area('Soft afternoon sky',(-2,4,5),450,(.91,.89,1),5);area('Lavender dusk fill',(4,-3,1.5),210,(.75,.82,1),4);area('Pale warm edge',(-4,-4,4),240,(1,.9,.85),4)
cam=bpy.data.objects.new('Preview camera',bpy.data.cameras.new('Preview camera'));bpy.context.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=5.35
def pose(pos,t=target):cam.location=pos;aim(cam,t)
pose((5,8,4))
bpy.ops.wm.save_as_mainfile(filepath=O+'/cloud-terrace-distant-islet.blend')
bpy.ops.object.select_all(action='DESELECT');ob.select_set(True);bpy.context.view_layer.objects.active=ob
bpy.ops.export_scene.gltf(filepath=O+'/cloud-terrace-distant-islet.glb',export_format='GLB',use_selection=True,export_animations=False)
def render(name):sc.render.filepath=O+'/'+name+'.png';bpy.ops.render.render(write_still=True)
render('preview');pose((0,8,-1.0));render('front');pose((8,0,-1.0));render('side');pose((0,0,6));cam.rotation_euler=(0,0,0);render('top')
# Explicit illustrative staging QA: view is fixed slightly down from +Y. Two neutral character proxies,
# a separate platform proxy, and asset at distant right/below actor bands. Not a real game frame.
ob.location=(2.2,-6,-1.95)
def cube(name,loc,scale,ma):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);q=bpy.context.object;q.name=name;q.scale=scale;q.data.materials.append(ma);return q
stage=mat('QA platform only',(.095,.09,.14));actor_mat=mat('QA role only',(.65,.59,.44))
cube('QA stage proxy',(0,0,-.15),(4.3,1.8,.3),stage)
actors=[cube('QA role envelope A',(-1.15,0,.72),(.8,.65,1.44),actor_mat),cube('QA role envelope B',(1.15,0,.72),(.8,.65,1.44),actor_mat)]
cam.location=(0,12,3.45);aim(cam,(0,0,-.55));cam.data.ortho_scale=9.5
sc.render.resolution_x=1200;sc.render.resolution_y=800
bpy.context.view_layer.update()
from bpy_extras.object_utils import world_to_camera_view
def bounds(o):
 coords=[world_to_camera_view(sc,cam,o.matrix_world@v.co) for v in o.data.vertices]
 return [min(v.x for v in coords),min(v.y for v in coords),max(v.x for v in coords),max(v.y for v in coords)]
ib=bounds(ob);ab=[bounds(a) for a in actors]
import json
def overlap(a,b):return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
q={'illustrative_camera_only':True,'island_box':ib,'role_proxy_boxes':ab,'projected_intersection_areas':[overlap(ib,b) for b in ab],'asset_location':list(ob.location)}
# if projected overlap occurs, place lower (screen projection check; no screenshot alteration)
while any(x>0 for x in q['projected_intersection_areas']):
 ob.location.z-=.25;bpy.context.view_layer.update();ib=bounds(ob);q.update(island_box=ib,projected_intersection_areas=[overlap(ib,b) for b in ab],asset_location=list(ob.location))
assert all(x==0 for x in q['projected_intersection_areas'])
json.dump(q,open(O+'/qa-placement.json','w'),indent=2)
render('qa-background-placement')
print('BUILD_OK')
