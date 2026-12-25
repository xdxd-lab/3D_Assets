import bpy,math,json,pathlib
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
P=pathlib.Path(__file__).parent;O=P/'delivery';bpy.ops.wm.open_mainfile(filepath=str(O/'custard-courier-paw-l.blend'))
p=bpy.data.objects['LeftPaw_WristPivot'];f=bpy.data.objects['QA_ONLY actual forearm 317'];f.hide_viewport=False;bpy.context.view_layer.update();tree=BVHTree.FromObject(f,bpy.context.evaluated_depsgraph_get())
S=Vector((-.18,0,.57));E=Vector((-.225,0,.4));W=Vector((-.24,0,.27))
def inside(loc,d):
 d=Vector(d).normalized();n=0
 for _ in range(20):
    q,_,_,_=tree.ray_cast(loc,d)
    if q is None:break
    n+=1;loc=q+d*1e-6
 return n%2==1
rows=[]
for angle1 in [-30,0,30]:
 R1=Matrix.Rotation(math.radians(angle1),3,'Y');Ew=S+R1@(E-S)
 for angle2 in [-30,0,30]:
    R2=Matrix.Rotation(math.radians(angle2),3,'Y');F=R1@R2;Fw=Ew+F@(W-E)
    for state in [0,1]:
        p.data.shape_keys.key_blocks['Open'].value=state;bpy.context.view_layer.update();e=p.evaluated_get(bpy.context.evaluated_depsgraph_get())
        pts=[Fw+F@v.co for v in e.data.vertices];local=[F.inverted()@(v-Ew) for v in pts]
        c=sum(inside(x,(.831,.371,.191)) for x in local);d=sum(inside(x,(-.261,1,.311)) for x in local);assert c==d==118
        rows.append({'shoulder_deg':angle1,'elbow_deg':angle2,'open':state,'wrist_world':list(Fw),'forearm_overlap':c})
(O/'validation-chain.json').write_text(json.dumps({'relative_hierarchy':'shoulder→elbow→wrist; both mesh poses use same parent frame','samples':rows},indent=2));print('18 chain samples with 118 vertices')
