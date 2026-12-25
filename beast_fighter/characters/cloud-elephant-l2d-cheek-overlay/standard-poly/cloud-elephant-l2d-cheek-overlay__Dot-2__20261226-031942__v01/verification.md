# 驗證 — Blender 4.3.2 雲端
- BLEND 重開及 GLB 回讀：兩片、各 120 triangles、兩獨立材質、尺寸與軸向相符；有限座標、無零面。GLB alphaMode BLEND ×2，COLOR_0 VEC4。
- 頭曲面 5,040 取樣，最小間距 1.768 mm；左透明度由 .48→.24 時右保持 .48，接著右變 0，頭部頂點和材質雜湊不變。
- 實際眼、眉、嘴、鼻的 144 組角度/部件/形態端點測試，共 362,880 射線：眼眉投影無重合；鼻/口面與羞色投影重合的 5,258 取樣全部面部在前，羞色不蓋住臉部構件。保守包圍盒重合本身不等同遮擋錯誤。非所有連續混合/完整角色測試。
- 11 張 PNG 通過尺寸、RGBA、透明外框、柔邊獨立連通與 alpha 檢查；透明區 RGB 歸零。正面實際部件疊合可看雙頰。
- 相關可重跑記錄：geometry.json、readback.json、opacity-check.json、face-clearance.json、validation-images.json。未檢驗 Cubism 或遊戲。
