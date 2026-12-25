import bpy,math,os
from mathutils import Vector,Matrix
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.open_mainfile(filepath=os.path.abspath('cloud-elephant-shin-r.blend'))
o=next(o for o in bpy.context.scene.objects if o.type=='MESH');s=bpy.context.scene;cam=s.camera;p=o.location.copy()
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def render(name,res):
 s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
cam.location=(0,3,.5);aim(cam,(0,0,.5));imp('cloud-elephant-torso.glb');imp('cloud-elephant-thigh-l.glb');imp('cloud-elephant-thigh-r.glb');imp('cloud-elephant-shin-l.glb')
bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16)
proxy=bpy.context.object;proxy.name='QA foot proxy';proxy.scale=(.038,.048,.039);mat=bpy.data.materials.new('QA neutral grey');mat.diffuse_color=(.39,.39,.39,1);proxy.data.materials.append(mat)
for face in proxy.data.polygons:face.use_smooth=True
cam.location=(1.5,2.598076,.5);aim(cam,(0,0,.5))
for frame,name in [(1,'neutral'),(10,'plus30'),(20,'minus30')]:
 s.frame_set(frame);proxy.location=o.matrix_world@Vector((0,0,-.115));proxy.rotation_euler=o.rotation_euler.copy();render('qa-shin-'+name+'.png',1024)
print('BUILD_OK',len(o.data.vertices),len(o.data.polygons),list(p))
