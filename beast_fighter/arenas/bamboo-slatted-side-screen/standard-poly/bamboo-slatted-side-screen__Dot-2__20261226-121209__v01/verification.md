# 驗證（Blender 4.3.2）
- PASS：原 .blend 獨立重開、清空場景 GLB 回讀；1 mesh、4 mats、1264 tris，有限頂點、無零面積三角形或缺材質；原檔20個封閉殼件（非布林聯集）。
- PASS：X ±1m、Y ±0.06m、Z 0–1.5m；+X／−X 兩側8個 YZ 端點完全配對，2m節距相接無空隙、不重疊內部。雙片接合預覽。
- PASS：64 組交叉位置正反各一條射線確認交替上／下，98條孔隙射線無交點；Blend/GLB回讀一致。沒有碰撞代理。
- PASS：基色相對亮度比 (max+0.05)/(min+0.05)=1.404:1，為材質顏色的低對比數值，非實際擂台或圖片對比。
- PASS：四張960² RGBA透明背景（單片三視角，另雙片接合），透明孔隙與外圍保留；非正式場景驗收。
- 未驗：實際擂台相機、對戰可讀性與遮擋、Unity/瀏覽器整合、手機FPS。
- 重跑 build.py／verify.py／validate_images.py；具體資料 numeric-verification.json、validation-images.json。
