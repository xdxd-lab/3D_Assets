# Verification
Blender 4.3.2 cloud CPU, independently reopened BLEND and imported GLB. BUILD_OK and VERIFY_OK; source scripts and readback.json included.
- Both formats: 3 meshes, 3 materials, 756 triangles (<900), finite vertices, no degenerate triangles, each mesh geometrically watertight (every coordinate-welded triangle edge count 2). No QA fixtures in either. Bounds exactly match 0.45×0.04×0.22 m within 10 µm.
- All 49 integer-frame poses per format: root translates only +Y, max 180 mm at frame 25, returns to 0 at 49; bounds maintained, nominal aperture clearance minimum 2.000 mm and proxy drawer rear clearance ≥64.5 mm. Rigid solid backs; no exposed open mesh.
- QA closed/open actual proxy cabinet and drawer show plausible fit. This is a dimensional and visual fixture, not real hardware/collision simulation or existing game fit. Blender build preview/front/back/open images inspected; alpha confirmed. A prior full-radius pull bevel yielded degenerate triangles and was replaced; 3-segment bevels keep final mesh under budget.
- Browser/Unity, collision dynamics, physical Android FPS not tested.
