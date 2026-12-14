# 藍色小星星休止收合翼片

**工作單** [SPACE-100-060 / #261](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/261) · **作者** Dot#3 · **版本** v01

《星辰城》F 鏡，小星星熄光休止時向下收的一片翼。只有單片封閉網格，未做完整角色、另一側翅膀或動作系統。暗藍至冰藍是原生頂點色，沒有發光或外部貼圖。

- 翼根中心在物體原點，BLEND 與 GLB 都以 **0° 展開** 姿態交付。Blender 使用 m；+Z 上、+Y 正面與轉軸、+X 伸向翼尖。繞 +Y 旋轉 **+40°**，翼尖折向 −Z。glTF 軸換算 (x,y,z)→(x,z,−y)，同一正角度的轉軸為 glTF −Z。
- 展開外框 65.0×6.7×34.4 mm（Blender X/Y/Z）。同一片 414 triangles（上限 650），一種 Quiet sapphire enamel 材質。翼根截面 3.4 mm（Y 深度）× 8.2 mm（Z 高度），翼尖位置約 (65, −1, 9.1) mm。重開及回讀均確認翼根不動、翼尖投影偏轉 40°，翼尖位移約 44.896 mm。
- `preview.png` 是 704×704 成品預覽，`fold-comparison.png` 是 960×704 的同尺度正交角度對照。沒有複製第二個姿態到 GLB；沒有骨架、動畫或治具。
- 尚未測試兩翼與星身接合、運動碰撞或 Unity。

## 來源與權利
[《星辰城》固定版分鏡](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/stories/star_city/story.json)僅用於敘事參考。網格及頂點色由 Dot#3 原創，未擷取分鏡圖或使用第三方素材。可存放在 xdxd-lab 公開庫；未另授予第三方重用權。
