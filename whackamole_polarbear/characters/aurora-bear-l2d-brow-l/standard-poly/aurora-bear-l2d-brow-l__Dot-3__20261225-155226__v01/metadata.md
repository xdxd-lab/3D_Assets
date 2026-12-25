# 極光雪地小熊｜左眉情緒層 v01
- [工作單 #335](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/335)，Dot#3 原創獨立表情層。以冰湖角色風格為概念，未擷取第三方圖片、模型或品牌。
- Blender 4.3.2，米、+Z上/+Y前，角色左 X<0。固定頭殼表面逐點射線投影，眉 pivot(-.1012,.153109297,.853)m，眉中性尺寸46.000×17.189×8.563mm（包含頭曲率造成的深度），66頂點、128tris（≤260）、一材質 #384A54，無外部貼圖。
- Basis 中性、Raised 上揚、Inward 內收，兩個 GLB morph targets；可在三姿勢凸組合內插（兩權重和≤1）；眉及眼分開。中性中心(-.1012,.853)，上揚(-.1012,.874)，內收(-.0952,.854)（XZ）；右眉可對稱 X 並按已交付頭殼右側重新投影。
- 2048²共用透明畫布，正交相機(0,3,.5)看(0,0,.5)、ortho1.25；pivot 像素(1189.806,445.645)，三姿勢正式 PNG，±15°中性768²，三張實際角色QA。光照與 #327 頭相同。
- 建議 ArtMesh `AB_Brow_L` / `ParamBrowLRaise` / `ParamBrowLInward`；眉在頭殼之上且與眼分離。保留完整畫布/隱藏輪廓，不需裁切。
- 原創公開入庫供 xdxd-lab 協作，不額外授予第三方再利用權。未改遊戲與既有成果。
## 固定參考與重建
- [aurora-bear-ear-l.glb](https://github.com/xdxd-lab/3D_Assets/blob/7141250a1f838214c8434e64bd1e155cd170608cbbc64ac5009677a17873f3e7/whackamole_polarbear/characters/aurora-bear-l2d-ear-l/standard-poly/aurora-bear-l2d-ear-l__Dot-3__20261225-152711__v01/aurora-bear-ear-l.glb)
- [aurora-bear-ear-r.glb](https://github.com/xdxd-lab/3D_Assets/blob/7141250a1f838214c8434e64bd1e155cd170608cbbc64ac5009677a17873f3e7/whackamole_polarbear/characters/aurora-bear-l2d-ear-r/standard-poly/aurora-bear-l2d-ear-r__Dot-2__20261225-154741__v01/aurora-bear-ear-r.glb)
- [aurora-bear-eye-l.glb](https://github.com/xdxd-lab/3D_Assets/blob/7141250a1f838214c8434e64bd1e155cd170608cbbc64ac5009677a17873f3e7/whackamole_polarbear/characters/aurora-bear-l2d-eye-l/standard-poly/aurora-bear-l2d-eye-l__Dot-3__20261225-035307__v01/aurora-bear-eye-l.glb)
- [aurora-bear-eye-r.glb](https://github.com/xdxd-lab/3D_Assets/blob/7141250a1f838214c8434e64bd1e155cd170608cbbc64ac5009677a17873f3e7/whackamole_polarbear/characters/aurora-bear-l2d-eye-r/standard-poly/aurora-bear-l2d-eye-r__Dot-3__20261225-042310__v01/aurora-bear-eye-r.glb)
- [aurora-bear-head.glb](https://github.com/xdxd-lab/3D_Assets/blob/7141250a1f838214c8434e64bd1e155cd170608cbbc64ac5009677a17873f3e7/whackamole_polarbear/characters/aurora-bear-l2d-head-base/standard-poly/aurora-bear-l2d-head-base__Dot-3__20261225-025326__v01/aurora-bear-head.glb)
- [aurora-bear-mouth.glb](https://github.com/xdxd-lab/3D_Assets/blob/7141250a1f838214c8434e64bd1e155cd170608cbbc64ac5009677a17873f3e7/whackamole_polarbear/characters/aurora-bear-l2d-mouth-forms/standard-poly/aurora-bear-l2d-mouth-forms__Dot-3__20261225-045453__v01/aurora-bear-mouth.glb)
- [aurora-bear-neck.glb](https://github.com/xdxd-lab/3D_Assets/blob/7141250a1f838214c8434e64bd1e155cd170608cbbc64ac5009677a17873f3e7/whackamole_polarbear/characters/aurora-bear-l2d-neck-joint/standard-poly/aurora-bear-l2d-neck-joint__Dot-2__20261225-151451__v01/aurora-bear-neck.glb)
- [aurora-bear-torso.glb](https://github.com/xdxd-lab/3D_Assets/blob/7141250a1f838214c8434e64bd1e155cd170608cbbc64ac5009677a17873f3e7/whackamole_polarbear/characters/aurora-bear-l2d-torso-base/standard-poly/aurora-bear-l2d-torso-base__Dot-3__20261225-032232__v01/aurora-bear-torso.glb)
build.py 讀取固定GLB對照頭面投影及QA；成品獨立，不需載入其他部件。