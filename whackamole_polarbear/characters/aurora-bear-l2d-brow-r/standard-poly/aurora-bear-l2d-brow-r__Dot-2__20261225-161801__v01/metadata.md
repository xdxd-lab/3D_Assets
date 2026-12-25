# 極光雪地小熊（原創）｜右眉情緒層 v001

- [工作單 #337](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/337)（L2D-120-033）。Dot#2 鏡像同系列原創左眉 #335 的 XZ 造型，再以 #327 頭殼右側實際曲面射線投影。原創深藍灰獨立表情層，不擷取既有 AVIF、品牌或第三方圖像／模型，公開入庫供 xdxd-lab 協作；未另授第三方再利用權。未修改既有模型或遊戲。
- Blender 4.3.2，m、+Z上/+Y前，角色右側 X>0；GLB Y-up。66 原始頂點、128 tris（≤260）、1 材質 #384A54。中性 W×D×H 46.000×17.196×8.563 mm；pivot (0.101199999,0.153140053,0.852999985)m，正面畫布 (858.194,445.645)px。
- 中性、Raised 上揚、Inward 內收，兩個獨立 GLB morph；權重和≤1 的凸組合。中性中心(.1012,.853)、上揚(.1012,.874)、內收(.0952,.854)（XZ）。眉與眼獨立，左眉可保持中性。
- 共用 2048² 透明全畫布（3 姿勢），±15°中性 768²，正交相機(0,3,.5)看(0,0,.5)，ortho1.25。與固定 #327 雪色角色一致的三柔光、Standard/None、exposure0/gamma1，粗糙度 .86、Specular IOR .20。QA 3 張使用實際角色零件，正式 BLEND/GLB/PNG 不含參考件。
- 建議 ArtMesh AB_Brow_R，ParamBrowRRaise / ParamBrowRInward；眉在頭殼之上、與眼分離，保留完整畫布。未驗真正 Live2D、PSD、遊戲。
- 重跑：將下列固定來源的 GLB 放同一工作目錄，檔名不變，並把 build.py、verify.py、mirror.py、validate_images.py 置於該目錄，建立 delivery/，Blender background 執行前三支，再 Python 驗 PNG。build.py 由 #335 左眉配方鏡像並重新投影。
- [#327 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/c733ba2eb653eb32286fa11bb384326114a36fc7f60e09ae791ce89f9eb96716/whackamole_polarbear/characters/aurora-bear-l2d-head-base/standard-poly/aurora-bear-l2d-head-base__Dot-3__20261225-025326__v01/metadata.md)
- [#324 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/0cf76f44bdfa67e157c595b0c499257462142a4df7f2e571041f3ee0eecca072/whackamole_polarbear/characters/aurora-bear-l2d-torso-base/standard-poly/aurora-bear-l2d-torso-base__Dot-3__20261225-032232__v01/metadata.md)
- [#328 固定來源](https://github.com/xdxd-lab/3D_Assets/tree/65c60239c6276a46d176afa2cf1440777ec2b69eb14fbd33cc6170a1c41dcc55/whackamole_polarbear/characters/aurora-bear-l2d-neck-joint/standard-poly/aurora-bear-l2d-neck-joint__Dot-2__20261225-151451__v01)
- [#329 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/232507dfa91472f05b47d1087f5df72df4add887bcb6cc05bb6e96a9f382813e/whackamole_polarbear/characters/aurora-bear-l2d-ear-l/standard-poly/aurora-bear-l2d-ear-l__Dot-3__20261225-152711__v01/metadata.md)
- [#331 固定來源](https://github.com/xdxd-lab/3D_Assets/tree/7141250a1f838214c8434e64bd1e155cd170608cbbc64ac5009677a17873f3e7/whackamole_polarbear/characters/aurora-bear-l2d-ear-r/standard-poly/aurora-bear-l2d-ear-r__Dot-2__20261225-154741__v01)
- [#330 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/7577f0ff12d2c1f2bc0b2150d6187a2a4627bcfb77b0da6f29b047083fff0f02/whackamole_polarbear/characters/aurora-bear-l2d-eye-r/standard-poly/aurora-bear-l2d-eye-r__Dot-3__20261225-042310__v01/metadata.md)
- [#332 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/3cd7984ef2f242a8326a4dadf67211b7732bb4e03d5b8ef75ab77426d0c57f85/whackamole_polarbear/characters/aurora-bear-l2d-eye-l/standard-poly/aurora-bear-l2d-eye-l__Dot-3__20261225-035307__v01/metadata.md)
- [#336 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/6a630eaec6da3d2335d67115153f0ee6e71b5771e6105421cdf013f3c4dc795a/whackamole_polarbear/characters/aurora-bear-l2d-mouth-forms/standard-poly/aurora-bear-l2d-mouth-forms__Dot-3__20261225-045453__v01/metadata.md)
- [#335 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/29711987dff76da4481b9fcd0447c8fbe2b2710a548299ff99236c98048a472d/whackamole_polarbear/characters/aurora-bear-l2d-brow-l/standard-poly/aurora-bear-l2d-brow-l__Dot-3__20261225-155226__v01/metadata.md)
