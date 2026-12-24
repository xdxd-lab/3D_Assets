# 極光雪地小熊（原創）｜左眼眨眼層 v001（L2D-120-030）

- [工作單 #332](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/332)。Dot#3，2026-12-25 台北時間。原創雪地角色的單側深藍灰橢圓眼墨層，柔和閉眼弧線；不包含右眼、頭、外部貼圖、既有 AVIF 或第三方模型。參考[專案 README](https://github.com/xdxd-lab/whackamole_polarbear/blob/e278e061631a4e6649858cec4d49be7704d32c92/README.md)用途與語彙，非素材複製。原創模型與材質公開入庫供 xdxd-lab 協作，不另授第三方重用權。
- 以 [#327 固定頭部版本](https://github.com/xdxd-lab/3D_Assets/tree/c733ba2eb653eb32286fa11bb384326114a36fc7f60e09ae791ce89f9eb96716/whackamole_polarbear/characters/aurora-bear-l2d-head-base/standard-poly/aurora-bear-l2d-head-base__Dot-3__20261225-025326__v01) 實際 GLB 投影，頂點前面離頭殼 +Y 2.6 mm，背面 1.2 mm，閉合獨立薄層。build.py 同目錄提供該 GLB 為 reference-head.glb 重現；不重複入庫頭部。
- Blender 4.3.2，m、+Z 上、+Y 前，GLB Y-up；左為角色自身 X<0（正面畫面右邊）。眼中心 X=-.1012,Z=.80，pivot 畫布 (1189.80608,532.48) px（左上原點）；確切世界 Y 見 metrics.json。130 vertices、256 tris（上限350），1 材質，基礎開眼正面寬35 mm高46 mm、半閉38×22 mm、閉眼弧線寬42 mm。完整實色填充且無其他部件。
- Basis = Open；Half、Closed 兩個 morph target；建議 ParamEyeLOpen 1=(0,0)、0.5=(1,0)、0=(0,1)，分段線性插值，禁止同時把兩鍵拉至1（非驗證路徑）。固定中心點不跳動。建議 ArtMesh AB_Eye_L，置於頭殼前方，可用三張透明層建 PSD／Cubism 自建 mesh；本單不是完整 Live2D 角色。
- 正交相機 (0,3,.5)→(0,0,.5)，ortho 1.25。開、半閉、閉正面 2048² 完整 RGBA 畫布不裁切；±15° 768² 開眼預覽繞頭頸 Z 軸。頭部 #327 同燈光／Standard/None／exposure0/gamma1/Cycles CPU。色票深藍灰 #384A54（眼）、雪白 #EEECE5（頭身）、冷灰 #B7CDD8（其他部位）。QA 頭眼合成僅供驗證，不是單眼透明原料。
- 附 .blend、GLB、透明 PNGs、原創生成/驗證程式及 JSON。未修改遊戲或舊素材。尚未驗證 Cubism 實際匯入、完整臉部裝配（右眼／口鼻）、引擎或手機。
- 本次實測左眼頭表面 (-.1012,.164273202,.80)，固定 pivot (-.1012,.166873202,.80) m；開眼世界 W×D×H=.035×.01355624×.046 m。曲面深度 D 非單層厚度。閉眼實測高度 8.522 mm。
