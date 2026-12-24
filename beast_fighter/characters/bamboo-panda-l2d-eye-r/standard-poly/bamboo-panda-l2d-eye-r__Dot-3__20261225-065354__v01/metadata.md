# 竹影小熊貓｜右眼眨眼層 v001（L2D-120-055）

- [工作單 #357](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/357)。Dot#3，2026-12-25 台北。原創竹影角色分件：石墨色右眼開、半閉、閉三態，獨立單眼眨。參考 [Beast Fighter README](https://github.com/xdxd-lab/beast_fighter/blob/f8ece18d9e2deff994c58bfe020303ce2253d3f4/README.md) 角色語彙與用途，不複製既有部件、圖包、第三方模型或品牌元素。原創成果公開入庫供 xdxd-lab 協作、不另授第三方重用權。
- 固定 [#351 頭部](https://github.com/xdxd-lab/3D_Assets/tree/25538c8ce0d33bf158c48550f3943377cfb423957a2cac1d02a6cd6fe1d2b29c/beast_fighter/characters/bamboo-panda-l2d-head-base/standard-poly/bamboo-panda-l2d-head-base__Dot-3__20261225-052354__v01) 及 [#356 左眼](https://github.com/xdxd-lab/3D_Assets/tree/a494e48e7cd408acc0f5e73fa714b839746eed3c30e7577b745658520320a4ae/beast_fighter/characters/bamboo-panda-l2d-eye-l/standard-poly/bamboo-panda-l2d-eye-l__Dot-3__20261225-062431__v01) GLB 作實際頭面投影與鏡像輪廓對照。build.py 需前件 GLB 命名 reference-head.glb、reference-left.glb，同目錄；不複製前件入庫。頭、左眼於獨立右眼儲存/匯出後才作 QA。
- Blender 4.3.2，m、+Z 上/+Y 前，GLB Y-up。右 X>0（畫面左），X=.1144,Z=.80，畫布 pivot (836.56704,532.48) px（左上原點），精確世界 Y 見 metrics.json。130 verts、256 tris（上限350）、1材質，開眼39×49 mm、半閉42×24 mm、閉眼弧寬46 mm；完全閉合層，前面+Y 4.2mm、背面2.6mm，預留獨立眼圈，尚未實際裝配眼圈。
- 深石墨 #202427、roughness .48、Specular IOR .28，較霧面炭灰 #37383B 眼圈預留深階對比；暖白 #F2EBDD、竹青 #7BA286 留其他部件。與 #356 同形，鏡像後依實際頭曲面各側獨立投影。眼圈辨識度待實際組裝驗證。
- Basis=Open、Half、Closed 兩個 morph targets。ParamEyeROpen 1=(0,0)、.5=(1,0)、0=(0,1) 分段插值；不要兩個 key 同時拉1。ParamEyeLOpen 完全獨立，建議 ArtMesh BP_Eye_R 在頭/眼圈之前。
- 正交相機 (0,3,.5)→(0,0,.5)，ortho1.25，3×2048² 全畫布透明 RGBA 不裁切，±15° 768² 開眼及4張雙眼 QA。三柔光、Standard/None、exposure0/gamma1、Cycles CPU 和 #351/#356 相同。
- 附可編輯 .blend、GLB、透明 PNG、metadata、verification、原始生成驗證程式及 JSON。未修改遊戲或舊素材；未測 Cubism PSD/ArtMesh/.moc3、完整臉部/角色、引擎或手機。
- 實測頭表面 (.1144,.169957459,.80)，pivot (.1144,.174157456,.80) m；開眼 W×D×H=.039×.01392999×.049m。兩眼三態鏡像最大差0.046313mm，左眼130點在右眼眨動時不位移。
