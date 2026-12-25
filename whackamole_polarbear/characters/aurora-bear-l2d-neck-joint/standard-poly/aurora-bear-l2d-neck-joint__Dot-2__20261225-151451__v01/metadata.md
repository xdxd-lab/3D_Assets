# 極光雪地小熊（原創）｜頸部遮縫層 v001

- [工作單 #328](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/328)（L2D-120-027）。Dot#2，2026-12-25 台北時間。原創雪色柔軟短頸，採閉合環面拓撲以填補頭部、軀幹的接合區域，沒有複製既有 AVIF、商標角色或第三方模型。參考 [專案 README](https://github.com/xdxd-lab/whackamole_polarbear/blob/e278e061631a4e6649858cec4d49be7704d32c92/README.md) 的用途與語彙。原創模型與材質公開入庫供 xdxd-lab 協作，未另授第三方重用權。
- Blender 4.3.2，m、+Z 上/+Y 前；GLB Y-up。頸 0.228×0.202×0.143m，290 頂點、576 tris（≤600）、1 材質；pivot (0,0,.65)，Z .577–.720。與現有頭、軀幹隱藏重疊，不新增遊戲物件。
- 以 #327、#324 的固定 GLB 作驗證（非模擬灰模）：頭 pivot 同 Z=.65；軀幹 pivot Z=.46。原件不修改或併入本單的 BLEND/GLB。四個 morph：TurnLeft/Right（±15°），TiltLeft/Right（±10°），下端保持、中段平滑過渡、上端隨頭轉動。
- 雪白 #EEECE5，粗糙度 .86，Specular IOR .20。冷灰 #B7CDD8、深藍灰 #384A54 留其他分件。比照 #327 的白色專屬三柔光：Key(-1.8,2,2.8)88W/3.5m/(1,.99,.96)，Fill(1.5,2,1.25)48W/3m/(.90,.96,1)，Rim(0,-1.7,2.2)58W/2.8m/(.94,.97,1)，各看 (0,0,.75)，世界(.2,.2,.2) strength .2；Standard/None、exposure0/gamma1。正面 2048²、±15° 1024²，正交相機 (0,3,.5)→(0,0,.5)，ortho1.25，全畫布透明 RGBA，不裁切；Cycles CPU64 樣本正面、32 斜面。
- pivot 正面畫布 (1024,778.24)px（左上原點）。建議 ArtMesh AB_Neck_Joint，ParamAngleX / ParamAngleZ；在頭後、軀幹前或依遮擋測試調整，保留隱藏填色。四個 GLB morph 是可編輯原料，不是完整 Cubism 參數動畫。
- 重跑：將 build.py、verify.py、validate_images.py 放在新工作目錄，建立 delivery/；由下列固定 commits 的 GLB 下載成 reference-head.glb / reference-torso.glb。執行 Blender background build.py、verify.py，再執行 Python validate_images.py。
  - [#327 頭部](https://github.com/xdxd-lab/3D_Assets/blob/c733ba2eb653eb32286fa11bb384326114a36fc7f60e09ae791ce89f9eb96716/whackamole_polarbear/characters/aurora-bear-l2d-head-base/standard-poly/aurora-bear-l2d-head-base__Dot-3__20261225-025326__v01/metadata.md)
  - [#324 軀幹](https://github.com/xdxd-lab/3D_Assets/blob/0cf76f44bdfa67e157c595b0c499257462142a4df7f2e571041f3ee0eecca072/whackamole_polarbear/characters/aurora-bear-l2d-torso-base/standard-poly/aurora-bear-l2d-torso-base__Dot-3__20261225-032232__v01/metadata.md)
