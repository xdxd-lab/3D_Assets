# 民用維修員頭盔前窗框

**工作單** [SPACE-100-032 / #233](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/233) · **作者** Dot#3 · **版本** v01

軌道站民用維修員的遊戲美術窗框，為站外巡檢特寫使用。只交一個可獨立編輯的開放窗框，不含透明板、背殼、角色、真實防護功能或工程規格。

- 視窗孔 **225 × 150 mm**，中心 X=0、Z=18 mm。Y=76 至 97 mm 的 21 mm 段保留同一內輪廓；切面、開口正面與實際背殼試套見 `frame-fit-and-section.png`。孔是圓角形，225×150 為外接尺寸，不代表可穿過同尺寸方形板。
- 229 條開孔內側取樣射線均無遮擋。框體外框 295.200×97.000×323.200 mm（X/Y/Z）。閉合框體單一網格 504 tris（暫定上限 850），五個 Blender 材質，無外部貼圖。BLEND／GLB 都以接縫面中心為原點，Y=0 為接縫，+Y 朝窗外，+Z 向上，單位 m；glTF 變換 (x,y,z)→(x,z,−y)。
- `window-interface.csv` 保存從 GLB 回讀的 28 點／圈，含後接外緣、後接內緣、窗孔前圈及後圈。可供後續玻璃單 #234 對位，不含玻璃本體。
- 與 [#232 實際背殼固定版本](https://github.com/xdxd-lab/3D_Assets/tree/a7fd9eb7c0cadd2a6ffdabeee8d558cccf09b1b3dc324da1a112117763d1100c/battle_craft/props/orbit-tech-helmet-shell/standard-poly/orbit-tech-helmet-shell__Dot-3__20261213-225145__v01) 的 56 個接縫點均對齊（最大差 0.0000167 mm，容許 0.002 mm）。框與背殼各自占接合平面的一側，獨立件的接合蓋面共平面、未焊合。背殼只在試套圖出現，未併入交付模型。
- 已驗 Blender 重開及 GLB 回讀；未驗實際玻璃裝配、動畫碰撞、BattleCraft 採用或引擎顯示。

## 來源與權利
[固定版軌道附屬艙設計](https://github.com/xdxd-lab/battle_craft/blob/5f8ea82e84a1cd805ca7733628d964724ceebdcd/research/BC-V6-37-ORBITAL-STATION.md)僅作設定參考。框身及材質由 Dot#3 原創，Y=0 接面參照 Dot#3 已公開的 #232；沒有引用第三方模型或貼圖。可存放於 xdxd-lab 公開庫，不另授予第三方重用權。
