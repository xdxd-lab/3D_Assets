# 驗證
- Blender 4.3.2 重開與 GLB 回讀：648 tris、1 材質、COLOR_0、尺寸一致，無 NaN、零面，GLB 單一網格，踝坐標一致，底部 Z=0。
- 24 種中性足掌水平旋轉（0–345°，15°步進）：每姿勢足底最低點0、19 共平面接觸頂點。26 組踝 X/Y ±30° 驗實際 #346 小腿：兩條獨立射線一致，至少83個足掌頂點位於小腿封閉體積內；18 組父膝×子踝轉動亦至少83個，踝錨誤差0m。屈膝/踝的擺動案例未假定保持接地；要固定足端需另做地面約束/IK。
- 正式透明層僅後爪；QA 中性與±30° 顯示實際小腿接合。PNG 全畫布與透明邊緣、alpha 和連通分量驗證見 validation-images.json；數值記錄見 validation-geometry.json、validation-ground-chain.json、validation-model.json。
- 本次未整合完整角色、Cubism ArtMesh、IK 或遊戲；無修改既有素材／遊戲。
