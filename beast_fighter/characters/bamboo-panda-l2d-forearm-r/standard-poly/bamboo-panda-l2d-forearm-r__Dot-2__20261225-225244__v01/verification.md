# #363 驗收

- Blender 重開、GLB 回讀，單 mesh、720 tris、1 mat；有限座標、非退化面，按幾何位置認定的邊均為兩面共用，閉合網格。
- 31 個肘角 −30…+30°，每角肘與腕各49 射線／格式。實際右上臂肘最小重疊67.329 mm，腕代理60.842 mm；非真實掌件驗收。
- 91 組肩肘複合姿態（7肩角×13肘角）下，實際 GLB 對 GLB 肘最小重疊67.329 mm；肘錨與父層變換一致，腕軸距無漂移。
- 與實際左前臂 GLB 中性鏡像雙向誤差0；31姿態最大4.2147e−8 m，左側不受右側變換影響。
- 8張透明 PNG 全寬、透明邊界與連通區通過；QA目檢。raw readback.json、mirror.json、compound-poses.json、validation-images.json。未測 Cubism/遊戲。
