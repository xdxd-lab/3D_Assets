# 藍色小星星飄動尾絲

**工作單** [SPACE-100-059 / #260](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/260) · **作者** Dot#3 · **版本** v01

《星辰城》G 鏡，作為小星星飛過岩壁時拉動視線的細尾。這是角色後端一條獨立的連續漸細光帶，不是背景雲絲、粒子系統或角色全身。原點位於首端接面中心；首端沿切線正向延伸，實際接到星身時可另外調整姿態。

- **總弧長 180 mm**，以 25 個截面中心加 1 個尾尖連成的中心折線計算，首尾直線距離為 138.948 mm。首端最大截面寬 17.4 mm，逐站縮到收尖。 `centerline.csv` 保存 GLB 回讀後的累積距離、座標與截面寬。
- Blender 使用 m，+Z 向上，+Y 為正面；glTF 座標為 (x,y,z)→(x,z,−y)。原點保留於 GLB。外框 141.263×26.094×44.494 mm（Blender X/Y/Z）。單一封閉網格 498 三角面（暫定上限 650），一種原生材質、頂點色漸層保留為 GLB `COLOR_0`，不依賴外部貼圖。
- `preview.png`：704×704 斜視。 `wisp-length-proof.png`：正交輪廓與 GLB 截面寬對照。Blender 重開與 GLB 回讀皆驗證幾何、尺寸、接點與連續縮細；未測實際星體接合、Unity、動畫或引擎特效。

## 來源與權利
[《星辰城》固定版分鏡](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/stories/star_city/story.json)僅作敘事參考。網格與頂點色由 Dot#3 原創，未擷取分鏡圖或引用第三方素材。可存放在 xdxd-lab 公開庫，未另授予第三方重用權。
