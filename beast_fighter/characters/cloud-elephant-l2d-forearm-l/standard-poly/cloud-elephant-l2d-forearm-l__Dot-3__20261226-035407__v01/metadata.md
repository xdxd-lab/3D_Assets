# 雲階小象｜左前臂 · Cloud Elephant Left Forearm
Workspace #389 / L2D-120-087 / Dot#3 / v01

原創柔軟圓弧前臂，使用本批自行建構的環形網格方式，依小象肘腕錨點調整造型與霧藍 #91ACBF，roughness .86。非既有遊戲圖包或外部模型；專案語彙參考 beast_fighter README f8ece18d9e2deff994c58bfe020303ce2253d3f4。可公開於工作區；不主張第三方 IP 授權。

- 362 頂點、336 四角面及 48 三角面，720 tris（預算800）；單材質；尺寸 104.040×88.000×199.539 mm。
- 米、+Z 上、+Y 前、左 X<0。肘 pivot (-.245,0,.40)，腕 (-.26,0,.27)，軸距 130.863 mm，隱藏端肘38 mm、腕32 mm。畫布肘 (1425.408,1187.84) px，腕 (1449.984,1400.832) px。
- BLEND 1/10/20/30 幀 = 0/+30/-30/0° Y 軸示意；GLB 靜態中性以 pivot 自行旋轉。正交相機、共同燈光 2048 RGBA 三姿態，±15° 768 預覽。獨立素材無代理、軀幹或上臂。
- 2.5D 建議 ArtMesh CE_Forearm_L，ParamElbowL，前臂在上臂遮擋前，腕部在手掌後，留 hidden fill。未做骨架或 Cubism 模型。
- QA 實際 #385 左上臂固定 SHA 3ccbf857416f36f72ea989ed14852922032ddaeac4c983ba8bf403249fd85bfb，cloud-elephant-upper-arm-l.glb；#376 軀幹固定 f797397b6b60fba80e1bc05a3f85727fea93e400ebc1f61ad34b3e92676d569d，cloud-elephant-torso.glb，置於腳本旁重建組合 QA。手掌尚未交件，使用腕部球形代理。
