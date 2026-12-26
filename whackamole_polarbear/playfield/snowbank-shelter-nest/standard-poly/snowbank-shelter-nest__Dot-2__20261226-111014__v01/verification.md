# 驗證（Blender 4.3.2）
- PASS：獨立重開 .blend、清空場景再回讀 visual GLB、collision GLB。視覺836/850 tris，3 meshes、6 materials；14 碰撞節點共168 tris；有限頂點、無零面積三角、焊接重複位置後全封閉 manifold。
- PASS：視覺界線 X ±0.175、Y ±0.10、Z 0–0.25 m；碰撞界線 X ±0.175、Y −0.10 至 +0.082、Z 0–0.25 m，14獨立凸形節點。
- PASS：依洞口多邊形內部 278 條前後方向測試射線，在視覺與各獨立碰撞段檢查皆無遮擋；左右壁內/外邊界（0.0795m/0.0805m）×3高度共6對通／不通。原檔和兩個 GLB 回讀一致。實際遊戲角色的寬高／行走未驗。
- PASS：四張960²透明PNG，完整正面、側面、斜角、獨立雙簾。
- 未驗：遊戲實際角色碰撞、Unity/瀏覽器透明排序、效能、FPS、場景拼接。無正式版變更。
- 重跑 build.py、verify.py、validate_images.py；原始測量 numeric-verification.json、validation-images.json。
