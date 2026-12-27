# Power Mac G5 Runway 无线转接板复刻

[English](README.md) · [原理图](docs/schematic.pdf) · [1:1 打印图](docs/print-1to1.pdf) · [裸板测点图](docs/test-points.html) · [试制资料](https://github.com/ZYV5ge/PowerMac-G5-Runway/releases/tag/v0.8-H28)

这套工程面向有 A1126 无线组合卡、缺少原装转接板的 Power Mac G5 Late 2005（PowerMac11,2）用户。目标是复刻 820-1830-A / 922-7152，让原板持有人、维修者和硬件开发者可以一起核对并改进设计。

> [!WARNING]
> **v0.8 H28 是尚未实机验证的试制设计。** 尚未完成试插、上电、Wi-Fi、蓝牙或整机 EMC 测试。R1 至 R4 全部空焊。量产主板蓝牙端子和供电仍待实测。请勿直接下单装机。

![制板文件生成的正反面裸板预览](docs/board.png)

## 文件怎么用

- 用 KiCad 9 打开[工程](hardware/kicad/runway_replica.kicad_pro)。同目录保留符号、封装和模型库。只有 2.80 mm 板间合高这一版，**PCB 标称厚度为 1.00 mm**，四层，外形 58.32 × 59.60 mm。
- [七页打印核对图](docs/print-1to1.pdf)按 A4 单面、实际大小 100% 打印。核实横尺 100 mm、竖尺 50 mm，不再镜像。先检查卡座、支柱、天线扣头和机箱隔板的相对位置。
- [加工与装配说明](hardware/assembly/assembly.zh-CN.md)包含板边、定位孔、钢网与装配要求。配套提供 [BOM](hardware/assembly/BOM.csv)、[坐标](hardware/assembly/positions.csv)、[STEP](hardware/assembly/assembly_mechanical.step) 和 [Gerber 与钻带](hardware/gerber/)。
- [离线测点图](docs/test-points.html)下载后用浏览器打开。可配合 [206 端点实测表](verification/continuity.csv)、[主板 100 脚对照](verification/slot.csv)和[卡端 80 脚对照](verification/card.csv)记录结果。标题中的“实测”列留空，供测量者填写。

## 当前判断

KiCad 9.0.2 保存的 ERC、DRC、未连接和图板一致性检查均无报错。制板数据导体重建得到 206 个端点、89 组连接。文件互相一致，原装板内层接法仍有盲区。

| 项目 | 目前的依据和限制 |
| --- | --- |
| 主板蓝牙 | 76、78 暂按 D−、D+；79 独立供电，量产电压未确认。77 经 R4、81 经 R3 可选接地，默认均断开。槽 80 与卡座 J2.77 接地。 |
| 京瓷母座 | 24 5602 080 031 829 H+ 是候选。图纸吻合无法替代 A1126 公座实配。 |
| 时钟 | PCICLK 主干和换层与原照相容。CLKRUN# 控制线的 146、147 孔距约 1.60 mm，照片只能佐证孔位。 |
| USB | 正面靠近 J2 的长直段中心距为 0.360 mm，照片估计约 0.31–0.32 mm。未更改制板数据，需结合实际叠层复核。 |
| 板厂 | 硬金与沉金工艺不同。无倒角、定位孔公差、插入端退边和丝印均应审稿。[嘉立创试制核对](docs/jlc.zh-CN.md)。 |

从工程根目录运行 `python3 tools/verify.py` 可核对交付文件。详见[验证记录](docs/verification.md)和[参考资料](docs/sources.md)。

## 欢迎帮助验证

尤其需要原装板断电通断值、主板具体修订号、连接器实物料号与支柱高度。请阅读[如何提交测量结果](CONTRIBUTING.md)，隐去序列号、MAC 地址等个人信息。

项目维护者为 [@ZYV5ge](https://github.com/ZYV5ge)，独立复刻，与苹果公司无隶属关系。硬件采用 CERN-OHL-S-2.0，允许商用。对外提供改版成品时，须按许可证向接收者提供相应完整设计源文件或告知其获取位置。软件采用 MIT，文档采用 CC BY 4.0。[完整许可说明](LICENSE.md)
