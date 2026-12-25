# 驗收 #358

- Blender 重開與 GLB 回讀均為一個 mesh，128 tris、1 material、2 morph。所有面積非零、座標有限。
- 每格式 36 個姿態；69,120 次頭表面射線，最小淨間距 0.9284 mm。右眼的所有表情權重取樣相對眉最低 Z 的最小間距 30.7075 mm。
- 六組中性／上揚／內收及混合形態對左眉反射後的 XYZ 最近點雙向最大誤差 0，右眉變形不改變左眉。
- 8 張 RGBA 通過：正式圖全透明邊界、完全透明 RGB 清零、單一眉連通區；三張疊合 QA 另含雙眼及頭殼。QA 頭與眉幾何正確；尚未加入眼周色塊。
- 原始逐項數據 readback.json、mirror.json、validation-images.json。Cubism/遊戲未實測。
