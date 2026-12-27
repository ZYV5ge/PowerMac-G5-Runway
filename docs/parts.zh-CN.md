# Runway 装配图与原装板对照

[中文首页](../README.zh-CN.md) · [English](parts.md) · [原装板正面](https://i.imgur.com/OChKQ7b.jpg) · [原装板背面](https://i.imgur.com/DJJLsti.jpg) · [下载三维模型 GLB](runway-h28.glb) · [机械 STEP](../hardware/assembly/assembly_mechanical.step)

**Power Mac G5 Late 2005 · 820-1830-A · v0.9 H28**  
复刻板正面计划贴装 7 件，分别为 J2 母座和 C1 至 C6。**R1 至 R4 均留空**。原装板的六颗电容容量及 R1、R2 的出厂装配状态尚未查实。本版仅供断电核对，不能据图直接投产或上电。

![复刻转接板正面完整装配效果，含母座、六颗电容和两根支柱](assembly.png)

## 原装板和复刻板逐件对照

正面朝上，金手指朝下。对照的是[照片上标有 820-1830-A 的转接板](https://i.imgur.com/OChKQ7b.jpg)。[零件目录](https://www.macpartstore.com/product/922-7152-runway-card-power-mac-g5-late-2005-820-1830-a-630-7054/)将其与 922-7152、630-7054 对应。[维修手册第 146 页](https://www.macdat.net/files/pdf/apple/servicesource/powermac_g5_late2005.pdf#page=146)展示的是较早修订，主板 Q63 图纸也不能提供 A 版转接板的逐件用料。

| 位号和位置 | 原装 820-1830-A 的可见证据 | v0.9 H28 的设计选择（A） |
| --- | --- | --- |
| C5 · J2 右侧第 1 颗 | 有器件，容量未知 | 1 µF，主电源 |
| C2 · 第 2 颗 | 有器件，容量未知 | 1 µF，主电源 |
| C1 · 第 3 颗 | 有器件，容量未知，见下方年代核对 | **1 µF**，主电源 |
| C3 · 第 4 颗 | 有器件，容量未知 | 1 µF，主电源 |
| C4 · 第 5 颗 | 有器件，容量未知 | 1 µF，主电源 |
| C6 · R1 左侧 | 有器件，容量未知 | 1 µF，独立蓝牙电源，接 J2.79 |
| R1 · C6 右侧 | 两端反光，跨接本体和阻值未确认 | 空焊，GND ↔ SDF2 |
| R2 · 右上 Z2 附近 | 两端反光，跨接本体和阻值未确认 | 空焊，SDF2 ↔ CHASSIS_Z2 |
| R3、R4 · 左下 | 复刻新增选项，不能用来推断原板接地 | 均空焊，分别预留 J1 槽 81、77 到地的路径 |
| J2 · A1126 母座 | 可见双列焊脚，未确认完整料号 | 京瓷 24 5602 080 031 829 H+ 候选，80 脚，间距 0.40 mm，待实配 |
| SDF1、SDF2 · 支柱 | 可辨安装位置，肩高、尾部和螺纹未知 | 两根示意柱，按 2.80 mm 板间合高建模 |
| Z1、Z2 · 上方两孔 | 可辨固定位置 | 预留两个 Ø3.50 mm 成品孔，铆接件待核 |
| SDF1 下方黑色贴附物 | 原照可见，材料与厚度不明 | 保留天线净空核对区，未指定材料 |
| J1 · 金手指 | 双面分段接触区 | 每面 50 个触指，板厚暂定 1.00 mm，镀层和插入端待审 |

![母座局部，右侧五颗电容，左下方为 C6、R1 和 SDF2](components.png)

默认 A 六颗均为 [Würth 885012105012](https://www.we-online.com/components/products/datasheet/885012105012.pdf)，1 µF、10 V、X5R、±20%。[备选 B](../hardware/assembly/alternate-B/README.md) 仅将 C1–C5 换成 [Würth 885012205037](https://www.we-online.com/components/products/datasheet/885012205037.pdf)，0.1 µF、16 V、X7R、±10%。两种均为英制 0402，共用焊盘。见[资料查证](oem-search.zh-CN.md)。

## 六颗电容的容量能查到吗？

**目前没有找到能逐颗定值的原厂物料表、转接板电路图或隔离实测记录。** 照片可核对器件位置，颜色不能确定容量。v0.8 曾为 C1 试选 10 µF，v0.9 已移除此用料。

- [太诱在 2006 年 10 月的公告](https://www.yuden.co.jp/en/news/category/upload/061002en.pdf)称，英制 0402（公制 1005，1.0 × 0.5 mm）的 4.7 µF 为行业首款。该公司早先的 10 µF 采用更大的英制 0603。
- [韩国《电子新闻》2007 年 12 月的报道](https://www.etnews.com/200712050201)记录了三星电机宣布开发出公制 1005 的 10 µF 陶瓷电容。

如果 C1 确为 **2005 年出厂的英制 0402**，原配 10 µF 的可能性很低。四张照片中 C1 可见的陶瓷色带与其他五颗宽度相近。无法据此排除更大封装、其他生产年份或后期换件，也不能倒推出原值。此判断只涉及原装用料，复刻选值的电气效果仍待验证。

## R1、R2 有没有装电阻？

[原始相册](https://imgur.com/a/SpImWqr)由 [MorphZone 社区](https://morph.zone/forum/hardware/14088-support-for-powermac11-2/page/2#post163609)分享。四个角度可能来自同一块板。两处都能看见两端亮斑，中间未辨识出稳定的跨接轮廓或标记。外观与空焊相容，也可能有深色无字器件。**不能定为原厂空焊，更不能认定已装 0 Ω。**

| 原片编号（从 0 起） | R1 中心 x, y | R2 中心 x, y | C6 中心 x, y |
| --- | --- | --- | --- |
| [4](https://i.imgur.com/OChKQ7b.jpg) | 1408, 1641 | 2137, 410 | 1284, 1643 |
| [9](https://i.imgur.com/gCEP8XQ.jpg) | 2329, 2240 | 3304, 584 | 2157, 2238 |
| [10](https://i.imgur.com/iEKgmHf.jpg) | 2163, 2219 | 3154, 475 | 1982, 2219 |
| [11](https://i.imgur.com/rfAuAZ0.jpg) | 2171, 2186 | 3165, 437 | 1988, 2185 |

坐标从原图左上角以像素计，向右、向下为正。[32 组照片记录](part-observations.csv)包括每个 C、R 位置的坐标、原图链接和 SHA-256。

<details>
<summary>怎样复核像素记录</summary>

按安装孔和金手指配准，取两焊点亮斑在板面坐标中的中点，再投回原片。spot_spacing_px 记录两亮斑的像素间距。中心窗为 0.18 × 0.25 mm，两端窗为 0.20 × 0.24 mm，左右各偏移 0.50 mm。level 取 RGB 三通道中位数的平均值，范围 0 至 255。八组 R 位的两端都比中间亮。阴影和反光会改变读数，亮度无法判定是否装件。

band40、50、60 记录电容中段的表观色带宽度。从中心沿板面纵向每 0.01 mm 取一行，横向从 −0.09 到 +0.09 mm 每 0.02 mm 取原图最近像素，求红减蓝的中位数。统计中心连续高于或等于中心值 40%、50%、60% 的宽度。50% 时 C1 四个角度约 0.46 至 0.51 mm。阈值变化后六颗总体范围约 0.38 至 0.58 mm。采样步距不代表测量精度。透视、器件高度和反光都影响结果，不能当作封装尺寸。

</details>

## 怎样补足证据

1. 完全断电，转接板与主板、A1126 和机箱分离。保留板号照片。先拍 R1、R2 的正面与低角度显微图，观察两端之间有无凸起本体。再记录两端阻值与表笔短接基线，排除支柱、机箱或铜路并联。蜂鸣不能证明装了 0 Ω。
2. 复刻板上 C1 至 C5 并联，A 标称合计 5 µF，B 合计 0.5 µF。整组读数无法区分每一颗。C6 单接蓝牙支路。先在原装板上确认网络。仅在允许返修且具备条件时，由维修人员隔离器件至少一端，逐颗用 LCR 表记录频率、交流电平、直流偏压和读数。单次读数也要考虑容差和老化。[电容测量参考](https://www.keysight.com/blogs/en/tech/educ/capacitance-measurement)
3. 请在[实测记录](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml)里注明板号、位号和测试条件，隐去序列号与 MAC 地址。没有返修条件时，清晰的斜视照片也有帮助。

## 贴装图、裸板与背面

![电容与电阻位置图，绿色为电容，橙色为留空的电阻位](placement.zh-CN.png)

早期 v0.3、v0.4 复刻原理图已标注 R1、R2 不装，钢网仍有四个开口。v0.5 起去掉这四个锡膏开口，铜焊盘保留。v0.9 的钢网有 92 个开口，其中母座 80 个、六颗电容 12 个。背面不贴件。

![Gerber 绘制的正反面裸板](board.png)
![背面三维效果，显示支柱尾部与金手指](underside.png)

三维图按[机械 STEP](../hardware/assembly/assembly_mechanical.step)的板体、六颗电容、J2 和双支柱配合 [Gerber](../hardware/gerber/) 绘制。下载 [GLB](runway-h28.glb) 后用兼容 glTF 2.0 的查看器旋转检查。外观颜色、触点和支柱细节经过简化。未建模焊锡、螺纹、紧固件、黑贴、A1126 无线卡、天线和机箱。比例核对请使用 [1:1 打印图](print-1to1.pdf)。

[物料表](../hardware/assembly/BOM.csv) · [贴装坐标](../hardware/assembly/positions.csv) · [电气端点](../verification/continuity.csv) · [加工与装配说明](../hardware/assembly/assembly.zh-CN.md) · [资料来源](sources.md) · [创作分工](../CREDITS.md)
