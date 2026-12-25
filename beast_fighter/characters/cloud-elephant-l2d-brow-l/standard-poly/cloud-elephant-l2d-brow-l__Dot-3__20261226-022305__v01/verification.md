# 驗收
Blender 4.3.2 雲端 CPU。實際重新開啟 BLEND，另匯入 GLB，兩者單一眉網格、單一材質、128 三角面、三種姿態與 36 組配對權重混合，非零面積、有限座標。每組 1920 點（每格式 69,120 頭部射線樣本）測實際 #375 頭部前表面與眉間距，最小 1.226410 mm；依 #379 左眼 morphology 端點與 21 取樣，最小垂直眉眼間隔 32.207549 mm。兩格式讀回中性尺寸及 pivot 一致（見 readback.json）。三張實際頭與雙眼疊合 QA 圖和五張透明眉圖，RGBA 完整畫布、角落透明、半透 alpha、無亮白邊，透明 RGB 清零（alpha-check.json）。GLB 保留 Raised/Inward morph。未測 Cubism 匯入、實際 ArtMesh 動作、遊戲引擎與手機幀率。
