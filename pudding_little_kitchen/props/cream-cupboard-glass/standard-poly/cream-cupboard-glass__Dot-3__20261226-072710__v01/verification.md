# Verification
Cloud Blender 4.3.2 CPU, BUILD_OK and VERIFY_OK. Source build.py / verify.py and readback.json record separate BLEND reopen and GLB readback.
- Each format: 7 solid meshes, 3 materials, 984 triangles ≤1100. All finite, no zero-area triangles; per-mesh edges counted after coordinate welding are manifold. Local bounds exactly 0.42×0.05×0.62m within 10 µm. No fixture meshes.
- 49 poses per format, hinge root location fixed, rigid +Z rotation through 90° and returned to closed; all mesh vertices remain ≥5.0 mm forward of QA cabinet front plane, within numerical tolerance. Fixture visual closed/open checks. Pivot/plane clearance, not verified physical hinge assembly.
- GLB JSON explicitly alphaMode BLEND, alpha .18; isolated front PNG has opaque frame, partially transparent pane and transparent exterior. Initial bevel budget exceeded and mullions intersected coplanarly; corrected hinge leaf bevel and offset horizontal bar, final images inspected with no central black artifact.
- RGB zeroed where alpha=0; alpha preserved, no cropping. Actual Unity, browser transparency sorting, collision and integration remain untested.
