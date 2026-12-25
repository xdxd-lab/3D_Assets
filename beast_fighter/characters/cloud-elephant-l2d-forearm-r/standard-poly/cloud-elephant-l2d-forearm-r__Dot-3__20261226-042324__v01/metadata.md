# 雲階小象｜右前臂 · Cloud Elephant Right Forearm
Workspace #392 / L2D-120-088 / Dot#3 / v01

原創柔軟圓弧右前臂，從本批自己原創 #389 左前臂的幾何構造嚴格鏡射，重建右側錨點；霧藍 #91ACBF，roughness .86。非第三方或既有遊戲圖包模型。專案語彙參考 beast_fighter README f8ece18d9e2deff994c58bfe020303ce2253d3f4；公開工作區用途，不主張第三方 IP 授權。

- 362v、336 四角面及 48 三角面，720 tris（預算 800），單材質。中性尺寸 104.040×88.000×199.539 mm。
- 米、+Z 上、+Y 前、右 X>0。肘 pivot (.245,0,.40)，腕 (.26,0,.27)，軸距 130.863 mm，隱藏端38/32 mm。畫布肘 (622.592,1187.84)，腕 (598.016,1400.832) px。
- BLEND 1/10/20/30 幀=0/+30/-30/0° Y 軸示意；GLB 中性可獨立繞 pivot 旋轉。2048 RGBA 完整畫布三姿態與 ±15° 768 預覽，統一相機 (0,3,.5) 看 (0,0,.5), ortho1.25 及光色。不含代理或組合模型。
- 建議 ArtMesh CE_Forearm_R / ParamElbowR，前臂在上臂前，手掌覆蓋腕部，保留 hidden fill。
- 重建 QA 參照固定 3D_Assets 快照 d3bae7687d6dd34779430ad5eaf8ce7ad2431227c073d407fc5954a4416f037c：#389 cloud-elephant-forearm-l.glb（鏡射檢查），#384 cloud-elephant-upper-arm-r.glb（Dot#2），#376 cloud-elephant-torso.glb（組合預覽）。置於腳本目錄，未重複提交。實際手掌尚未交件，使用腕代理。
