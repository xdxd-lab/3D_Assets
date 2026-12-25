import bpy,math,pathlib,json
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'custard-courier-upper-arm-r.blend'))
s=bpy.context.scene;r=bpy.data.objects['RightUpperArm_ShoulderPivot'];head=bpy.data.objects['QA_ONLY torso 0.36x0.29x0.42'];head.hide_render=False;head.hide_viewport=False
with bpy.data.libraries.load(str(P.parent/'arm313/delivery/custard-courier-upper-arm-l.blend'),link=False) as (a,b):
    b.objects=['LeftUpperArm_ShoulderPivot']
l=b.objects[0];s.collection.objects.link(l);s.frame_set(1);bpy.context.view_layer.update()
err=max((Vector((-a.co.x,a.co.y,a.co.z))-b.co).length for a,b in zip(l.data.vertices,r.data.vertices));assert err<1e-6
rows=[]
for f in (1,10,20,30):
    s.frame_set(f);bpy.context.view_layer.update()
    a=l.matrix_world@Vector(l['elbow_local_m']);b=r.matrix_world@Vector(r['elbow_local_m'])
    e=(Vector((-a.x,a.y,a.z))-b).length
    assert e<1e-6
    rows.append({'frame':f,'elbow_l':list(a),'elbow_r':list(b),'mirror_error_m':e})
s.frame_set(1);s.render.resolution_percentage=50;s.cycles.samples=16;s.render.filepath=str(O/'qa-pair.png');bpy.ops.render.render(write_still=True)
(O/'validation-pair.json').write_text(json.dumps({'mesh_mirror_error_m':err,'elbow_pose_pairs':rows},indent=2))
