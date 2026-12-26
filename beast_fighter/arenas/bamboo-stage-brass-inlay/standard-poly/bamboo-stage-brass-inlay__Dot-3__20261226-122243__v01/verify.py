import bpy, math, json, os
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import Counter
O=os.path.dirname(os.path.abspath(__file__))
def verify(form,ob,matnum):
 m=ob.data;m.calc_loop_triangles();v=[ob.matrix_world@p.co for p in m.vertices]
 dims=[max(p[k] for p in v)-min(p[k] for p in v) for k in range(3)]
 assert all(abs(a-b)<1e-6 for a,b in zip(dims,[1,1,.04]))
 assert all(math.isfinite(c) for p in v for c in p)
 assert all(t.area>1e-10 for t in m.loop_triangles) and len(m.materials)==matnum
 assert all(p.material_index<len(m.materials) for p in m.polygons) if matnum else True
 e=Counter()
 for t in m.loop_triangles:
  pts=[tuple(round(c,6) for c in v[i]) for i in t.vertices]
  for a,b in zip(pts,pts[1:]+pts[:1]):e[tuple(sorted((a,b)))]+=1
 assert set(e.values())=={2},Counter(e.values())
 assert all(abs(min(p[k] for p in v))<1e-6 for k in range(3))
 b=BVHTree.FromPolygons(v,[list(t.vertices) for t in m.loop_triangles],all_triangles=True)
 maxerr=0
 # dense rays at and around every brass and plank join plus intermediate positions
 samples=sorted(set([i/100 for i in range(101)]+[max(0,min(1,x+d)) for x in [.006,.248,.252,.494,.506,.748,.752,.994] for d in [-.00001,0,.00001]]))
 for x in samples:
  for y in samples:
   p,n,i,d=b.ray_cast(Vector((x,y,.1)),Vector((0,0,-1)))
   assert p is not None,(form,x,y)
   err=abs(p.z-.04);maxerr=max(maxerr,err)
   assert err<1e-6 and n.z>.999,(form,x,y,p,n)
 # compare translated seam vertices along 4 boundaries (top and bottom)
 for axis in (0,1):
  a=sorted([tuple(round(p[k],6) for k in range(3) if k!=axis) for p in v if abs(p[axis])<1e-6])
  z=sorted([tuple(round(p[k],6) for k in range(3) if k!=axis) for p in v if abs(p[axis]-1)<1e-6])
  assert a==z,(form,axis)
 if matnum:
  tx=[n for material in m.materials for n in material.node_tree.nodes if n.type=='TEX_IMAGE'];assert tx and tx[0].image.packed_file and tuple(tx[0].image.size)==(768,768)
 return {'format':form,'dimensions_m':dims,'triangles':len(m.loop_triangles),'material_count':len(m.materials),'top_samples':len(samples)**2,'top_max_error_m':maxerr,'closed':True,'seam_vertices_match':True}
bpy.ops.wm.open_mainfile(filepath=O+'/bamboo-stage-brass-inlay.blend')
r1=verify('blend',bpy.data.objects['Stage_Tile__corner_pivot'],4)
assert r1['triangles']<=700
col=bpy.data.objects['COLLIDER__tile_box'];r2=verify('blend_proxy',col,0);assert r2['triangles']==12
bpy.ops.object.select_all(action='SELECT');col.hide_set(False);col.select_set(True);bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=O+'/bamboo-stage-brass-inlay.glb')
obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(obs)==1
r3=verify('glb_visual',obs[0],4);assert r3['triangles']==r1['triangles']
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False);bpy.ops.import_scene.gltf(filepath=O+'/collision-box.glb')
obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(obs)==1
# Blender GLTF importer may supply no material or default; verify geometry without checking texture.
r4=verify('glb_proxy',obs[0],0);assert r4['triangles']==12
json.dump([r1,r2,r3,r4],open(O+'/qa-geometry.json','w'),indent=2);print(json.dumps([r1,r2,r3,r4],indent=2));print('VERIFY_OK')
