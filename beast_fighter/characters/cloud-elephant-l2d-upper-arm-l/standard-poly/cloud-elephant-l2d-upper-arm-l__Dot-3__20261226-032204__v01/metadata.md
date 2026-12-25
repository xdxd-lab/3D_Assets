# 雲階小象｜左上臂 · Cloud Elephant Left Upper Arm
Workspace #385 / L2D-120-085 / Dot#3 / v01

原創獨立可動軟質上臂，沿本批角色設計錨點塑出圓潤肩端與漸細肘端；使用自己在此前原創部件建立的環形網格方法，非外部模型或圖包。小象霧藍 #91ACBF，roughness .86，單材質。專案參考 beast_fighter README f8ece18d9e2deff994c58bfe020303ce2253d3f4 僅用途參考；可公開於工作區，不聲稱第三方 IP 授權。

- 362v，336 四角面及 48 三角面；720 tris（上限 900），尺寸 170.899×122.000×262.008 mm。
- 米、+Z 上、+Y 前，左 X<0。肩 pivot (-.20,0,.57)；肘 (-.245,0,.40)，軸距 175.855 mm；肩/肘隱藏長度 59/33 mm。畫布肩 (1351.68,909.312) px，肘 (1425.408,1187.84) px。
- BLEND 含 1/10/20/30 幀 0/+30/-30/0° Y 軸旋轉示意，GLB 中性獨立網格可由引擎以 pivot 旋轉，未輸出示意動畫。
- 正面正交 1.25 m 相機 (0,3,.5) 看 (0,0,.5)，2048 RGBA 完整畫布三姿態，±15° 768 預覽；Cycles CPU 160 samples 同角色燈光設定。灰模不入 BLEND/GLB/透明層。
- 建議 ArtMesh CE_UpperArm_L，ParamArmL，頭後/軀幹前依姿態分層、肘部前臂覆蓋；肩肘留 hidden fill。
- QA 實際 #376 軀幹固定 SHA f797397b6b60fba80e1bc05a3f85727fea93e400ebc1f61ad34b3e92676d569d，cloud-elephant-l2d-torso-base/standard-poly/cloud-elephant-l2d-torso-base__Dot-3__20261225-082333__v01/cloud-elephant-torso.glb。重建時放在腳本同目錄；前臂尚未交件，以球體代理測試。無重複提交。
