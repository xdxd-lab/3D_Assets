# 竹影小熊貓｜頭部基底 v001（L2D-120-049）

- [工作單 #351](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/351)。Dot#3，2026-12-25 台北時間。竹影新分件架構：完整原創暖白頭殼，稍寬下頰、圓潤額側，五官全部留獨立層，包括耳朵、眼圈、眼線、口鼻和眉。參考 [Beast Fighter README](https://github.com/xdxd-lab/beast_fighter/blob/f8ece18d9e2deff994c58bfe020303ce2253d3f4/README.md) 糰糰的用途與角色演出語彙，未抽取既有圖包或模型，不重製/覆寫現有單一耳、眼圈、爪及口鼻，無第三方品牌元素或外部貼圖。原創幾何及材質公開入庫供 xdxd-lab 協作，不另授第三方重用權。
- Blender 4.3.2，m、+Z 上/+Y 前；GLB Y-up。頭 W×D×H=.52×.37×.42 m；頭中心 (0,0,.78)，Z=.57–.99，頸 pivot (0,0,.65)，610點、640面（576四角、64極點三角），1216 tris（上限1400），1 材質。完整閉合 hidden fill；無另外的頭頸代理入檔。
- 角色自身左 X<0（正面畫面右方），頸 pivot 畫布 (1024,778.24) px；眼 X±.1144,Z=.80；耳根 X±.20,Z=.87、規劃耳直徑 .13；嘴 X0,Z=.70，鼻參考 X0,Z=.73；各點實際 +Y 表面與法向見 anchors.json。其他分件請沿實際同一固定版本頭殼定位，不猜測 Y，也不將眼周色塊烘入基底。
- 暖白 #F2EBDD、炭灰 #37383B、竹青 #7BA286（後兩色留其他分件）；roughness .86、Specular IOR .20。正交 (0,3,.5)→(0,0,.5)，ortho1.25，正面 2048² RGBA 透明全畫布不裁切；繞頸 Z 軸 ±15° 768²。Standard/None、exposure0/gamma1、Cycles CPU 160 samples adaptive .012。竹影小熊貓後件固定 Key(-1.8,2,2.8)88W/3.5m/(1,.99,.96)、Fill(1.5,2,1.25)48W/3m/(.90,.96,1)、Rim(0,-1.7,2.2)58W/2.8m/(.94,.97,1)，均朝 (0,0,.75)；world(.2,.2,.2) strength .2。
- 建議 ArtMesh BP_Head_Base、ParamAngleX/ParamAngleY；頭層在後耳、身、頸之前；眼圈、眼、眉、鼻、嘴、前耳層之後。附可編輯 .blend、GLB、全畫布和±15° PNG、metrics、anchors、readback、alpha-check、build.py、verify.py、verification。尚未建立其他部件組裝、PSD/Cubism ArtMesh/.moc3、引擎或手機測試。
- 實測眼左 Y=.169957459、右=.169960082 m；嘴 Y=.173014045 m；鼻 Y=.180790782 m；耳根前表面左 .084074080、右 .084114075 m。以 anchors.json／GLB 重新投影為準。雙側差異來自曲面三角化，後續零件不能假設完全鏡像。
