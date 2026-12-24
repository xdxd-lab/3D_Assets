import bpy, json, math, os
from mathutils import Vector
D=os.path.dirname(os.path.abspath(__file__))
def measure(o):
    o.data.calc_loop_triangles()
    coords=[o.matrix_world@v.co for v in o.data.vertices]
    return {'mesh':o.name,'verts':len(coords),'tris':len(o.data.loop_triangles),'nonfinite':sum(not all(math.isfinite(c) for c in v) for v in coords),'zero_triangles':sum((coords[t.vertices[1]]-coords[t.vertices[0]]).cross(coords[t.vertices[2]]-coords[t.vertices[0]]).length<1e-12 for t in o.data.loop_triangles),'minimum':[min(v[i] for v in coords) for i in range(3)],'maximum':[max(v[i] for v in coords) for i in range(3)],'materials':[m.name for m in o.data.materials if m],'pivot':list(o.matrix_world.translation)}
bpy.ops.wm.open_mainfile(filepath=D+'/custard-courier-head.blend')
bpy.context.view_layer.update()
src=[measure(o) for o in bpy.context.scene.objects if o.type=='MESH']
assert len(src)==1 and src[0]['tris']==1216
assert bpy.context.scene.render.resolution_x==2048 and bpy.context.scene.camera.data.ortho_scale==1.25
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=D+'/custard-courier-head.glb')
bpy.context.view_layer.update()
dst=[measure(o) for o in bpy.context.scene.objects if o.type=='MESH']
assert len(dst)==1 and dst[0]['tris']==1216
for k in ['minimum','maximum','pivot']:
    assert max(abs(a-b) for a,b in zip(src[0][k],dst[0][k])) < 1e-5
for m in src+dst: assert m['nonfinite']==0 and m['zero_triangles']==0 and len(m['materials'])==1
with open(D+'/readback.json','w') as f:json.dump({'blend':src,'glb':dst,'coordinate':'GLB Y-up converted back by Blender importer'},f,indent=2)
print('PASS: BLEND and GLB')
