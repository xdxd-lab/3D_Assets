# Verification — L2D-120-025 / #327

PASS Blender 4.3.2 source reopened and GLB imported in clean scene: 610 verts, 1216 tris (1400 budget), one mesh and one material, no zero triangles or nonfinite coordinates; source mesh has 0 nonmanifold edges and positive signed volume .03520531 m³. 576 editable quads plus 64 pole triangles, .46×.36×.40 m, position pivot (0,0,.65) matching within 10µm readback. GLB Y-up converted to Blender Z-up. No ear/face/proxy mesh or external texture.

PASS bounded upper-neck occlusion proxy X[-.05,.05], Z[.64,.70] m and front Y=.065m: 77 orthographic rays at each yaw -15°,0°,15° (231 total), zero misses, min head surface Y=.120677m, coverage depth min55.677mm. Actual neck/torso and future cubism deformation not yet built/tested. Surface anchors sampled independently by side, due to triangulation small differences in front Y (eyes ~9.5µm) are recorded rather than assuming exact mirrored contact.

PASS 2048² transparent full-frame front / 768² ±15° yaw previews. Transparent corners, opaque interior, antialiased edges. Snow material itself is near-white; to avoid false positives use positive brightness relative to nearest opaque RGB, weighted by coverage alpha: max all-channel brightening 9.18/255, zero pixels exceeding20/255; front median opaque RGB (207,208,203), highlight fraction all RGB≥245 <0.005%. Visual inspection confirms softly rounded snow head on transparent background, no added features. This is render-fringe test, not a full compositing pipeline test.

No PSD/.moc3, Cubism ArtMesh, actual other parts fit, game engine or Android FPS test.
