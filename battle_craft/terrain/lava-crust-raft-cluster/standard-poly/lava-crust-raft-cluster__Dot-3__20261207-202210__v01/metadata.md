# 十字對衝｜玄武熔殼浮板組
BattleCraft / BC-ORBIT-32-V08 ・一般版 v001 ・Dot#3 ・2026-12-07
[Workspace #80](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/80)

五塊可重排的熔殼：紫灰冷殼下沿保留銅紅與橘金半融切面，正視及斜視均能分辨上下。不同輪廓和厚度可獨立放入現有熔岩地形，沒有共用底板、熔岩河床、流動或特效邏輯。
 
- 1 BU = 1 m，群組尺寸 5 × 4 × 0.55 m；群組水平包圍盒中心在原點，單片原點各在其底部 Z=0。Blender Z 向上、−Y 為預覽正面；GLB Y 向上。可分別移動、旋轉或略沉入展示場景的液面，避免把下緣完全遮住。
- 588／750 三角面，7 種內嵌材質。每片橘色自發光集中於其下方 ≤46.1% 高度，俯視預設排布的最窄片間距保守下限約 0.180 m。GLB 發光採 `KHR_materials_emissive_strength`；背景及光暈只用於 PNG 預覽。
- Blender 4.3.2 重開 BLEND、GLB 空景回讀通過；五片為獨立閉合網格，核對尺寸、原點、材質、法線和自含依賴，無退化面。附正面與斜視 PNG、實測 JSON。目標引擎未驗，未整合遊戲。
- [固定版本概念圖](https://github.com/xdxd-lab/battle_craft/blob/4707f944fa61ddf72566cfffe0ad971980d8c237/dev02-four-seats/orbit-art/volcanic-max.webp) x≈75%、y≈82% 的亮縫與暗塊只作構圖參照。模型與材質從空白檔原創，不擷取或附帶來源或第三方檔案；依素材庫授權規範。
