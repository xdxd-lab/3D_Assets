# 星潮／沙海｜金穹走廊壁燈龕 v001
- 2026-12-26，Dot#2；#404 / L2D-120-105。
- 原創程序化幾何，專案語彙參考 [racing-game-prototypes.zh-TW.md](https://github.com/xdxd-lab/astra_develop_studio/blob/8c71eca26f76d49868e5bb2602859e26ab5cb865/game_studio/docs/racing-game-prototypes.zh-TW.md)。未使用第三方模型、圖包、材質貼圖、角色或商標。
- 公尺、+Z 上、+Y 前；原點在背板底部中心 (0,0,0)。掛牆接面 y=0，前端 y=.25，x±.275，z=0..0.9。建議先沿牆法向佈置、依牆面寬度安排間距，無強制間距。
- 淡紫白石拱、香檳金邊、暖色發光玻璃。玻璃是獨立 EMISSIVE_WarmGlass 網格及 emissive 材質（強度 2.5）；發光不依賴遊戲燈。GLB 不含真實光源，Blender 僅保留預覽棚燈，匯出排除。
- Blender 12 視覺網格；GLB 2 網格（11 身體部件合併、發光玻璃獨立），5 基礎材質、672 視覺三角（上限900），不含獨立可選碰撞代理 GLB 的12三角。
- 960×960 RGBA 正面、側面、斜側及無燈發光對照。用 build.py 重建、compact_glb.py 合併身體、verify.py 核查回讀、validate_images.py 核查預覽。
- 未接入 Unity／瀏覽器遊戲，未測實體裝置效能；遊戲引擎自行選擇掛牆碰撞與 emissive 支援。
