import bpy,pathlib,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
P=pathlib.Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
for f in sorted(P.glob('*.glb')):
 bpy.ops.import_scene.gltf(filepath=str(f))
 o=next(o for o in bpy.context.selected_objects if o.type=='MESH')
 bpy.context.view_layer.update()
 b=BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get());inv=o.matrix_world.inverted()
 print(f.name,o.name,o.location[:],o.dimensions[:])
 for z in [.56,.58,.60,.62,.64,.65,.66,.68,.70,.72,.74]:
  h,*_=b.ray_cast(inv@Vector((0,2,z)),inv.to_3x3()@Vector((0,-1,0)))
  x,*_=b.ray_cast(inv@Vector((2,0,z)),inv.to_3x3()@Vector((-1,0,0)))
  print(z,round((o.matrix_world@h).y,4) if h else None,round((o.matrix_world@x).x,4) if x else None)
