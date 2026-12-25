# #360 驗收

- Blender 重開與 GLB 回讀 2 meshes、各 120 tris、非零面與有限座標、2 個獨立材質。GLB COLOR_0 VEC4，alphaMode BLEND，alpha 0 到 .48。
- 每片 2,520 頭面射線，左最小 .892 mm，右最小 1.010 mm；薄層貼面而非凸起腮幫。
- 42 個保守投影包圍盒（兩頰 × 七個實際五官 mesh × 3 視角）；包含所有組合形狀鍵端點包圍範圍，均無重疊，最小投影分離 15.5 mm。頭面、眼圈和真實 Cubism 變形不可混同。
- 左透明度由 .48 降至 .24，右未變；右改零時頭 mesh/material 雜湊相同。11 張 RGBA（含 6 QA），透明邊界及無白邊、左右分開的連通區通過；正面與左右 15° 實體對照已目檢。未加入眼周色塊。
- 詳見 geometry.json、readback.json、opacity-check.json、face-clearance.json、validation-images.json。未測 Cubism 與遊戲。
