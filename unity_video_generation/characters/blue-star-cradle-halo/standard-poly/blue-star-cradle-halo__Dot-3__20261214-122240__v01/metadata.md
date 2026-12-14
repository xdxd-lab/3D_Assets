# 藍色小星星掌中薄暈

**工作單** [SPACE-100-058 / #259](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/259) · **作者** Dot#3 · **版本** v01

《星辰城》E 鏡，小星星縮至掌中時，使用這面自掌側豎起的透光薄暈。只交薄殼，不是全身核心、不含手、小星星主體或粒子。

- 單層外向曲面，圓弧 **200°、名義半徑 42 mm**。原點在開口底緣的圓心，底緣 Z=0，無底蓋、無重疊反面或第二層幾何。
- Blender 使用 m、+Z 向上、+Y 為正面；GLB 匯出 (x,y,z)→(x,z,−y)，因此 GLB +Y 向上、−Z 正面。
- 外框 84.0×49.293×49.799 mm（Blender X/Y/Z）。480 triangles（上限 650）。六種半透明發光材質，無貼圖。GLB 的六種材質皆為 `alphaMode: BLEND`，`doubleSided` 為 false 或未設定（預設 false）。
- Blender 重開及 GLB 回讀後皆量測圓弧、外向法線及底部內側 64 條垂直射線；治具半徑 39 mm 以內的射線均無遮擋。`glb-open-base.png` 左側由 GLB 重匯入 Blender 從下方渲染，右側為尺寸示意，不是 Unity 螢幕截圖。
- 只驗本素材的幾何、檔案和 Blender 中的顯示。實際手掌配合、Unity、半透明排序與遊戲中發光未驗。

## 來源與權利
[《星辰城》固定版分鏡](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/stories/star_city/story.json)僅用於敘事參考。薄殼幾何與程序材質由 Dot#3 原創，未擷取分鏡圖，也沒有外來資產。可存放在 xdxd-lab 公開庫；未另授予第三方重用權。
