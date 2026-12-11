import bpy,math,os
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
A=bpy.data.collections.new('ASSET | arctic fox winter forepaw');s.collection.children.link(A)
S=bpy.data.collections.new('STUDIO | excluded');s.collection.children.link(S)
def mat(name,col,rough):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;return m
ivory=mat('01 | Snow ivory',(.77,.77,.69),.83)
milk=mat('02 | Toe fleece',(.84,.83,.74),.84)
shade=mat('03 | Pale fur shadows',(.47,.53,.58),.90)
fluff=mat('04 | Frost tips',(.72,.77,.79),.86)
ground=mat('Stage | slate',(.060,.136,.192),.79)
root=bpy.data.objects.new('PAW_ORIGIN | ankle over ground',None);A.objects.link(root);root.empty_display_size=.02
def move(o,col):
 for c in list(o.users_collection):c.objects.unlink(o)
 col.objects.link(o)
def oval(n,loc,rad,m,seg,rings,tilt=0):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=rings,location=loc);o=bpy.context.object;move(o,A);o.name=n;o.parent=root
 for p in o.data.vertices:
  x,y,z=p.co
  # Taper the aft end; the front does not taper.
  if n.startswith('Toe'):
   x*=.84-.16*y
  p.co=(x*rad[0],y*rad[1],z*rad[2])
 o.rotation_euler.z=tilt
 o.data.materials.append(m)
 for poly in o.data.polygons:poly.use_smooth=True
 return o
body=oval('Paw | winter cuff',(0,.009,.039),(.050,.053,.034),ivory,16,8)
for i,(x,y,z,w,l,h,t) in enumerate([(-.038,-.032,.026,.0165,.032,.023,-.12),(-.014,-.041,.027,.0165,.039,.024,-.04),(.013,-.043,.027,.017,.039,.024,.03),(.038,-.034,.026,.0165,.033,.023,.12)],1):
 oval('Toe %02d | independent'%i,(x,y,z),(w,l,h),milk if i%2 else ivory,12,6,t)
for i,(x,y,z,l,ang) in enumerate([(-.024,.006,.012,.027,-.16),(0,.015,.010,.030,.07),(.024,.008,.012,.026,.17)],1):
 o=oval('Fur tuft %02d | underside'%i,(x,y,z),(.0135,l,.010),shade,8,4,ang)
 for v in o.data.vertices:
  x0,y0,z0=v.co
  u=y0/l
  v.co=(x0*(.67+.28*(1-u)),y0,z0-.0025*max(0,-u))
 o.data.materials.append(fluff)
 for p in o.data.polygons:
  p.material_index=int(p.center.y<-.002)
root['orientation']='Z=0 ground datum under ankle, X across toes, -Y forward, Z up.'
root['scope']='Static stylized paw only. Four toe objects and three underside fur objects are independently editable. No body, legs, rig or game integration.'
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.002));p=bpy.context.object;move(p,S);p.data.materials.append(ground)
def point(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,xyz,e,size,col):
 d=bpy.data.lights.new(n,'AREA');d.energy=e;d.size=size;d.color=col;o=bpy.data.objects.new(n,d);S.objects.link(o);o.location=xyz;point(o,(0,-.007,.024))
light('Key soft',(-.11,-.19,.21),2.9,.17,(1,.89,.77))
light('Fill cold',(.18,-.13,.11),1.8,.143,(.74,.86,1))
light('Rim',(-.01,.19,.17),3.6,.15,(.74,.9,1))
def cam(n,pos,target,k):
 d=bpy.data.cameras.new(n);d.type='ORTHO';d.ortho_scale=k;o=bpy.data.objects.new(n,d);S.objects.link(o);o.location=pos;point(o,target);return o
fr=cam('Front | four toes',(0,-.31,.12),(0,-.014,.030),.154)
ob=cam('Oblique | shoulder-free insert',(.20,-.22,.15),(0,-.010,.031),.181)
bt=cam('Underside | fur tufts',(.12,-.13,-.30),(0,-.010,.019),.176)
s.render.engine='CYCLES';s.cycles.samples=36;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Lake light');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.31
s.view_settings.view_transform='AgX';s.view_settings.exposure=-.52;s.camera=ob
bpy.ops.object.select_all(action='DESELECT')
for q in A.objects:q.select_set(True)
bpy.context.view_layer.objects.active=body
for sc in bpy.data.screens:
 for a in sc.areas:
  if a.type=='VIEW_3D':
   a.spaces.active.region_3d.view_rotation=ob.rotation_euler.to_quaternion()
   a.spaces.active.region_3d.view_location=Vector((0,-.01,.03));a.spaces.active.region_3d.view_distance=.18
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('polar-fox-paw.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('polar-fox-paw.glb'),export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
for c,n in [(fr,'front'),(ob,'oblique'),(bt,'underside')]:
 if n=='underside':
  p.hide_render=True
  light('Under fill',(0,-.06,-.20),2.8,.172,(.89,.94,1))
 s.camera=c;s.render.filepath=os.path.abspath('preview-'+n+'.png');bpy.ops.render.render(write_still=True)
