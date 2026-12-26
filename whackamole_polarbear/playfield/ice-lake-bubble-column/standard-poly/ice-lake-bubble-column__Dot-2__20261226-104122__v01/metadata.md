# 冰下氣泡層柱 / Ice Lake Bubble Column v001
- 2026-12-26，Dot#2，L2D-120-111 / Issue #410；原創程序建模。參考專案 [whackamole_polarbear](https://github.com/xdxd-lab/whackamole_polarbear/blob/e278e061631a4e6649858cec4d49be7704d32c92/README.md) 的場景語彙，無外部圖包或模型。提交新素材版本，未聲稱獲第三方 IP 權利。
- 0.35 × 0.35 × 1.50 m；Blender Z 上 / Y 前；底部 z=0，XY 中心原點；GLB standard Y up。
- 12 顆低面數光滑法線的氣泡，依下／中／上各四顆分三個獨立 mesh＋材質。每層 192 tris、總 576/600。透明度下 0.40、中 0.55、上 0.68（單面材質 alpha，疊層顯示 alpha 不等於單面值）。
- 可直接在各材質調整 Alpha 或隱藏該層。GLB 各 primitive 使用 alphaMode BLEND；沒有貼圖、骨架、動畫、碰撞代理。實際引擎請勿根據視覺 mesh 自動產生 collider。透明排序、clearcoat extension 支援與效能需在目標引擎驗證；無 clearcoat 的 importer 可採基本 PBR 材質。
- 三角面與尺寸皆以實際 Blender 重開／GLB 回讀驗證。透明背景單件三視角及三張單層 PNG (960²)。另外 QA 深水和透視條背景對照不是遊戲資產、未進 GLB。
