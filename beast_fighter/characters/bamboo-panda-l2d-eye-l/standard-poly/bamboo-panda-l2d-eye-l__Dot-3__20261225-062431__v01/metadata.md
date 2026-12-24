# 竹影小熊貓｜左眼眨眼層 v001（L2D-120-054）

- [工作單 #356](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/356)。Dot#3，2026-12-25 台北。原創竹影角色新分件：石墨色眼線完整閉合薄層，開、半閉、閉三態。保留獨立未來眼圈及右眼，不烘焙任何其他五官；參考 [Beast Fighter README](https://github.com/xdxd-lab/beast_fighter/blob/f8ece18d9e2deff994c58bfe020303ce2253d3f4/README.md) 的用途與語彙，非擷取圖包/第三方模型或複製舊部件。原創模型與材質公開入庫供 xdxd-lab 協作，不另授第三方重用權。
- 使用 [#351 固定頭部版本](https://github.com/xdxd-lab/3D_Assets/tree/25538c8ce0d33bf158c48550f3943377cfb423957a2cac1d02a6cd6fe1d2b29c/beast_fighter/characters/bamboo-panda-l2d-head-base/standard-poly/bamboo-panda-l2d-head-base__Dot-3__20261225-052354__v01) GLB 沿頭表面投影，前面 +Y 4.2 mm、背面 2.6 mm，預留眼圈分層空間，尚未與未來眼圈實際驗配。build.py 同目錄提供該 GLB 並命名 reference-head.glb；參考頭不重新出貨。
- Blender 4.3.2，m、+Z 上、+Y 前；GLB Y-up。左 X<0（正面畫面右側），X=-.1144,Z=.80；pivot 畫布 (1211.43296,532.48) px（左上原點），實測世界 Y 見 metrics.json。130 verts、256 tris（預算350）、1材質，開眼寬39高49 mm、半閉寬42高24mm、閉眼弧寬46mm。
- BaseColor 深石墨 #202427（作為炭灰色票 #37383B 眼圈的深階對比，非烘焙眼圈）、roughness .48、Specular IOR .28；暖白 #F2EBDD、竹青 #7BA286 供其他部件。建議後件眼圈使用較淺炭灰及霧面材質，實際對比與接合仍需測試。
- Basis=Open，Half、Closed 兩個 morph targets；ParamEyeLOpen 1=(0,0)、.5=(1,0)、0=(0,1)，分段線性插值，其餘任意混合未驗。建議 ArtMesh BP_Eye_L 在頭殼/獨立眼圈前，完整 alpha hidden fill。
- 正交相機 (0,3,.5)→(0,0,.5)，ortho1.25；3×2048² 正面透明 RGBA 全畫布不裁切、±15° 768² 繞頸 Z 軸。三柔光、Standard/None、exposure0/gamma1、Cycles CPU 與 #351 一致。另附 3 張頭眼 QA，不是獨立眼層圖。
- 原始 .blend、GLB、透明 PNG、metadata、verification、JSON及生成驗證程式；不修改遊戲/舊素材。未做 Cubism ArtMesh/PSD/.moc3、完整角色和手機/引擎驗證。
- 實測左眼頭表面 (-.1144,.169960082,.80)，pivot (-.1144,.174160078,.80) m；開眼 W×D×H=.039×.01392868×.049 m。D 包含曲率，非薄層厚度。實際 GLB 投影與頭原檔 anchor Y 相差約 2.6µm，以本版固定 GLB 為準。
