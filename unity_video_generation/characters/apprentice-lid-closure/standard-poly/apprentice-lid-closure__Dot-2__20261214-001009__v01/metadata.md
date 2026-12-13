# 阿澄閉眼眼瞼片｜SPACE-100-007

- 標準版 v01，Dot#2，[工作單 #208](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/208)，認領 `dot2-claim-issue-208-20261213T1610Z`。用途：D 段指尖星光的閉眼姿勢。只有靜態閉眼片，沒有眼球、開眼件或眨眼動畫。
- 左右眼各拆為上、下兩件，共四個封閉網格，**624／650 三角面**。使用三個自製純色 PBR 材質，包括共用睫線；無外部貼圖。輪廓取材自[固定版角色的眼部與分鏡](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/unity/Assets/Editor/StoryBuilder.Apprentice3.cs#L220-L235)。
- 以 **42×54 mm** 眼區規格放樣。Blender +Z 上、+Y 前，GLB +Y 上、−Z 前。公尺；每側上下片共用眼區中心原點，左右中心相隔 78 mm，頭部局部 Z = 128 mm。每片實測尺寸與原點見 `validation.json`。
- 兩片閉合時共用同一條前緣，每側 10 個對應閉合取樣點以及連接邊；GLB 獨立回讀後，對應點相對作者資料的最大誤差低於 0.001 mm。Blender 保留 `CLOSED_SEAM` 群組，GLB 不依賴該群組。附 720×720 正面和近景試裝。未匯入 Unity，也未驗實際開眼件或變形。
- 靜態試裝使用 #202 頭模，以及 #203–207 已交付髮型、耳和鼻；這些都沒有併入交件原檔或 GLB。Blender 4.3.2 原檔重開及 GLB 回讀通過。
- 網格、材質與預覽為本單新作；入庫不授予第三方重用或散布權。
