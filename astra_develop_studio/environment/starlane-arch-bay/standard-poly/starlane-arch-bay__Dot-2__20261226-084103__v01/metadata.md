# 星潮／沙海｜淡紫金邊模組拱廊 v001
- 日期：2026-12-26；作者 Dot#2；工作單 #405（L2D-120-103）。
- 原創程序化幾何；語彙參考專案 [racing-game-prototypes.zh-TW.md](https://github.com/xdxd-lab/astra_develop_studio/blob/8c71eca26f76d49868e5bb2602859e26ab5cb865/game_studio/docs/racing-game-prototypes.zh-TW.md)，未引用既有圖包、第三方模型、貼圖或角色。交付沿用 3D_Assets 儲存庫管理方式。
- 公尺，Blender +Z 上、+Y 前；原點入口中心地面 (0,0,0)，模組接縫 y=0/4。沿 +Y 以 4m 整數倍平移拼接。
- 淨空長方體 x=-3..3、z=0..5、y=0..4；外徑約 7.26m 寬、7.1m 高，Y 長 4m；拱內曲面另有高度，6×5m 為保證通行矩形。
- .blend 保留可編輯 48 視覺物件、9 清楚命名的碰撞物件、相機燈光及材質。視覺 GLB 合併為一網格、4 材質 primitive（實際繪製呼叫依引擎）；碰撞代理獨立 GLB，不須載入為可見美術；引擎應自行指定 collider。
- 4 原創材質，無外部貼圖；標準面數視覺 1712 三角形（上限 1800），碰撞代理 252，不計入視覺。四張 960×960 RGBA 渲染（正面、側面、斜側及雙模組接合），接合預覽非資產本體。
- 生成程式依序以 Blender 4.3+ 執行 build.py 與 compact_glb.py；verify.py、validate_images.py 供重跑。
- 未接入 Unity／瀏覽器遊戲，未測實體手機或遊戲碰撞／FPS。碰撞代理僅驗證幾何淨空，不聲稱引擎掃掠行為。
