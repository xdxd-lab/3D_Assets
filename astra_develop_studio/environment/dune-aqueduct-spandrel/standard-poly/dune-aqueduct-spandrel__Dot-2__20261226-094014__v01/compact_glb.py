import bpy,pathlib
P=pathlib.Path(__file__).parent;O=P if (P/'metadata.md').exists() else P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'dune-aqueduct-spandrel.blend'))
obs=list(bpy.data.collections['VISUAL_SPANDREL'].objects)
bpy.ops.object.select_all(action='DESELECT')
for ob in obs:ob.select_set(True)
bpy.context.view_layer.objects.active=obs[0];bpy.ops.object.join()
ob=bpy.context.object;ob.name='Dune_Aqueduct_Spandrel_Visual';ob.data.name=ob.name;ob.data.calc_loop_triangles()
assert len(ob.data.loop_triangles)==1076
bpy.ops.export_scene.gltf(filepath=str(O/'dune-aqueduct-spandrel.glb'),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
print('COMPACT_OK',len(ob.data.materials))
