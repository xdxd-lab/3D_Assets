# Verification
BAKE_OK / BUILD_OK / VERIFY_OK. bake_weave.py, build.py, verify.py, validate_images.py and JSON logs included.
- Independent BLEND reopen / GLB readback: 120/180 vertices, 236 tris, 2 materials, manifold coordinate-welded edges, no degenerate triangles or nonfinite values; dimensions .75×.45×.04m within 10µm, Zmin=0. 70 textured triangles with nonzero UV area. No fixture.
- Both original 1024×614 images packed into Blender; GLB baseColorTexture / normalTexture and embedded binary image pixel equality verified (max channel error zero). Normal maps only: geometry triangle count unchanged, no displacement. 
- 527 paired upward/downward rays per format (2,108 total) confirm bottom/top flat contact Z=0/.04, max height error 0.015µm. Texture top, closeup and fixture visually inspected.
- RGBA 900/960px; clear RGB where alpha=0; detail image intentionally crop. No gameplay, material sorting, physical trip resistance or Android FPS claim.
