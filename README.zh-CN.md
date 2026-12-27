# Power Mac G5 Runway 无线转接板复刻

[English](README.md) · [下载 v0.9 H28](https://github.com/ZYV5ge/PowerMac-G5-Runway/releases/tag/v0.9-H28) · [v0.9 核查报告](docs/review.zh-CN.md) · [原厂图纸检索](docs/oem-search.zh-CN.md) · [原理图](docs/schematic.pdf) · [1:1 打印图](docs/print-1to1.pdf) · [提交实测结果](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml)

手上有 **A1126 无线组合卡**，却缺少连接主板的转接板？本项目复刻 **Power Mac G5 Late 2005**（PowerMac11,2）使用的 Runway 转接板，目标板号为 **820-1830-A / 922-7152**。

**[ZYV5ge](https://github.com/ZYV5ge) 发起并维护** · [Claude Code](https://github.com/claude) 和 [OpenAI Codex](https://github.com/codex) 参与创作 · [分工与版本对照](CREDITS.md)

> [!WARNING]
> **v0.9 H28 尚未实机验证，目前只供断电核对。** R1 至 R4 全部空焊。蓝牙供电、USB 极性和连接器配合仍待实测。尚未试插、上电或进行无线功能与整机 EMC 测试。

[**原装板和复刻板逐件对照**](docs/parts.zh-CN.md) · [元器件装配图](docs/placement.zh-CN.png) · [正反面裸板](docs/board.png) · [装配背面](docs/underside.png) · [三维模型 GLB](docs/runway-h28.glb) · [STEP](hardware/assembly/assembly_mechanical.step)

![v0.9 H28 转接板完整装配效果，含母座、六颗电容和两根支柱](docs/assembly.png)

**手上有原装 820-1830-A 吗？** 欢迎提供一项读数或一张照片。见[电容、电阻、蓝牙和母座的断电核对清单](docs/original-board.md)及[实测表单](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml)。无需拆焊。

## 板上装什么

正面共 **7 件贴片元器件**。J2 用来连接 A1126。母座右侧从上到下依次是 C5、C2、C1、C3、C4。C6 在 R1 左边，接蓝牙独立电源。背面不贴件。

![正面装配图，标出六颗电容和四组空焊盘](docs/placement.zh-CN.png)

**v0.9 H28 工程版只维护一份 PCB。** [主方案 A](hardware/assembly/BOM.csv)用六颗 1 µF。[备选 B](hardware/assembly/alternate-B/README.md)仅把 C1–C5 换成各 0.1 µF，C6 仍为 1 µF。两套物料和坐标分别配对使用。原装容量及 R1、R2 的装配状态尚待确认。见[原装板逐件对照](docs/parts.zh-CN.md)。

<details>
<summary>展开查看正反面裸板图、母座局部及装配背面</summary>

![由制板数据绘制的正反面裸板预览](docs/board.png)

![J2 局部与六颗电容](docs/components.png)

![复刻板装配背面](docs/underside.png)

</details>

## 按手头的设备选择资料

| 手头有 | 建议从这里开始 |
| --- | --- |
| A1126 卡或 Late 2005 主机 | [七页核对图](docs/print-1to1.pdf)按 A4 单面、100% 实际大小打印，无需再镜像。确认横尺 100 mm、竖尺 50 mm 后，再核对连接器、支柱和天线空间。 |
| 原装 Runway 转接板 | 下载[测点图](docs/test-points.html)后用浏览器打开。断电分板，填写 [206 端点实测表](verification/continuity.csv)，通过[测量表单](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml)分享结果。 |
| KiCad 9 | 解压 [v0.9 下载包](https://github.com/ZYV5ge/PowerMac-G5-Runway/releases/tag/v0.9-H28)，打开[工程](hardware/kicad/runway_replica.kicad_pro)。保留同目录的符号、封装和模型库。 |
| 板厂或装配条件 | 先看[加工与装配说明](hardware/assembly/assembly.zh-CN.md)，配合 [BOM](hardware/assembly/BOM.csv)、[坐标](hardware/assembly/positions.csv)、[STEP](hardware/assembly/assembly_mechanical.step) 和 [Gerber 与钻带](hardware/gerber/)复核工艺。 |

## 规格和验证进度

仅提供 H28。**板间合高为 2.80 mm，PCB 标称厚度为 1.00 mm。** 四层板，外形 58.32 × 59.60 mm。请分清 [J1 主板侧 100 个触点](verification/slot.csv)和 [J2 卡侧 80 个端子](verification/card.csv)。例如 J1 的 77 脚默认悬空，J2 的 77 脚接地。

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

尤其需要原装板 77、81 对地和 77 对 43 的断电阻值、主板修订号、连接器实物料号与支柱高度。请阅读[如何提交测量结果](CONTRIBUTING.md)，隐去序列号、MAC 地址等个人信息。

[创作来源](CREDITS.md) · [版本历史](CHANGELOG.md) · [实测反馈](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml)

本项目为独立复刻，与苹果公司无隶属关系。硬件采用 CERN-OHL-S-2.0，允许商用。对外提供改版成品时，须按许可证向接收者提供相应完整设计源文件或告知其获取位置。软件采用 MIT，文档采用 CC BY 4.0。[完整许可说明](LICENSE.md)
