import bpy,math,os,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
def mesh(o):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();vs=[e.matrix_world@v.co for v in m.vertices];ts=[tuple(t.vertices) for t in m.loop_triangles];e.to_mesh_clear()
 assert all(math.isfinite(c) for v in vs for c in v)
 assert all((vs[b]-vs[a]).cross(vs[c]-vs[a]).length>1e-12 for a,b,c in ts)
 return vs,ts
def tree(o):
 v,t=mesh(o);return BVHTree.FromPolygons(v,t,all_triangles=True)
def front(t,p):
 q,*_=t.ray_cast(Vector((p.x,1,p.z)),Vector((0,-1,0)));return q.y if q is not None else None
def setpose(o,w):
 for k,v in zip(o.data.shape_keys.key_blocks[1:],w):k.value=v
 bpy.context.view_layer.update()
R={}
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':
  bpy.ops.wm.open_mainfile(filepath=os.path.abspath('custard-courier-muzzle.blend'));obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
 else:obs=imp('custard-courier-muzzle.glb')
 assert len(obs)==2
 patch=next(o for o in obs if 'Muzzle' in o.name);nose=next(o for o in obs if 'Nose' in o.name)
 assert len(patch.data.materials)==len(nose.data.materials)==1
 assert patch.data.materials[0]!=nose.data.materials[0]
 pv,pt=mesh(patch);nv,nt=mesh(nose);assert len(pt)+len(nt)<=850,(len(pt),len(nt))
 h=imp('custard-courier-head.glb')[0];m=imp('custard-courier-mouth.glb')[0];H=tree(h);P=tree(patch)
 # Every visible top patch triangle vertex and interpolated sample is on the host surface.
 patchmin=99;patchmax=-99;count=0
 for a,b,c in pt:
  for i in range(5):
   for j in range(5-i):
    p=(pv[a]*(4-i-j)+pv[b]*i+pv[c]*j)/4
    y=front(P,p);hy=front(H,p)
    if y is None or hy is None:continue
    if abs(p.y-y)<1e-6:patchmin=min(patchmin,y-hy);patchmax=max(patchmax,y-hy);count+=1
 assert count>500 and patchmin>.00015 and patchmax<.00060,(count,patchmin,patchmax)
 # actual 7 visemes and pairwise transitions. Every mouth triangle sample must be covered by
 # the base patch (XZ) but remain in front of that base.
 gap=99;mouthz=-99;mouth_samples=0;poses=0
 for i in range(7):
  for j in range(i+1,7):
   for k in range(5):
    w=[0.]*7;w[i]=1-k/4;w[j]=k/4;setpose(m,w[1:]);v,t=mesh(m);poses+=1
    mouthz=max(mouthz,max(q.z for q in v))
    for a,b,c in t:
     for x in range(4):
      for y in range(4-x):
       p=(v[a]*(3-x-y)+v[b]*x+v[c]*y)/3
       yy=front(P,p);assert yy is not None,(p,i,j,k)
       gap=min(gap,p.y-yy);mouth_samples+=1
 assert gap>.00025,gap
 ns=[]
 for i in range(11):
  setpose(nose,[i/10]);v,t=mesh(nose);zmin=min(q.z for q in v);assert zmin-mouthz>.004
  # buried back center under head, nose tip above patch; fixed boundary
  ns.append({'weight':i/10,'triangles':len(t),'z_gap':zmin-mouthz,'tip_y':max(q.y for q in v)})
 allv=pv+nv;dims=[max(v[i] for v in allv)-min(v[i] for v in allv) for i in range(3)]
 R[kind]={'triangles':[len(pt),len(nt)],'dims':dims,'patch_pivot':list(patch.location),'nose_pivot':list(nose.location),'patch_samples':count,'patch_clearance':[patchmin,patchmax],'mouth_poses':poses,'mouth_samples':mouth_samples,'minimum_mouth_patch_gap':gap,'sniff':ns}
json.dump(R,open('readback.json','w'),indent=2)
print('VERIFY_OK',R)
