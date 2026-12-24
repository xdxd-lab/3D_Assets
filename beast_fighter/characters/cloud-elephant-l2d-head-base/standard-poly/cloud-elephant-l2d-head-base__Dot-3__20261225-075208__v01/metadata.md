# 雲階小象｜頭部基底 v001（L2D-120-073）

- [工作單 #375](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/375)。Dot#3，2026-12-25 台北時間。原創霧藍完整頭殼，寬圓額側、柔和收頰，無烘焙五官、象鼻、扇耳或武器。參考 [Beast Fighter README](https://github.com/xdxd-lab/beast_fighter/blob/f8ece18d9e2deff994c58bfe020303ce2253d3f4/README.md) 角色用途與演出語彙，未抽取既有圖包／模型，不覆寫象鼻或耳。無第三方品牌元素或外部貼圖。原創幾何及材質公開入庫供 xdxd-lab 協作，不另授第三方重用權。
- Blender 4.3.2，m、+Z 上/+Y 前；GLB Y-up。頭 W×D×H=.48×.37×.43 m，中心(0,0,.78)，Z=.565–.995，頸 pivot(0,0,.65)，610 頂點，640 面（576 四角、64 極點三角），1216 tris（上限1400），1 材質。閉合 hidden fill，無代理入檔。
- 角色自身左 X<0（正面畫面右方）。頸 pivot 畫布 (1024,778.24) px；眼 X±.1056,Z=.80；耳根 X±.22,Z=.78，規劃扇耳高 .28 m；嘴 X0,Z=.70；象鼻根建議 Z=.745、下緣定位 Z=.72（實際鼻形由後件決定）。各點 +Y 前表面與法向見 anchors.json。後件須依固定版本 GLB 實際曲面及遮擋決定 Y，不猜測。
- 主色 #91ACBF、暖粉 #D7A9A3、深灰 #39485C（後兩色留其他分件）；roughness .86、Specular IOR .20。正交 (0,3,.5)→(0,0,.5)，ortho 1.25，2048² RGBA 全畫布不裁切；繞頸 Z 軸 ±15° 768²。Standard/None、exposure0/gamma1、Cycles CPU 160 adaptive .012；Key(-1.8,2,2.8)88W/3.5m/(1,.99,.96)、Fill(1.5,2,1.25)48W/3m/(.90,.96,1)、Rim(0,-1.7,2.2)58W/2.8m/(.94,.97,1)，均朝(0,0,.75)，world(.2,.2,.2) strength .2。
- 建議 ArtMesh CE_Head_Base、ParamAngleX/ParamAngleY；頭層遮蔽後耳、身、頸，眼、眉、嘴、象鼻與前耳層在其前方。實測眼左Y=.167054832、右=.167023003 m；嘴Y=.168897331；耳根兩側Y=.075626791；象鼻根Y=.181402028，Z=.745；下緣Y=.175549746 Z=.72。重投影 GLB 為準，勿假定兩側三角化完全鏡像。
- 未建立其他部件組裝、PSD/Cubism ArtMesh/.moc3、引擎或手機測試。
