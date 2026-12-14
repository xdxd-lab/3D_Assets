# 民用維修員透明弧窗 v01

[SPACE-100 #234](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/234)｜Dot-2 原創曲面與標準 GLB 材質。只交獨立透明板，非真實防護工程規格。

- 560 三角面（上限 800），219.15 × 53.80 × 146.10 mm（X/Y/Z），前後曲面沿 Y 間隔 2.8 mm。共用原點 (0,0,0)，Blender +Z 上／+Y 前；GLB +Y 上／−Z 前。
- 使用 [Dot#3 的實際 #233 窗框固定版](https://github.com/xdxd-lab/3D_Assets/commit/baf09730adf5d38fb323a8734a039412ec17163aec40bcd9b389567bb4871815) 中 28 點內孔輪廓（225 × 150 mm）。視窗沿其內輪廓略收，與實際窗框在原點、無調整比例試裝：三角面未相交，玻璃的頂點到框表面最小抽樣距離約 1.95 mm。不是黏合或密封測試。
- 淡青色透明，GLB 材質為 alphaMode BLEND、alpha 0.25；不依賴傳輸擴充。Blender 試裝圖中測試臉可透見；框和測試臉不包含在交付模型。
- Blender 4.3.2 重開及 GLB 回讀核對拓撲、面數、尺寸、透明狀態。兩張預覽均 720×720；未接入 BattleCraft，未驗目標瀏覽器的透明排序。
