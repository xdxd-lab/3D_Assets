import bpy,math,os,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import Counter
O=os.path.dirname(os.path.abspath(__file__))
def inspect(form):
 obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(obs)==1
 ob=obs[0];m=ob.data;m.calc_loop_triangles();v=[ob.matrix_world@q.co for q in m.vertices]
 dims=[max(p[k] for p in v)-min(p[k] for p in v) for k in range(3)]
 assert max(abs(a-b) for a,b in zip(dims,[4,3,2.5]))<1e-6,dims
 assert all(math.isfinite(c) for p in v for c in p);assert len(m.materials)==5
 assert all(t.area>1e-9 for t in m.loop_triangles)
 assert all(p.material_index<len(m.materials) for p in m.polygons)
 assert len(m.loop_triangles)<=1300
 assert ob.matrix_world.translation.length<1e-6 and max(p.z for p in v)<1e-6 and abs(min(p.z for p in v)+2.5)<1e-6
 e=Counter()
 for t in m.loop_triangles:
  pts=[tuple(round(c,6) for c in v[i]) for i in t.vertices]
  for a,b in zip(pts,pts[1:]+pts[:1]):e[tuple(sorted((a,b)))]+=1
 assert set(e.values())=={2},Counter(e.values())
 tree=BVHTree.FromPolygons(v,[list(t.vertices) for t in m.loop_triangles],all_triangles=True)
 errs=[]
 for i in range(81):
  for j in range(61):
   x=-1.1+2.2*i/80;y=-.7+1.4*j/60
   p,n,ind,d=tree.ray_cast(Vector((x,y,1)),Vector((0,0,-1)))
   assert p is not None and abs(p.z)<1e-6 and n.z>.999,(form,x,y,p,n)
   errs.append(abs(p.z))
 area=sum(t.area for t in m.loop_triangles if all(abs(v[i].z)<1e-6 for i in t.vertices))
 assert area>6
 return {'format':form,'dimensions_m':dims,'triangles':len(m.loop_triangles),'materials':len(m.materials),'root_xyz_m':list(ob.matrix_world.translation),'top_z':max(p.z for p in v),'bottom_z':min(p.z for p in v),'flat_top_area_m2':area,'flat_core_test_rectangle_m':[2.2,1.4],'top_ray_count':len(errs),'top_max_error_m':max(errs),'closed_welded_edges':True,'collision_mesh_count':0}
bpy.ops.wm.open_mainfile(filepath=O+'/cloud-terrace-distant-islet.blend');r1=inspect('blend')
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False);bpy.ops.import_scene.gltf(filepath=O+'/cloud-terrace-distant-islet.glb');r2=inspect('glb');assert r1['triangles']==r2['triangles']
json.dump([r1,r2],open(O+'/qa-results.json','w'),indent=2);print(json.dumps([r1,r2],indent=2));print('VERIFY_OK')
