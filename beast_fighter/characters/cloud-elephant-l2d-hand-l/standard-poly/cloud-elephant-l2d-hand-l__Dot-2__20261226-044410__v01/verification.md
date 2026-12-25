# 驗收
- Blender 4.3.2 .blend 重開及 GLB 匯入各一獨立 Mesh、720 triangles/800 budget、1 材質，頂點有限、無零面；GLB 含 Open morph 與 COLOR_0。中性／張開尺寸兩格式相符，腕 pivot 誤差 <0.001mm。
- 原模型 11 morph 權重，以實際 #389 左前臂雙方向格點判定，每組 ≥121 頂點位於前臂內；18 種肘腕雙旋轉/開合姿勢 ≥117 頂點仍搭接。
- 兩格式各693組三肩角 × 七肘角 × 三腕角 × 十一 morph 權重，使用共同腕部 12mm 半徑149個截面位置檢驗雙體深度交集。206,514 組截面比較全部有效，最低 54.507mm 深度搭接；腕 pivot 隨上臂/前臂移動誤差 <0.001mm。此為接合遮縫驗證，非完整角色所有姿態的碰撞判定。
- PNG 7張（兩張2048²獨立掌、兩張768²角度、三張1024² QA），RGBA、完整畫布、透明邊界與單一主要連通區；透明像素 RGB 歸零。詳細數據 geometry.json、readback.json、compound-poses.json、validation-images.json。
- 原創自製網格、未使用第三方素材/模型。未測 Cubism、運行中遊戲或整套骨架。
