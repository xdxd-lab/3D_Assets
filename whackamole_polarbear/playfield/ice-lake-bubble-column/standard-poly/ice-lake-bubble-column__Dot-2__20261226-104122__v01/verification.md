# 驗證（Blender 4.3.2）
- PASS：乾淨開啟 .blend，再清空場景獨立匯入 GLB；3 meshes、3 materials、每層192 tris、總576 tris；各有4個封閉 manifold 泡體（回讀焊接重複位置後檢查），無非有限頂點或零面積三角形。
- PASS：全體 bounding box ±0.175m XY、Z 0–1.5m。各層材質 alpha 0.40/0.55/0.68；改單一 alpha 不改其他兩層。3 GLB materials alphaMode BLEND；只含這3個 mesh nodes。
- PASS：六張 960×960 RGBA 透明素材圖，透明邊界，三層各有獨立背景透明預覽。
- PASS：另以深水底及橫向透視條合成對照檢視半透明。QA 圖不是 GLB 素材或碰撞代理。
- 未驗：Unity/瀏覽器實際透明排序、硬體、FPS、渲染材質成本；尚未整合任何正式遊戲。
- 詳細數值：numeric-verification.json、validation-images.json；重跑 build.py、verify.py、validate_images.py。
