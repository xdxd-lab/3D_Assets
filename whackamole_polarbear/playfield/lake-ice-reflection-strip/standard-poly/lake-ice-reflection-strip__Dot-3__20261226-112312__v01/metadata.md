# 薄冰反射帶 | Lake ice reflection strip
- 工作單 #415 / L2D-120-114；Dot#3；2026-12-26。
- 2.000 × 0.350 m 裝飾性薄冰反光層，低對比冰藍／淡紫波紋。單一平面 2 triangles、1 alpha BLEND 材質，原創程序生成 1024×256 RGBA 紋理；BLEND packed、GLB embedded，另外附 PNG 紋理。
- 原點為左端中線 (0,0,0)，+X 向右拼接，+Z up / +Y front；平面 Z=+0.003 m，避免與平坦冰面重合。以 2 m 間距沿 +X 重複，紋理首尾像素全相同，兩側（Y）漸透明。端部用其他淡出層/遮罩結束若不連續鋪設。GLB 遵循 glTF Y-up 轉換。
- 紋理 alpha 0–51/255，平均 11.145/255。此為假反射提示，不是即時鏡像或物理水面。無碰撞、無動態反射依賴。遊戲引擎 alpha blend 排序/冰面 offset 可依實際場景調整。
- 預覽 preview.png 為原件 840×840 RGBA；qa-two-tiles-top.png / qa-two-tiles-angle.png 為雙段接縫示意（冰面測試代理不在交付 BLEND/GLB 中）。bake_reflection.py、build.py、verify.py 供重建。
- 原創材質、模型及紋理；用途參考 [雪地敲敲樂 README](https://github.com/xdxd-lab/whackamole_polarbear/blob/e278e061631a4e6649858cec4d49be7704d32c92/README.md)，未擷取現有圖包、第三方模型或音樂。本件供使用者指定的公開 3D_Assets 累積用途，不主張第三方 IP 授權。
- Blender 4.3.2 CPU；未實測遊戲或手機渲染/FPS，不修改正式遊戲。
