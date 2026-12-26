# Verification
BUILD_OK and VERIFY_OK. build.py / verify.py / readback.json and preview-check.json.
- Independent BLEND/GLB readback: 140 triangles, 3 closed meshes/4 materials; finite / nondegenerate, coordinate-welded triangle edges count 2. Independent collision GLB: 60 triangles/5 closed boxes. 1.2×.6×.5 m exact within 10µm, floor Z=0, no visible or collision geometry in the 6m road envelope at chosen placement.
- Per format 3,969 support rays for square 200mm footprint over 9 offsets (neutral and ±10mm), floor Z=.210 m within .111µm; 252 transverse wall rays, min neutral 19.99996 mm, offset 9.99996 mm. Geometric fit only.
- 1,032 matched seam positions (2,064 end rays) per format within common block section; max longitudinal error .084µm. At ±3.65m road-side centers, minimum margin 49.999976mm. Visual QA fixture shows repeat and post fit.
- PNG alpha checked, zero-alpha RGB cleared, no crops; 900/960 pixel dimensions confirmed. No game, physics or physical performance test.
