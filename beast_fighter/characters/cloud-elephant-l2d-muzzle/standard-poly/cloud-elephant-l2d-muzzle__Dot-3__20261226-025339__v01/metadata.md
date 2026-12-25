# 雲階小象｜口鼻動態底層 · Cloud Elephant flexible trunk
Workspace #383 · L2D-120-082 · Dot#3 · v01

原創分件，從本批小象實際頭、眼和嘴型曲面重新設計；不擷取第三方模型、貼圖或既有遊戲幾何。鼻根埋入頭、鼻幹從正面向角色右側微彎垂下，讓中心嘴型可獨立演出；鼻尖暖粉環及內凹色，無嘴線。口部底層獨立，薄面沿實際頭部三角面裁切，背側填充。參考 beast_fighter README f8ece18d9e2deff994c58bfe020303ce2253d3f4 僅作角色用途。原創輸出可用於工作區公開素材，不主張第三方 IP 授權。

- BLEND 兩網格 382 頂點、756 三角面（口基 276、象鼻 480），低於 850；4 材質：口基 #A8BFCC，鼻幹 #91ACBF，鼻尖 #D7A9A3，凹面 #9C7475。
- 中性象鼻 XYZ 尺寸 167.899×189.753×163.471 mm；單位 m，+Z 上、+Y 前；glTF 標準軸向轉換。
- 口基 pivot (0,.169217393,.70) m，畫布 (1024,696.32) px；鼻根 pivot (0,.183245659,.762) m，畫布 (1024,594.739) px。
- 13 主環、2 端部環及封口；基底、RootSway（近端擺動）、MidLift（中段抬升）、TipCurl（末段上翹）可獨立混合，根部固定。不具骨架或真實生物力學。
- 同角色統一正交相機 (0,3,.5) 看 (0,0,.5)、1.25 m；2048×2048 RGBA 全畫布，另 ±15° 768 px 預覽。獨立口基和象鼻四姿態透明來源。
- ArtMesh CE_Muzzle_Base / CE_Trunk_ThreeZones，建議 ParamTrunkRoot/ParamTrunkMid/ParamTrunkTip；頭 → 口基 → 嘴形 → 鼻幹，鼻根有隱藏填充。未建立 Cubism ArtMesh 或 moc3。
- 重建 QA 取自 3D_Assets 固定快照 f73ea0ec6e421847e1732ae8c94fee7339bef3f898c9bccf03187fc881047465：cloud-elephant-head, mouth, eye-l/r, brow-l/r, ear-l/r 的 GLB；檔名與來源路徑列於 assembly-references.json。參照未重複提交，原件與 GLB 可獨立重開。
