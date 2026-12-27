# Runway v0.9 H28 · 备选 B

**默认装 A。只有明确选 B 时才使用本目录。** 两套共用一份四层 PCB、同一钢网和相同贴片坐标。每块板只选一对 BOM 和坐标文件。禁止将两个 BOM 相加。

| 方案 | C1、C2、C3、C4、C5 各装 | C6 装 | 成对使用 |
| --- | --- | --- | --- |
| A 主装 | 1 µF | 1 µF | [BOM.csv](../BOM.csv) 和 [positions.csv](../positions.csv) |
| B 备选 | 0.1 µF，即 100 nF | 1 µF | [BOM-B.csv](BOM-B.csv) 和 [positions-B.csv](positions-B.csv) |

- 1 µF 用 [Würth 885012105012](https://www.we-online.com/components/products/datasheet/885012105012.pdf)，10 V，X5R，±20%。
- 0.1 µF 用 [Würth 885012205037](https://www.we-online.com/components/products/datasheet/885012205037.pdf)，16 V，X7R，±10%。
- 两者均为英制 0402，公制 1005，匹配同一对 0.50 × 0.50 mm 焊盘。注意 DC 偏压、温度、老化和实际有效容量。
- J2 右侧从上到下为 C5、C2、C1、C3、C4。C6 单独位于 R1 左侧，接卡座 J2.79 的供电。R1 至 R4 两套都不装。
- 主工程、原理图 PDF、STEP 和 GLB 均以 A 为默认。B 的坐标直接从检验用副本导出。两种数值都没有取得原板 BOM 或原件隔离实测确认。

**Build B only.** Pair BOM-B.csv with positions-B.csv. Populate 100 nF at C1–C5 and 1 µF at C6. Same board, same stencil, same XY. Leave R1–R4 open in both builds. The default KiCad project represents A. Fit and electrical operation remain untested.
