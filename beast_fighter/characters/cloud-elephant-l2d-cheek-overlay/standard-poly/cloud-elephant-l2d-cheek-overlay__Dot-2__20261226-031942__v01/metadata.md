# 雲階小象｜雙頰羞色層 · Cloud Elephant L2D Cheek Pair
Workspace #386 / L2D-120-084 / Dot#2 / v01

原創同系列兩片獨立柔邊透明面，依 #375 實際頭部表面建立徑向漸層。沒有第三方模型或圖片，未聲稱第三方 IP 授權。獨立新版本，不改動頭部、其他素材或遊戲。

- 左右各 73 頂點、120 triangles，共 240/300；兩個獨立材質與 COLOR_0 RGBA，色票暖粉 #D7A9A3；中心 alpha .48、邊界 0。
- 每片正面寬 78、高 36 mm；因貼合曲面深度左 68.980、右 68.877 mm。米、+Z 上、+Y 前。左 X<0、右 X>0；GLB 標準 Y-up 轉換。
- L pivot (-.165,.133782,.742) m／(1294.336,627.508) px；R (+.165,.133796,.742) m／(753.664,627.508) px（2048 畫布左上原點）。
- 頭部之前、眼睛與口型分離；鼻幹擺動經過時遮住羞色自然。ArtMesh CE_Cheek_L/R；ParamCheekLOpacity、ParamCheekROpacity 0–1 各自控制；邊緣漸層可單獨調整。
- 正面相機 (0,3,.5) 看 (0,0,.5)，ortho 1.25；3 張 2048² RGBA 正面獨立/合併；±15° 768²；一致燈色。QA 圖使用實際頭身、眼耳嘴鼻，其他分件不包含在正式 BLEND/GLB/透明層。

## 固定相依
- 頭 #375 e688fbf1a9fd2db9505c8467702dd24b69605581dd9101a0fd0f553dce5c3d8f
- 軀幹 #376 f797397b6b60fba80e1bc05a3f85727fea93e400ebc1f61ad34b3e92676d569d
- 頸 #377 addd28ac935a28a0a97d57b6d383093f4018eb5087c3e76615062fc784651e27
- 左耳 #374 f46ba2bed49a2b2d51c9d5f7a70cf644ac114eeae3a496414df470b09945412d
- 右耳 #382 6fb3947a3b7f03718d82ca938396bb7162d411e3ee81341a5dfaad90814cf095
- 左眼 #379 7646b556309d67a20a988dd9dece5cd2d2c4f00157da62c5ca40c1b805f7cabb
- 右眼 #378 86beaeb1300a3ea596c6562f6f1433784e1863c8759813045dd8d5cdfe574cf2
- 左眉 #381 dd52d9186b062f12cc48047fa923df1a8586065a9d6b5f8c22b204ffc2c14acc
- 右眉 #380 f73ea0ec6e421847e1732ae8c94fee7339bef3f898c9bccf03187fc881047465
- 口型 #387 172ee0533486d2e7514ec7e872c94847d3510f561f51e02d61f5dd1a106eeedf
- 鼻幹 #383 2a42f48b3a0de789c7f9e1fe1bddfdbb7b3a7332ec4af234fbbfa9e2d5f7d554

重跑時依相依 GLB 另放入腳本目錄為 head/torso/neck/ear-l/ear-r/eye-l/eye-r/brow-l/brow-r/mouth/muzzle.glb；各自獨立原始檔，不重複提交。未實測 Cubism／引擎。
