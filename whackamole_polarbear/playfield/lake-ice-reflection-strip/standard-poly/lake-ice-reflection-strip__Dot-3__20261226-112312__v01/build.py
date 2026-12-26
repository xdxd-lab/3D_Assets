import bpy, os, math
from mathutils import Vector
O=os.path.dirname(os.path.abspath(__file__))
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
sc=bpy.context.scene;sc.unit_settings.system='METRIC'
# Exact plane 2m x .35m, +X tile direction; 3mm local offset prevents coplanar z-fighting on flat ice.
mesh=bpy.data.meshes.new('ThinIceStrip')
mesh.from_pydata([(0,-.175,.003),(2,-.175,.003),(2,.175,.003),(0,.175,.003)],[],[(0,1,2,3)]);mesh.update()
uv=mesh.uv_layers.new(name='UVMap')
# Image rows are periodic in x; the transparent top/bottom feathering is symmetric.
for l in mesh.loops:uv.data[l.index].uv=[(0,0),(1,0),(1,1),(0,1)][l.vertex_index]
ob=bpy.data.objects.new('Ice_Reflection_Overlay__LeftEdgePivot',mesh);bpy.context.collection.objects.link(ob)
ob['tile_offset_m']=2.0;ob['layer_height_m']=.003;ob['intended_use']='Alpha blended decorative reflection hint, no environment mirror or collision'
m=bpy.data.materials.new('Thin ice | alpha reflection ripple');m.use_nodes=True;m.surface_render_method='BLENDED';m.use_transparency_overlap=False
nodes=m.node_tree.nodes;bs=nodes.get('Principled BSDF')
bs.inputs['Roughness'].default_value=.46;bs.inputs['Metallic'].default_value=0;bs.inputs['Specular IOR Level'].default_value=.25
tex=nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(O+'/reflection-rgba.png');tex.image.pack();tex.extension='REPEAT';tex.interpolation='Linear'
m.node_tree.links.new(tex.outputs['Color'],bs.inputs['Base Color']);m.node_tree.links.new(tex.outputs['Alpha'],bs.inputs['Alpha']);ob.data.materials.append(m)
# Alpha-blended Cycles preview; no dependencies
sc.render.engine='CYCLES';sc.cycles.samples=96;sc.cycles.use_denoising=False;sc.cycles.adaptive_threshold=.03
sc.render.resolution_x=sc.render.resolution_y=840;sc.render.resolution_percentage=100;sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='AgX';sc.world.color=(.40,.40,.40)
def aim(o,at):o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler()
cam=bpy.data.objects.new('Preview camera',bpy.data.cameras.new('Preview camera'));bpy.context.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=2.25
cam.location=(1,0,3);cam.rotation_euler=(0,0,0)
def area(name,loc,power,size):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;aim(o,(1,0,0))
area('Soft skylight',(1,-.4,2.3),220,3);area('Cool fill',(1,1.3,1.6),80,2)
bpy.ops.wm.save_as_mainfile(filepath=O+'/lake-ice-reflection-strip.blend')
bpy.ops.object.select_all(action='DESELECT');ob.select_set(True);bpy.context.view_layer.objects.active=ob
bpy.ops.export_scene.gltf(filepath=O+'/lake-ice-reflection-strip.glb',export_format='GLB',use_selection=True,export_animations=False)
def render(name):sc.render.filepath=O+'/'+name+'.png';bpy.ops.render.render(write_still=True)
render('preview')
# QA only: two adjacent instances on an original test-color ice plane; absent from source/export.
other=ob.copy();other.data=ob.data;other.location.x=2;bpy.context.collection.objects.link(other);other.name='QA_tile_repeat'
bpy.ops.mesh.primitive_plane_add(size=1,location=(2,0,0));proxy=bpy.context.object;proxy.name='QA_proxy_ice_only';proxy.scale=(4.4,1.1,1)
p=bpy.data.materials.new('QA only | muted glacial blue');p.use_nodes=True;bs=p.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(.045,.145,.22,1);bs.inputs['Roughness'].default_value=.76;proxy.data.materials.append(p)
cam.location=(2,0,4);cam.rotation_euler=(0,0,0);cam.data.ortho_scale=4.5
render('qa-two-tiles-top')
cam.location=(2,3,3.1);aim(cam,(2,0,0));cam.data.ortho_scale=4.5
render('qa-two-tiles-angle')
print('BUILD_OK')
