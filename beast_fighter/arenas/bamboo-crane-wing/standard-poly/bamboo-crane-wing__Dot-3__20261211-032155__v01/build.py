import bpy as b, math
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC'
def mat(n,c,r=.45,metal=0):
 m=b.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=metal
 return m
jade=mat('Celadon ceramic',(.12,.31,.265),.27)
pale=mat('Pale celadon ridges',(.32,.57,.43),.31)
dark=mat('Deep teal glaze',(.032,.13,.105),.29)
bronze=mat('Aged champagne bronze',(.31,.18,.071),.32,.65)
stage=mat('Neutral backdrop',(.11,.124,.15))
parts=[]
def poly(n,v,f,mats):
 me=b.data.meshes.new(n);me.from_pydata(v,[],f);me.update()
 o=b.data.objects.new(n,me);s.collection.objects.link(o);parts.append(o)
 for m in mats:me.materials.append(m)
 b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');o.select_set(False)
 return o
def ring(n,profile,mats):
 k=24
 v=[(r*math.cos(i*2*math.pi/k),y,r*math.sin(i*2*math.pi/k)) for r,y in profile for i in range(k)]
 f=[(j*k+i,j*k+(i+1)%k,((j+1)%len(profile))*k+(i+1)%k,((j+1)%len(profile))*k+i) for j in range(len(profile)) for i in range(k)]
 return poly(n,v,f,mats)
ring('Bronze mounting eye | through-bore Ø42 mm',[(.021,-.030),(.058,-.030),(.066,-.021),(.066,.025),(.058,.033),(.021,.033)],[bronze])
def slab(n,pts,y0,y1,m):
 k=len(pts);return poly(n,[(x,y,z) for y in (y0,y1) for x,z in pts],[tuple(range(k)),tuple(range(k,2*k))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)],[m])
slab('Wing structural spine',[(.047,-.021),(.17,-.036),(.38,.032),(.57,.157),(.76,.345),(.916,.555),(.886,.610),(.71,.473),(.54,.336),(.36,.208),(.18,.112),(.047,.033)],-.018,.031,dark)
def feather(n,a,c,w,y,curve,accent=True):
 dx,dz=c[0]-a[0],c[1]-a[1];nn=math.hypot(dx,dz);nx,nz=-dz/nn,dx/nn
 v=[]
 profile=[(.0,.36),(.19,.84),(.44,1),(.73,.67),(.91,.34),(1,.075)]
 for t,k in profile:
  q=4*curve*t*(1-t);x=a[0]+t*dx+nx*q;z=a[1]+t*dz+nz*q;ww=w*k
  v.extend([(x+nx*ww,y,z+nz*ww),(x,y-.025*k,z),(x-nx*ww,y,z-nz*ww),(x,y+.012*k,z)])
 f=[(0,1,2,3)]
 for j in range(len(profile)-1):
  f.extend([(4*j+i,4*j+(i+1)%4,4*(j+1)+(i+1)%4,4*(j+1)+i) for i in range(4)])
 j=4*(len(profile)-1);f.append((j,j+1,j+2,j+3))
 o=poly(n,v,f,[jade,pale if accent else dark])
 for i in range(len(profile)-1):o.data.polygons[1+4*i].material_index=1
for i,(a,c,w) in enumerate([
 ((.10,.009),(.285,-.174),.047),((.212,.047),(.479,-.100),.052),((.321,.104),(.643,.014),.057),
 ((.437,.178),(.802,.148),.057),((.546,.257),(.919,.304),.052),((.638,.348),(1.005,.480),.046),
 ((.724,.433),(1.019,.622),.041),((.799,.512),(.963,.687),.030)
 ]):feather('Remex %02d'%(i+1),a,c,w,-.018-.0008*i,.022,i%2==0)
for i,(a,c) in enumerate([((.088,.034),(.256,.016)),((.18,.095),(.36,.078)),((.282,.146),(.476,.155)),((.39,.222),(.577,.238)),((.499,.295),(.675,.333)),((.591,.365),(.766,.423))]):
 feather('Covert %02d'%(i+1),a,c,.032,-.043,.01,True)
root=b.data.objects.new('WING_mount_origin_Y_bore_axis',None);s.collection.objects.link(root)
for o in parts:o.parent=root
root['nominal_bore_diameter_mm']=42
b.ops.mesh.primitive_plane_add(size=40,location=(0,0,-.25));b.context.object.data.materials.append(stage)
def look(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
ctr=(.466,0,.249)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=1.45
for loc,energy,size in [((-.35,-1.45,1.55),100,.9),((1.55,-.6,.9),55,.95),((.8,1.13,1.3),95,1.3)]:
 b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;o.data.energy=energy;o.data.size=size;look(o,ctr)
s.world=b.data.worlds.new('Soft ambient');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.18,.22,.26,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.4
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
cam.location=(1.03,-1.9,.92);look(cam,ctr)
b.ops.object.select_all(action='DESELECT');root.select_set(True)
for o in parts:o.select_set(True)
b.context.view_layer.objects.active=root
b.ops.wm.save_as_mainfile(filepath='/tmp/dot3-wing119/bamboo-crane-wing.blend',compress=True)
b.ops.export_scene.gltf(filepath='/tmp/dot3-wing119/bamboo-crane-wing.glb',use_selection=True,export_format='GLB')
for n,pos in [('front',(.466,-2.15,.249)),('oblique',(1.03,-1.9,.92))]:
 cam.location=pos;look(cam,ctr);s.render.filepath=f'/tmp/dot3-wing119/raw-{n}.png';b.ops.render.render(write_still=True)
