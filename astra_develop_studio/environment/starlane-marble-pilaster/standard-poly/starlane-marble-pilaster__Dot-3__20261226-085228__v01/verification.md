# Verification
BUILD_OK / VERIFY_OK in Blender 4.3.2 cloud computer. build.py, verify.py, readback.json and preview-check.json.
- Independent BLEND reopen and visible GLB import: exact dimensions .8×.8×4 m within 10 µm; Zmin 0; 5 visual meshes/864 tris/4 materials, no non-finite vertices, no zero-area triangles, per-piece closed topology using coordinate-welded edge counts. 442/1424 vertices. Separate collision GLB 1 mesh/12 tris, identical bounds.
- 1,521 top and base matched locations per format (39×39 at 20mm intervals inside shared chamfer-safe footprint), 9,126 total vertical rays including collision proxy, exact Z=0/4 hits; 4m horizontal centers have ≥3.2 m nominal interval between envelopes. No actual assembled arch load or game collision.
- All visual previews inspected. Fixed 900² or 960² RGBA; clear RGB outside alpha, alpha bounding boxes recorded. Actual wall in QA fixture is not part of source/export.
