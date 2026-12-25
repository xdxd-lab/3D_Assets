# 竹影小熊貓（新分件原創）｜雙頰羞色 v001

- [工作單 #360](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/360)（L2D-120-060）。Dot#2 原創柔邊杏粉色薄層 #E7A6A1，基於已交付頭殼曲面，不擷取外部圖包或模型；公開供 xdxd-lab 協作，未授權外部第三方再利用。既有資產與遊戲不變。
- Blender 4.3.2，m，+Z 上、+Y 前，X<0 是角色左，GLB Y-up。每片 73 頂點、120 三角面，總 240 ≤300；兩個獨立材質、COLOR_0 RGBA 頂點色。中心 alpha .48、外緣 0，權重梯度按 (1-r²)²；色調與透明度可獨立調整，不影響頭殼。
- 中性單片 78×44.85/44.88×36 mm (X/Y/Z 曲面包圍盒，不是厚度)。頭面投影抬升 2.3 mm，實測淨距左≥0.892、右≥1.010 mm。pivot 左 (-.165,.1521762,.742)、右 (.165,.1521633,.742)；正面 2048² 畫布左 (1294.336,627.508)px、右 (753.664,627.508)px。
- 建議 ArtMesh BP_Cheek_L/R，ParamCheekLOpacity / ParamCheekROpacity；頭部之上但不覆眼、鼻、唇、眉。眼周色塊尚未製作，不宣稱含眼圈。共用 2048² 透明全畫布三張（雙頰／左／右），±15°預覽 768²。相機(0,3,.5)→(0,0,.5)，ortho 1.25；共用三柔光，Standard/None，exposure0、gamma1。
- 文件為可編輯 Blender 和 GLB，QA 圖含實際既有 11 組分件，正式檔／透明遮色層不含參照模型。未驗 Cubism、PSD、遊戲。
- 重跑：下載固定來源 GLB，以 head、torso、neck、ear-l/r、eye-l/r、brow-l/r、muzzle、mouth 命名至腳本同資料夾，建立 delivery/；Blender background 執行 build.py、verify.py、check_face_clearance.py，Python 執行 validate_images.py。
- [#350 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/bc78d8578437470ae8670b01def275e5bcd82633b808803e663463bebdbf1f3e/beast_fighter/characters/bamboo-panda-l2d-torso-base/standard-poly/bamboo-panda-l2d-torso-base__Dot-3__20261225-055254__v01/metadata.md)
- [#351 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/25538c8ce0d33bf158c48550f3943377cfb423957a2cac1d02a6cd6fe1d2b29c/beast_fighter/characters/bamboo-panda-l2d-head-base/standard-poly/bamboo-panda-l2d-head-base__Dot-3__20261225-052354__v01/metadata.md)
- [#352 固定來源](https://github.com/xdxd-lab/3D_Assets/tree/6f6fe8454fbb0e8b815471b37ea54d43116c18bc0c6d162d7e13333188d6c21d/beast_fighter/characters/bamboo-panda-l2d-neck-joint/standard-poly/bamboo-panda-l2d-neck-joint__Dot-2__20261225-201920__v01)
- [#353 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/4ba2bb7978341cd7bb8a974440df45a69ec261c0b117ae286847143f116c7dcb/beast_fighter/characters/bamboo-panda-l2d-ear-l/standard-poly/bamboo-panda-l2d-ear-l__Dot-3__20261225-202449__v01/metadata.md)
- [#354 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/381e665e4a02a63905d69a8faa4d19bf9681c253a811d8c86fbd9c3a2d98c925/beast_fighter/characters/bamboo-panda-l2d-brow-l/standard-poly/bamboo-panda-l2d-brow-l__Dot-3__20261225-205432__v01/metadata.md)
- [#355 固定來源](https://github.com/xdxd-lab/3D_Assets/tree/f350213f653a97292ae0d69cfce5942169b6abb3a45be363f80280975984a186/beast_fighter/characters/bamboo-panda-l2d-ear-r/standard-poly/bamboo-panda-l2d-ear-r__Dot-2__20261225-205145__v01)
- [#356 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/a494e48e7cd408acc0f5e73fa714b839746eed3c30e7577b745658520320a4ae/beast_fighter/characters/bamboo-panda-l2d-eye-l/standard-poly/bamboo-panda-l2d-eye-l__Dot-3__20261225-062431__v01/metadata.md)
- [#357 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/09bd8db83b21fa8a5c59ee2a07e599ff025ae9b61a6dabe7d4688c026e8ed0dd/beast_fighter/characters/bamboo-panda-l2d-eye-r/standard-poly/bamboo-panda-l2d-eye-r__Dot-3__20261225-065354__v01/metadata.md)
- [#358 固定來源](https://github.com/xdxd-lab/3D_Assets/tree/cb85aab1b405d0d9a68de305f404a046681c484b865a83d6968fa21686699a3b/beast_fighter/characters/bamboo-panda-l2d-brow-r/standard-poly/bamboo-panda-l2d-brow-r__Dot-2__20261225-212202__v01)
- [#359 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/c5e85a90ba26df55db11c6b7ca38959d4b4bd2a34a64568cf209e28cc2e9cb4e/beast_fighter/characters/bamboo-panda-l2d-muzzle/standard-poly/bamboo-panda-l2d-muzzle__Dot-3__20261225-212418__v01/metadata.md)
- [#361 固定來源](https://github.com/xdxd-lab/3D_Assets/blob/359ebc9a7a6f6a89276d75eedbb85e15b03acb2f69646b78d206abe2bff39b2b/beast_fighter/characters/bamboo-panda-l2d-mouth-forms/standard-poly/bamboo-panda-l2d-mouth-forms__Dot-3__20261225-072420__v01/metadata.md)
