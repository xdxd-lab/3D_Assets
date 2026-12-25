# 驗收
- 雲端 Blender 4.3.2，BUILD_OK / VERIFY_OK；BLEND 重開與 GLB 回讀，單網格、362 頂點、720 tris、1 材質，尺寸及 pivot 一致、無 NaN/退化面/開邊。
- 實際 #350 軀幹＋膝代理；Y 軸 -30°至+30° 每2° 共31姿態，每介面49射線，BLEND/GLB 各1519射線/介面。最小髖軸向重疊75.648 mm、膝代理70.389 mm，均大於25 mm。未驗實際小腿。
- 三張 2048²、兩張 768² RGBA，四角透明、透明 RGB 清零、不裁切。邊緣亮度提升 p99 最高6.8/255，無須修正；三張 QA 對照。
- 原始驗證 readback.json、alpha-check.json；未整合遊戲或 Cubism。
