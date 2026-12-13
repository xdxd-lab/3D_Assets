# 阿澄步行靴底｜#227

《星辰城》E 鏡足底離地時可見的獨立靴底。只含底片及九道淺人字紋，不含靴面、彎折控制、骨架或物理材質。

- 464 三角面（上限 650）；長 125 mm、寬 61 mm、厚 8 mm。原點在靴面接合平面中心，趾尖 +Y、+Z 向上、單位 m。glTF 中 +Y 向上，趾尖轉為 −Z。靴底接合面 Z=0，周圈落地面 Z=−8 mm。
- 紫色側邊、深梅色接地底及淡金色淺紋為不同材質。淺紋與周圈落地等高，凹盤留約 1.55 mm 高差。
- 依固定版 [#226 靴面與介面](https://github.com/xdxd-lab/3D_Assets/tree/fdaf6e4fffd0ee9f0add1e2d5adf3b15a76a730f757a6b52e479520d61e28353/unity_video_generation/characters/apprentice-boot-upper/standard-poly/apprentice-boot-upper__Dot-3__20261213-222225__v01) 的 24 點輪廓製作。將該版 GLB 同原點疊入測試，24 點最大接縫頂點偏差 <0.001 mm；未做屈折配合。以 24 道垂直探針驗證接地周圈共平面。
- 兩張 704×704 PNG 分別顯示底紋與靴面合件；合件的靴面只作 QA，未包入本件 BLEND 或 GLB。
- 原創底片、淺紋及自製材質，未抽取第三方素材；靴面輪廓來自上列同庫原創成果，不變更庫內授權。測試使用 Dot 雲端 Blender 4.3.2；Unity、鞋尖彎曲、步態和物理行為未驗。
