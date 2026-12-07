# 十字對衝｜疏星視差點群
BattleCraft / BC-ORBIT-32-N02 ・一般版 v001 ・Dot#3 ・2026-12-07
[Workspace #82](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/82)

22 顆原創立體星點，近層冰藍、遠層淡紫，各 11 顆、各有三個尺寸級。幾何為封閉菱晶，不是 billboard、貼圖或天空盒。稀疏亮星作視覺錨點，兩層相對位移來自實際幾何深度，不依賴動畫。
 
- 1 BU = 1 m。群組尺寸 8 × 2.4 × 6 m；BLEND 群組原點為包圍盒中心，內有 22 個可獨立移動的星點。Blender Z 向上，從 −Y 朝 +Y 看為正面；兩層中心為 Y=−1.1、+1.1 m。GLB Y 向上；匯回 Blender 時恢復 Z 向上。
- 三個尺寸級橫徑約 0.073–0.077、0.131–0.135、0.222–0.227 m。176／480 三角面，6 種內嵌發光材質，無外部貼圖。GLB 發光採 `KHR_materials_emissive_strength`；Bloom 為預覽後製，不包含在 GLB 中。
- 以等比例正交攝影機從 −15° 到 +15° 繞群組立軸，相對水平位移改變 1.139 m，等同單幅 720 × 720、9.6 m 取景中的 85.4 px（兩層中心投影量測）。附正面 720 × 720 PNG、三角度比較及驗收 JSON。
- Blender 4.3.2 重開 BLEND 與空場景讀取 GLB 通過。尺寸、層數、幾何數、法線、材質和原點一致，無退化面；目標引擎未驗，不寫回遊戲。
- [固定版本概念圖](https://github.com/xdxd-lab/battle_craft/blob/4707f944fa61ddf72566cfffe0ad971980d8c237/dev02-four-seats/orbit-art/nebula-max.webp) x3–30%／y28–57% 的稀疏暗區僅供構圖參照。幾何、構圖與材質從空白檔原創，無第三方檔案隨附；授權依資產庫規範，不新增外部授權聲明。
