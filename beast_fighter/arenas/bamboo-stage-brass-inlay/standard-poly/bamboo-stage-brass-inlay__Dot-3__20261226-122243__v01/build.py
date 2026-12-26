import bpy,os,math,bmesh
from mathutils import Vector
O=os.path.dirname(os.path.abspath(__file__))
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,c,metal=0,rough=.62):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough;return m
wood=mat('Walnut | subtle longitudinal grain',(.12,.07,.042),0,.82)
wood.node_tree.nodes.get('Principled BSDF').inputs['Specular IOR Level'].default_value=.17
tex=wood.node_tree.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(O+'/walnut-grain.png');tex.image.pack();tex.extension='REPEAT';wood.node_tree.links.new(tex.outputs['Color'],wood.node_tree.nodes.get('Principled BSDF').inputs['Base Color'])
brass=mat('Brass | satin inlaid',(.36,.21,.067),.72,.43)
joint=mat('Walnut | dark flush join',(.037,.025,.018),0,.77)
edge=mat('Stage | dark wood substrate',(.055,.034,.021),0,.78)
xs=[0,.006,.248,.252,.494,.506,.748,.752,.994,1]
ys=[0,.006,.494,.506,.994,1]
nx,ny=len(xs),len(ys);N=nx*ny;vs=[(x,y,z) for z in (0,.04) for y in ys for x in xs]
faces=[];indices=[];defidx=lambda i,j,k: k*N+j*nx+i
def face(ids,ma):faces.append(ids);indices.append(ma)
for j in range(ny-1):
 for i in range(nx-1):
  a,b,c,d=[defidx(u,v,0) for u,v in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]]
  face((d,c,b,a),3)
  # 12mm brass rails around half-meter squares, 4mm dark joins along wood boards.
  ma=1 if i in (0,4,8) or j in (0,2,4) else (2 if i in (2,6) else 0)
  face((a+N,b+N,c+N,d+N),ma)
for i in range(nx-1):
 a,b=defidx(i,0,0),defidx(i+1,0,0);face((a,b,b+N,a+N),3)
 a,b=defidx(i,ny-1,0),defidx(i+1,ny-1,0);face((b,a,a+N,b+N),3)
for j in range(ny-1):
 a,b=defidx(0,j,0),defidx(0,j+1,0);face((b,a,a+N,b+N),3)
 a,b=defidx(nx-1,j,0),defidx(nx-1,j+1,0);face((a,b,b+N,a+N),3)
m=bpy.data.meshes.new('StageTile__flush_brass');m.from_pydata(vs,[],faces);m.update()
ob=bpy.data.objects.new('Stage_Tile__corner_pivot',m);bpy.context.collection.objects.link(ob)
for ma in (wood,brass,joint,edge):m.materials.append(ma)
for p,ma in zip(m.polygons,indices):p.material_index=ma
uv=m.uv_layers.new(name='UVMap')
for l in m.loops:
 v=m.vertices[l.vertex_index].co;uv.data[l.index].uv=(v.x,v.y)
ob['tile_pitch_m']=1.;ob['top_z_m']=.04;ob['brass_width_m']=.012;ob['walk_surface']='Continuous level top; collision proxy separate'
# Separate 12-tri exact footprint collider in independent collection, hidden from scene renders and visual export.
coll=bpy.data.collections.new('COLLISION_OPTIONAL');bpy.context.scene.collection.children.link(coll)
bpy.ops.mesh.primitive_cube_add(size=1,location=(.5,.5,.02));co=bpy.context.object;co.name='COLLIDER__tile_box';co.scale=(1,1,.04);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
for c in list(co.users_collection):c.objects.unlink(co)
coll.objects.link(co);co.display_type='WIRE';co.hide_render=True;co.hide_set(True)
sc=bpy.context.scene;sc.unit_settings.system='METRIC';sc.render.engine='CYCLES';sc.cycles.samples=64;sc.cycles.use_denoising=False;sc.cycles.adaptive_threshold=.03;sc.render.resolution_x=sc.render.resolution_y=920;sc.render.resolution_percentage=100;sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.view_settings.view_transform='AgX';sc.world.color=(.19,.19,.19)
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def area(name,loc,power,size,color):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.color=color;d.size=size;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;aim(o,(.5,.5,0))
area('Soft amber key',(.5,1.6,2.4),145,2,(1,.9,.75));area('Moonlight fill',(-1,-.5,1.5),75,1.8,(.83,.91,1));area('Brass rim',(1.4,-.7,1.8),85,1.5,(1,.91,.8))
cam=bpy.data.objects.new('Preview camera',bpy.data.cameras.new('Preview camera'));bpy.context.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=1.65
cam.location=(1.85,2.05,1.7);aim(cam,(.5,.5,.02))
bpy.ops.wm.save_as_mainfile(filepath=O+'/bamboo-stage-brass-inlay.blend')
bpy.ops.object.select_all(action='DESELECT');ob.select_set(True);bpy.context.view_layer.objects.active=ob
bpy.ops.export_scene.gltf(filepath=O+'/bamboo-stage-brass-inlay.glb',export_format='GLB',use_selection=True,export_animations=False)
bpy.ops.object.select_all(action='DESELECT');co.hide_set(False);co.select_set(True);bpy.context.view_layer.objects.active=co
bpy.ops.export_scene.gltf(filepath=O+'/collision-box.glb',export_format='GLB',use_selection=True,export_animations=False);co.hide_set(True)
def render(name):sc.render.filepath=O+'/'+name+'.png';bpy.ops.render.render(write_still=True)
render('preview')
cam.location=(.5,.5,3);cam.rotation_euler=(0,0,0);cam.data.ortho_scale=1.2;render('top')
# 4-up seam test, no overlap.
for x,y in [(1,0),(0,1),(1,1)]:
 dup=ob.copy();dup.data=ob.data;dup.location=(x,y,0);dup.name='QA_repeat';bpy.context.collection.objects.link(dup)
cam.location=(1,1,4);cam.rotation_euler=(0,0,0);cam.data.ortho_scale=2.20;render('qa-four-tile-top')
cam.location=(2.6,3.0,2.3);aim(cam,(1,1,.02));cam.data.ortho_scale=3.1;render('qa-four-tile-angle')
print('BUILD_OK')
