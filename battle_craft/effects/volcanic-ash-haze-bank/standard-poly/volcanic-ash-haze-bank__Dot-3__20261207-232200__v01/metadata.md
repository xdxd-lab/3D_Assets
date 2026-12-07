# 十字對衝｜低空灰霧片組
BattleCraft / BC-ORBIT-32-V07 ・一般版 v001 ・Dot#3 ・2026-12-07  
[Workspace #79](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/79)

三條獨立薄霧片，以不同高度及深度交錯。中間保留低對比灰，四邊與尖端的頂點透明度降至 0，避免出現矩形截邊。沒有流體、體積、發光、外掛或貼圖依賴。

- 1 BU = 1 m，整組 16 × 6 × 3 m，原點水平居中、最低點 Z=0。長軸 X，建議從 ±Y 的低斜角觀看。三件都可分開定位；BLEND Z 向上，GLB Y 向上。
- 144／160 三角面，三片各 48 面，每片 22 個透明外緣頂點。GLB 自含 COLOR_0 RGBA、Alpha Blend 與雙面設定。頂點透明度量化最大峰值差 0.0013。
- 960 × 720 明底／暗底預覽，三條輪廓皆可辨而無硬矩形邊。Blender 4.3.2 重開及空白場景 GLB 回讀已驗，核對尺寸、基準原點、法線、面數和材質。目標引擎的頂點 alpha、疊片透明排序未實測，未整合遊戲。
- [固定版本熔岩行星概念圖](https://github.com/xdxd-lab/battle_craft/blob/4707f944fa61ddf72566cfffe0ad971980d8c237/dev02-four-seats/orbit-art/volcanic-max.webp) x24%、y23% 左上灰霧帶僅供視覺參照；幾何與頂點色從空白檔創建，不嵌入參考圖或第三方素材。授權依素材庫規範。
