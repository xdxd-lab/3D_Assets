import bpy,pathlib
P=pathlib.Path(__file__).parent;O=P if (P/'metadata.md').exists() else P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'starlane-arch-bay.blend'))
obs=list(bpy.data.collections['ARCH_VISUAL'].objects)
bpy.ops.object.select_all(action='DESELECT')
for ob in obs:ob.select_set(True)
bpy.context.view_layer.objects.active=obs[0]
bpy.ops.object.join()
ob=bpy.context.object;ob.name='Starlane_Arch_Bay_Visual';ob.data.name='Starlane_Arch_Bay_Visual'
ob.data.calc_loop_triangles()
assert len(ob.data.loop_triangles)==1712
bpy.ops.export_scene.gltf(filepath=str(O/'starlane-arch-bay.glb'),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
print('COMPACT_OK',len(ob.data.materials))
