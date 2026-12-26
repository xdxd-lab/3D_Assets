import bpy, os, math, json, struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
O=os.path.dirname(os.path.abspath(__file__))
def inspect(form):
 obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(obs)==1
 ob=obs[0]; m=ob.data;m.calc_loop_triangles();v=[ob.matrix_world@q.co for q in m.vertices]
 assert len(m.loop_triangles)==2 and all(t.area>0 for t in m.loop_triangles)
 assert all(math.isfinite(q) for p in v for q in p)
 assert len(m.materials)==1 and m.materials[0].use_nodes
 assert max(abs(max(p[k] for p in v)-min(p[k] for p in v)-[2,.35,0][k]) for k in range(3))<1e-6
 assert ob.matrix_world.translation.length<1e-6
 assert all(abs(p.z-.003)<1e-6 for p in v)
 assert all((ob.matrix_world.to_3x3()@p.normal).z>.999 for p in m.polygons)
 uv=m.uv_layers.active.data
 corners={tuple(round(q,5) for q in v[l.vertex_index]):tuple(round(q,5) for q in uv[l.index].uv) for l in m.loops}
 assert set(corners.values())=={(0,0),(0,1),(1,0),(1,1)}
 assert all(abs(p[0]/2-u[0])<1e-5 for p,u in corners.items())
 # translated neighboring strip has identical seam corners; sample linear interpolation along seam.
 left=sorted([p for p in v if abs(p.x)<1e-6],key=lambda p:p.y)
 right=sorted([p for p in v if abs(p.x-2)<1e-6],key=lambda p:p.y)
 errors=[(a.lerp(b,i/1000)+Vector((2,0,0))-c.lerp(d,i/1000)).length for a,b,c,d in [(left[0],left[1],right[0],right[1])] for i in range(1001)]
 assert max(errors)<1e-6
 tex=[n for n in m.materials[0].node_tree.nodes if n.type=='TEX_IMAGE'];assert len(tex)==1
 assert tex[0].image.size[:]==(1024,256) and tex[0].image.packed_file is not None
 return {'format':form,'dimensions_m':[max(p[k] for p in v)-min(p[k] for p in v) for k in range(3)],'tris':len(m.loop_triangles),'materials':len(m.materials),'pivot':list(ob.matrix_world.translation),'elevation':v[0].z,'seam_samples':len(errors),'max_seam_error_m':max(errors),'texture_size':list(tex[0].image.size),'open_plane_intentional':True}
bpy.ops.wm.open_mainfile(filepath=O+'/lake-ice-reflection-strip.blend');r1=inspect('blend')
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=O+'/lake-ice-reflection-strip.glb');r2=inspect('glb')
with open(O+'/qa-geometry.json','w') as f:json.dump([r1,r2],f,indent=2)
print(json.dumps([r1,r2],indent=2));print('VERIFY_OK')
