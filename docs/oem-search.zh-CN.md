# Runway 820-1830-A 原厂资料查证

**结论**　公开资料能核对 Power Mac G5 Late 2005 的转接板身份、安装和主板侧参考电路。未找到可核验的 820-1830-A 本板原厂原理图、对应 051 图号、板级点位图（boardview）、网表或逐件物料表。未公开或未被索引的资料仍可能存在。v0.9 附带的原理图是复刻设计。

## 核查依据

| 资料 | 可以核实的内容 | 使用限制 |
|---|---|---|
| [Apple 2005 年 10 月开发说明](https://developer.apple.com/library/archive/documentation/Hardware/Conceptual/PowerMac_G5_05Oct/Articles/PwrMacG5-0510_archi.html) | PowerMac11,2 的无线组合卡、共用天线及蓝牙 USB 通路 | 没有转接板逐脚网表 |
| [Apple Service Source，2006-01-13 版，第 45–47 页](https://www.macdat.net/files/pdf/apple/servicesource/powermac_g5_late2005.pdf#page=45)、[第 145–147 页](https://www.macdat.net/files/pdf/apple/servicesource/powermac_g5_late2005.pdf#page=145)、[第 149 页](https://www.macdat.net/files/pdf/apple/servicesource/powermac_g5_late2005.pdf#page=149)、[第 154 页](https://www.macdat.net/files/pdf/apple/servicesource/powermac_g5_late2005.pdf#page=154) | 拆装、整机爆炸图和主板插座位置。661-3692 标作 Combo Card。另见[另一版手册第 54 页](https://www.informaticanapoli.it/download/MANUALI/APPLE/powermac_g5_late2005.pdf#page=54) | 示意照片可见 820-1830-03，不能当作 A 版元件清单。第 154 页只有连接器位置 |
| Q63-schematic.pdf，051-6616 Rev.24，PDF 第 1、94、110、129–130 页 | 标题栏为 Q63 MLB PROTO 1，板号 820-1628。图纸 121 的 JC100 旁装 CC100 10 µF，CC102、CC103 各 0.1 µF，CC101 标不装。图纸 143 的 JE350 是独立蓝牙口。索引可复核这些位号 | CC100 等属于主板。原型 JC100 第 79 脚标 NC，不能用 JE350 直接代换量产插槽 |
| [Mac Part Store](https://www.macpartstore.com/product/922-7152-runway-card-power-mac-g5-late-2005-820-1830-a-630-7054/) 和 [1-bit rainbow](https://www.1bitrainbow.com/parts-store.php?cPath=872_63_212_P1996&page=4) | 两处均将 922-7152 对应到 820-1830-A，前者还列出 630-7054 | 整件目录没有电容值和电阻装配信息 |
| [MorphZone 第 39 帖](https://morph.zone/forum/hardware/14088-support-for-powermac11-2/page/2#post163609)及[对应相册](https://imgur.com/a/SpImWqr)，[正面](https://i.imgur.com/OChKQ7b.jpg)和[背面](https://i.imgur.com/u87hfgt.jpg) | 目标板号、器件分布、两面可见铜路 | 不能读出六颗容量、内层通断或确定 R1、R2 是否装件 |
| [FCC BCGA1126 公开清单](https://fccid.io/BCGA1126) | 包含 Schematics 和 Block Diagram 两项元数据 | 申报对象为 A1126 无线卡，不能用这两个目录项认定转接板原理图已公开 |

## 检索边界及装配结论

查找 820-1830-A、820-1830-03、922-7152、630-7054、Runway、Q63、A1126 与 schematic、051、boardview、BOM、pinout、原理图、点位图的组合。核对了 [MacDat 苹果原理图目录](https://macdat.net/repair/apple_schematics.php)及[原图文件列表](https://www.macdat.net/files/pdf/apple/schematics/apple/)，并交叉检索维修论坛与复刻资料。未将本项目自己的图纸、同类接口设计或需要登录且无法查看正文的条目计作原厂证据。

v0.9 主装为 C1–C6 各 1 µF。备选仅把 C1–C5 改为各 0.1 µF，C6 保持 1 µF。两种方案都是待试验的复刻选值。若能取得原装转接板，先脱离主板和无线卡，在断电下核对五颗是否同网及 C6 是否独立，再量主电源组总量和 C6。整组电容值不能唯一确定五颗各自的标称值。

核对版本的 SHA-256 可用于区分同名文档。

- Service Source，156 页，2006-01-13，`3a4d9bcbc046a295f5139eb12cbb7e50f9fb843a52e52d7b4a36fc130fbb6a2a`
- Q63-schematic.pdf，133 页，`6fceb3194fefd8049d6e6434a36192781c4f256eda5a2ea6ff92cdda94780ab4`
