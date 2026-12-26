import bpy,pathlib
P=pathlib.Path(__file__).parent;O=P if (P/'metadata.md').exists() else P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'starlane-lantern-niche.blend'))
body=list(bpy.data.collections['VISUAL_BODY'].objects);glow=list(bpy.data.collections['VISUAL_EMISSIVE'].objects)
bpy.ops.object.select_all(action='DESELECT')
for o in body:o.select_set(True)
bpy.context.view_layer.objects.active=body[0];bpy.ops.object.join()
o=bpy.context.object;o.name='Starlane_Niche_Body';o.data.name='Starlane_Niche_Body'
for g in glow:g.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(O/'starlane-lantern-niche.glb'),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
print('COMPACT_OK',len(o.data.materials),len(glow))
