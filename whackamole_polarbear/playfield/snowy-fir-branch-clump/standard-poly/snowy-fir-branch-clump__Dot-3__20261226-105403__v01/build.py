import bpy, math, os, json, random, bmesh
from mathutils import Vector
from math import sin,cos,pi
O=os.path.dirname(os.path.abspath(__file__))
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.context.scene.unit_settings.system='METRIC'
def mat(name, col, rough=.8):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;return m
bark=mat('Bark | warm spruce',(.22,.105,.047));needle=mat('Spruce | deep teal',(.012,.095,.047));tip=mat('Spruce | fresh teal',(.024,.185,.083));snow=mat('Snow | soft ivory',(.87,.94,.99),.56)
def mesh(name,vs,fs,materials,indices=None):
 me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);me.update()
 bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free()
 ob=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(ob)
 for m in materials:me.materials.append(m)
 for i,p in enumerate(me.polygons):p.use_smooth=True;p.material_index=indices[i] if indices is not None else 0
 return ob
def tube(name,start,end,profiles,n,mats,snowy=False,phase=0):
 start,end=Vector(start),Vector(end);axis=(end-start).normalized();u=Vector((-axis.y,axis.x,0)).normalized();v=axis.cross(u).normalized()
 vs=[];fs=[];ix=[]
 for ri,(t,w,h,offset) in enumerate(profiles):
  c=start.lerp(end,t)+v*offset
  for k in range(n):
   a=2*pi*k/n
   # slightly angular tips and alternating needle-edge points
   fac=1+(.08*sin(ri*1.91+k*2.72+phase) if not snowy else .04*sin(ri*2.42+k*1.31+phase))
   p=c+u*(w*cos(a)*fac)+v*(h*sin(a)*fac)
   vs.append(tuple(p))
 fs.append(tuple(reversed(range(n))));ix.append(0)
 for r in range(len(profiles)-1):
  for k in range(n):
   fs.append((r*n+k,r*n+(k+1)%n,(r+1)*n+(k+1)%n,(r+1)*n+k));ix.append((1 if (len(mats)>1 and (r>=2 or (k in (1,2) and r==1))) else 0))
 fs.append(tuple((len(profiles)-1)*n+k for k in range(n)));ix.append(len(mats)-1)
 return mesh(name,vs,fs,mats,ix)
stem=tube('Branch_Root__pivot',(0,0,0),(.86,0,.075),[(0,.028,.029,0),(.28,.023,.024,0),(.65,.017,.018,0),(1,.003,.004,0)],8,[bark])
# Alternating fan with a raised crown and two shorter, frontmost tips.
sprays=[((.115,0,.008),(.43,-.255,.04),.105,.072),((.18,0,.015),(.52,.25,.045),.107,.074),
 ((.32,-.015,.025),(.64,-.235,.105),.101,.078),((.38,.015,.03),(.74,.24,.11),.101,.082),
 ((.52,-.008,.044),(.83,-.13,.145),.082,.064),((.54,.006,.043),(.86,.135,.145),.082,.065),
 ((.31,0,.05),(.90,0,.17),.115,.105)]
