import bpy, pathlib, math,json
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'custard-courier-ear-l.blend'))
s=bpy.context.scene;ear=bpy.data.objects['LeftEar_Pivot'];head=bpy.data.objects['QA_ONLY common head 0.50x0.38x0.43'];cam=s.camera
s.frame_set(20)
ear.rotation_euler=(math.radians(20),math.radians(35),math.radians(-10))
ear.keyframe_insert(data_path='rotation_euler',frame=20)
counts={}
for f in (1,10,20):
    s.frame_set(f);bpy.context.view_layer.update()
    points=[ear.matrix_world@v.co for v in ear.data.vertices]
    inside=sum((p.x/.25)**2+(p.y/.19)**2+((p.z-.78)/.215)**2<1 for p in points)
    assert inside>0;counts[f]=inside
print('POSE OVERLAP',counts)
(P/'pose.json').write_text(json.dumps(counts))
s.frame_set(1);bpy.context.view_layer.update()
s.frame_end=20
bpy.ops.wm.save_as_mainfile(filepath=str(O/'custard-courier-ear-l.blend'),compress=True)
# QA at angle, showing outer clearance & inner face on rotated ear.
head.hide_render=False;head.hide_viewport=False
s.frame_set(20);a=math.radians(15);cam.location=(3*math.sin(a),3*math.cos(a),.5);cam.rotation_euler=(Vector((0,0,.5))-cam.location).to_track_quat('-Z','Y').to_euler();s.render.resolution_percentage=50;s.render.filepath=str(O/'qa-flipped.png');bpy.ops.render.render(write_still=True)
