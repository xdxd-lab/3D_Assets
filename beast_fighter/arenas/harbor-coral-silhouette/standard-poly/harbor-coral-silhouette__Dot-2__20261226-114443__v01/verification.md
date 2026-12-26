# 驗證（Blender 4.3.2）
- PASS：.blend 重開、清空場景後 GLB 回讀；單 mesh／5 PBR 材質／828 tris，17 封閉殼件（焊合匯出重複位置後各殼 manifold），無 NaN、零面積三角、缺材質。殼可相交，非布林聯集。
- PASS：X ±0.5m、Y −0.55 至 0、Z 0–0.5m；單件全部在預定對戰區邊界後側。1230 條正 Y 區域垂直射線全無交點；岩床內正控制有交點。這是單件位置證明，不是正式擂台的動線驗收。
- PASS：5 種基色依 sRGB HSV 計算飽和度均 <25%，以低飽和色設計。
- PASS：四張960×960透明PNG，畫面無裁切，實際檢視斜視及俯視。
- 未驗：實際擂台作戰視野、Unity/瀏覽器整合、手機效能/FPS。無碰撞代理。
- 詳細數據：numeric-verification.json、validation-images.json；重跑 build.py／verify.py／validate_images.py。
