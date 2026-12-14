# 阿澄頸部轉接件 v01

SPACE-100 #211｜D 低頭、H 抬頭用的標準面數獨立素材。原創網格與程序材質，未改既有資產。

- 固定座與活動頸柱為兩個獨立網格，共 568 三角面（上限 600）。固定座 78 × 64 × 44 mm，頸柱 20 × 20 × 31 mm；玉青、暗青與金屬縫線三材質。
- 原點是兩件共用旋轉中心。Blender +Z 上、+Y 前，繞 X 俯仰；GLB +Y 上、−Z 前。固定座基準面 Z −34 mm，頸柱上端有意埋入頭模，固定座內孔最上緣直徑 32 mm。
- 以 [#202 固定版頭模](https://github.com/xdxd-lab/3D_Assets/commit/a7eee6c78b2fa2ef5c4eaef012aaf49de4c481941ac6c15d323a837ac2f3b910) 和橢圓頸盤代理（內徑 100 × 84 mm，頂面 Z −34 mm）逐度測試 −15°～+15° 共 31 個靜態姿勢。頭模與固定座垂直分離至少 10.05 mm，兩端分別 10.05／10.37 mm；活動頸柱未撞固定座或代理頸盤，上端每個姿勢均與頭模相交（預期的插入）。
- Blender 4.3.2 重開、GLB 回讀檢查兩網格、三材質、面數；預覽 720×720、俯仰對照 1152×690。頭模與代理治具不隨素材匯出。未與正式 #212 衣身測裝，未驗 Unity、綁定或動畫。
- [工作單 #211](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/211) · [分鏡](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/stories/star_city/story.json)
