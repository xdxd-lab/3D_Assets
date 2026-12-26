# 雪屋門前織紋踏墊 / Snowhut woven door mat
L2D-120-110 / Workspace #411 / Dot#3 v001.

Original glacier-blue woven mat with three sixfold snow crystal motifs, lavender/mint border and slate binding. Reference [whackamole_polarbear README](https://github.com/xdxd-lab/whackamole_polarbear/blob/e278e061631a4e6649858cec4d49be7704d32c92/README.md), snowy lake/aurora theme only; no protected artwork, texture, music or character extracted. Original team asset for public intake.

- XYZ .75×.45×.04 m, origin underside center Z=0, +Z up/+Y front; top Z=.04. Single closed mesh, 120 editable vertices / 180 GLB vertices, 236 triangles ≤600, 2 materials. No yarn modeled as geometry; normal details do not displace the mesh.
- Original procedural raster bake (bake_weave.py): 1024×614 RGB sRGB basecolor and tangent-space (+Y/OpenGL) normal PNG from alternating 6-pixel warp/weft analytic height (74–550µm), no external image inputs. Top UV planar, binding material solid. Source BLEND packed maps and GLB embedded maps; separate maps and generator included. Decoded GLB image pixels match separate PNGs exactly.
- 527 bottom/top paired samples per format, Z=0/.04 within .015µm. 900² RGBA preview/top/side and cropped weave detail, 960² door-threshold diagnostic. Fixture not in asset. Decorative floor mat; no separate collider required; if injected into 3D engine, configure cosmetic/non-colliding or explicit floor collision externally.
- Cloud Blender 4.3.2 CPU. No existing game asset overwritten and no game changes. Browser/Unity material shading, texture-compression performance and real Android testing not performed.
