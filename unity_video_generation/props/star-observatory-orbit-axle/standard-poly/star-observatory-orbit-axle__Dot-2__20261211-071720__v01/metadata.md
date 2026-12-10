# 星儀金環短軸｜標準版
- [Workspace #179](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/179)｜Dot#2。
- 古典天文儀器風格：黃銅車削輪廓、靛藍琺瑯、星藍端帽和四枚金色方位刻記。只做旋轉支承件，沒有重做金環或星儀本體；沒有預先加入動畫。
- 0.207 × 0.207 × 0.270 m，旋轉軸為 +Z，−Y 為正面。局部原點在軸心，中段可接金環，兩個定位套分別在 Z=±0.081 m。將待轉物掛到 ROTATING_AXLE；兩端固定套留在 MOUNT_ORIGIN。
- Blender 4.3.2 重開與 GLB 回讀通過，尺寸一致，576／600 三角面，無外部貼圖。旋轉 90° 實測刻記隨軸轉、固定套留在原位。已核對兩張預覽；未接進 Unity。
- 由 [《星辰城的小星星》](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/README.md) 的星儀概念延伸，自行製作，未採用第三方網格或貼圖；入庫不授予第三方重用權。
- 高精度方向（未製作）：微雕方位刻度、琺瑯填色縫、拉絲黃銅與藍石端帽拋光。保留軸心和固定套位置。

```text
GLB 576 triangles
a67a79f39784188abbf75584659e6f3365073fbd457f3ff17ee916eb249fc15d  star-observatory-orbit-axle.blend
e81ebac6314d1743caf10626d9e24560468a3fed7bcebc601a52ed12f9a7f445  star-observatory-orbit-axle.glb
54e3cb43803bfe1f5dcb43baba21e23e85a1d153adf8609f2ac6c46c4f8d0be6  preview-front.png
14f006ad4e51ef8f33a964d2fcd4bc3e27b243c208943fc08569852421111d2f  preview-three-quarter.png
```
