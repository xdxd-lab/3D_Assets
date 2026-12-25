# 雲階小象｜右眉情緒層 · Cloud Elephant L2D Right Brow
Workspace #380 / L2D-120-081 / Dot#2 / v01

依同系列已入庫左眉 #381 的原創幾何精確鏡像（反轉 X 與三角繞序），保持左右獨立且比照實際頭眼曲面。未擷取第三方素材，僅沿用工作區自製零件；不聲稱第三方 IP 已授權。新版本目錄獨立，不覆寫任何素材。

- 66 頂點、128 triangles（≤260），1 材質 #39485C；中性尺寸 46.000 × 18.264 × 8.563 mm。
- 米、+Z 上、+Y 前，角色右側 X>0；GLB 標準 Y-up 轉換。
- Pivot Blender XYZ (+.105600, .157362, .861000) m；2048 畫布 (850.985,432.538) px，左上原點。
- 兩個獨立 shape keys Raised / Inward，Basis 為中性。左眉不因右眉權重而移動；閉合背面保留填面。
- 正式透明正面 2048²，正交相機 (0,3,.5) 看 (0,0,.5)，ortho 1.25；±15°預覽 768²。Cycles CPU 64/24 samples；燈光色彩與左眉相同；頭及眼僅在 QA 圖中，沒有匯入獨立 GLB/BLEND/透明分件。
- 建議 Live2D ArtMesh CE_Brow_R；ParamBrowRY / ParamBrowRForm；頭前、眼部獨立，未實際匯入 Cubism。PNG 為分件原料、非完成角色。

## 來源（固定版本）
- 左眉 #381: dd52d9186b062f12cc48047fa923df1a8586065a9d6b5f8c22b204ffc2c14acc
- 頭 #375: e688fbf1a9fd2db9505c8467702dd24b69605581dd9101a0fd0f553dce5c3d8f
- 左眼 #379: 7646b556309d67a20a988dd9dece5cd2d2c4f00157da62c5ca40c1b805f7cabb
- 右眼 #378: 86beaeb1300a3ea596c6562f6f1433784e1863c8759813045dd8d5cdfe574cf2

重跑腳本時將對應 GLB 另放為 brow-l.glb、head.glb、eye-l.glb、eye-r.glb，從腳本目錄執行並提供 delivery/ 輸出目錄；這些參考檔不重複入庫。兩個正式母檔可直接開啟。
