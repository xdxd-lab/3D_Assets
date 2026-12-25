import bpy,json,pathlib
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'custard-courier-ear-r.blend'))
s=bpy.context.scene;r=bpy.data.objects['RightEar_Pivot']
with bpy.data.libraries.load(str(P.parent/'ear303/delivery/custard-courier-ear-l.blend'),link=False) as (a,b):
    b.objects=['LeftEar_Pivot']
l=b.objects[0];s.collection.objects.link(l)
s.frame_set(1)
bpy.context.view_layer.update()
assert abs(l.location.x+r.location.x)<1e-6
dist=max((Vector((-a.co.x,a.co.y,a.co.z))-b.co).length for a,b in zip(l.data.vertices,r.data.vertices))
assert dist<1e-6
head=bpy.data.objects['QA_ONLY common head 0.50x0.38x0.43'];head.hide_render=False;head.hide_viewport=False
counts={}
for f in [1,10,20]:
    s.frame_set(f);bpy.context.view_layer.update()
    def overlap(o):
        return sum((p.x/.25)**2+(p.y/.19)**2+((p.z-.78)/.215)**2<1 for p in (o.matrix_world@v.co for v in o.data.vertices))
    counts[str(f)]={'left':overlap(l),'right':overlap(r)}
    assert min(counts[str(f)].values())>0
s.frame_set(1);s.render.resolution_percentage=50;s.render.filepath=str(O/'qa-pair.png');bpy.ops.render.render(write_still=True)
(O/'validation-pose.json').write_text(json.dumps({'mirror_max_error_m':dist,'overlap':counts},indent=2))
