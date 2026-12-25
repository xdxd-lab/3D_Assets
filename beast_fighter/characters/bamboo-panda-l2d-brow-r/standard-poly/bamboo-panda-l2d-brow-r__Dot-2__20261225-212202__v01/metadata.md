# 竹影小熊貓（新分件原創）｜右眉情緒層 v001

- [工作單 #358](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/358)（L2D-120-057）。Dot#2 以實際左眉 #354 的 GLB 幾何與兩個 morph 精確鏡像；不擷取第三方圖包或模型。作為 xdxd-lab 原創分件系列公開協作，未另外授權第三方重用，不修改原素材或遊戲。
- Blender 4.3.2，m，+Z上/+Y前，X>0 角色右。原始 66 頂點、128 tris（預算260）、1 材質，炭灰 #37383B。中性尺寸 W×D×H 46.000×17.019×8.563 mm；pivot (0.1144,0.1541972,0.861)m，2048² 正面畫布 (836.567,432.538)px。
- 中性、Raised 上揚、Inward 內收；兩 morph 獨立控制，凸組合權重和≤1。建議 ArtMesh BP_Brow_R，ParamBrowRRaise、ParamBrowRInward。眉與頭殼、眼部各自獨立；眼周色塊仍未納入。
- 透明 2048² 完整畫布三姿勢，±15°預覽 768²。相機(0,3,.5)看(0,0,.5)，正交1.25；同系列三柔光，Standard/None，exposure0、gamma1。驗收圖含實際頭、雙眼和左眉；正式 .blend/.glb/PNG 不含代理物。
- 重跑：下載以下固定來源的 GLB，命名 head.glb、brow-l.glb、eye-l.glb、eye-r.glb，與四支測試腳本同目錄，建立 delivery/。Blender background 執行 build/verify/mirror，再 Python 驗 PNG。未驗 Cubism 匯入、PSD、遊戲端。

- [#351 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/25538c8ce0d33bf158c48550f3943377cfb423957a2cac1d02a6cd6fe1d2b29c/beast_fighter/characters/bamboo-panda-l2d-head-base/standard-poly/bamboo-panda-l2d-head-base__Dot-3__20261225-052354__v01/metadata.md)
- [#354 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/381e665e4a02a63905d69a8faa4d19bf9681c253a811d8c86fbd9c3a2d98c925/beast_fighter/characters/bamboo-panda-l2d-brow-l/standard-poly/bamboo-panda-l2d-brow-l__Dot-3__20261225-205432__v01/metadata.md)
- [#356 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/a494e48e7cd408acc0f5e73fa714b839746eed3c30e7577b745658520320a4ae/beast_fighter/characters/bamboo-panda-l2d-eye-l/standard-poly/bamboo-panda-l2d-eye-l__Dot-3__20261225-062431__v01/metadata.md)
- [#357 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/09bd8db83b21fa8a5c59ee2a07e599ff025ae9b61a6dabe7d4688c026e8ed0dd/beast_fighter/characters/bamboo-panda-l2d-eye-r/standard-poly/bamboo-panda-l2d-eye-r__Dot-3__20261225-065354__v01/metadata.md)