green=[];white=[]
for i,(a,b,w,h) in enumerate(sprays):
 # 4 rings, low-poly foliage fans with sharp tips
 g=tube('Needles_%02d'%(i+1),a,b,[(0,w*.13,h*.26,0),(.28,w,h*.9,0),(.68,w*.72,h,0),(1,.002,.002,0)],8,[needle,tip],phase=i)
 # Four low-cost pointed needle tufts per fan. Closed tetrahedra rooted inside the fan.
 axis=(Vector(b)-Vector(a)).normalized();u=Vector((-axis.y,axis.x,0)).normalized();v=axis.cross(u).normalized()
 spikes=[]
 for j,t in enumerate((.22,.48)):
  for sign in (-1,1):
   c=Vector(a).lerp(Vector(b),t)+u*sign*w*.42-v*h*.12
   p=Vector(a).lerp(Vector(b),t+.21)+u*sign*w*(1.22 if j==0 else 1.04)-v*h*.14
   b1=c+v*h*.29; b2=c-v*h*.26-axis*w*.18; b3=c-v*h*.25+axis*w*.18
   spikes.append(mesh('Tuft', [b1,b2,b3,p],[(0,1,2),(0,3,1),(1,3,2),(2,3,0)],[needle]))
 bpy.ops.object.select_all(action='DESELECT')
 for ob in [g]+spikes:ob.select_set(True)
 bpy.context.view_layer.objects.active=g;bpy.ops.object.join()
 green.append(g)
 # snow pillow with low draping lower edges; separate from foliage
 s=tube('Snow_Cap_%02d'%(i+1),a,b,[(.10,w*.30,h*.22,h*.62),(.32,w*.82,h*.42,h*.79),(.68,w*.60,h*.39,h*.91),(.9,w*.12,h*.10,h*.54)],6,[snow],True,i)
 white.append(s)
# Keep root at origin and enforce ticket envelope using full mesh xyz hull.
objs=[stem]+green+white
mins=[min(v.co[k] for ob in objs for v in ob.data.vertices) for k in range(3)]
maxs=[max(v.co[k] for ob in objs for v in ob.data.vertices) for k in range(3)]
scale=[d/(hi-lo) for d,hi,lo in zip((.9,.55,.4),maxs,mins)]
# root center stays at x=0, y=0,z=0; x root cap x projection may be slightly negative from stem tilt: shift X only
for ob in objs:
 for v in ob.data.vertices:
  v.co.x=(v.co.x-mins[0])*scale[0];v.co.y*=scale[1];v.co.z*=scale[2]
 ob.data.update()
# parent groups at branch root
root=bpy.data.objects.new('ROOT__branch_attachment',None);bpy.context.collection.objects.link(root)
root.empty_display_type='ARROWS';root.empty_display_size=.10
for ob in objs:ob.parent=root
root['anchor']='X=0 root cut; root center Y=Z=0; +X branch tip; +Z up; +Y front'
sc=bpy.context.scene
# Render setup
sc.render.engine='CYCLES';sc.cycles.samples=64;sc.cycles.use_denoising=False;sc.cycles.adaptive_threshold=.04;sc.render.resolution_x=840;sc.render.resolution_y=840;sc.render.resolution_percentage=100;sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='AgX';sc.world.color=(.30,.30,.30)
target=Vector((.44,0,.12))
def aim(o,at):o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler()
def area(name,loc,power,size):
 l=bpy.data.lights.new(name,'AREA');l.energy=power;l.shape='DISK';l.size=size;o=bpy.data.objects.new(name,l);bpy.context.collection.objects.link(o);o.location=loc;aim(o,target)
area('Key frost',(.25,1.4,1.8),130,1.3);area('Fill',(.4,-1.2,.8),75,1.5);area('Rim',(1.3,-.25,1.7),100,1.2)
cam=bpy.data.objects.new('Preview camera',bpy.data.cameras.new('Preview camera'));bpy.context.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=1.20
def pose(pos):cam.location=pos;aim(cam,target)
pose((1.35,1.75,1.6))
bpy.ops.wm.save_as_mainfile(filepath=O+'/snowy-fir-branch-clump.blend')
bpy.ops.object.select_all(action='DESELECT')
for ob in [root]+objs:ob.select_set(True)
bpy.context.view_layer.objects.active=root
bpy.ops.export_scene.gltf(filepath=O+'/snowy-fir-branch-clump.glb',export_format='GLB',use_selection=True,export_animations=False)
def render(name,pos,hide=False):
 pose(pos)
 for o in white:o.hide_render=hide
 sc.render.filepath=O+'/'+name+'.png';bpy.ops.render.render(write_still=True)
render('preview',(1.35,1.75,1.6))
render('top',(.44,.001,3))
render('side',(.44,3,.12))
render('qa-snow-removed',(1.35,1.75,1.6),True)
print('BUILD_OK')
