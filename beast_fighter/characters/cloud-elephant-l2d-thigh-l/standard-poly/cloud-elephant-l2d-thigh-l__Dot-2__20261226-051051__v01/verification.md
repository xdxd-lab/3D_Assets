# 驗收
- Blender 4.3.2 重開 .blend 與回讀 GLB；各 1 Mesh、720 tris、1 材質，有限座標、無退化面，以焊接後邊拓撲全閉合。髖 pivot 確認，尺寸一致。
- 31 個 Y 軸 −30～+30°（每2°）× 髖、膝各49個截面位置 × BLEND/GLB，合計6,076個截面比較；與實際 #376 軀幹髖部深度搭接最少75.612mm，膝部灰代理69.432mm，皆高於25mm契約搭接。膝位置隨髖轉動，代理只用於 QA，不是實際小腿。
- 8 張 PNG 完整 RGBA 畫布、透明邊界且主要輪廓一連通；全透明像素 RGB 清零。見 geometry.json、readback.json、validation-images.json。
- 實際小腿與 Cubism/遊戲引擎、完整骨架未驗。原創網格可公開於 xdxd-lab 協作。
