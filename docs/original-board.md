# Help document an original Runway board

[Project](../README.md) · [中文首页](../README.zh-CN.md) · [Report a reading or photo](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml) · [Printable pin maps](print-1to1.pdf)

For the **Power Mac G5 Late 2005** carrier marked **820-1830-A**. A single reading, close-up or correction is useful. Tell us the revision and the side you are looking at. Markings and component names below follow the replica. They may differ on Apple hardware.

**Please leave the parts in place.** Only check a disconnected, discharged board, separate from the computer and A1126 module. Skip any step that risks damaging the original. Do not apply power, bridge pads, remove components or force mating. Please cover serial numbers and MAC addresses before sharing photos.

![Replica front, edge contacts down. Five capacitors sit to the right of J2 and C6 is next to R1.](placement.png)

## 1. Six capacitors

Hold the board with the socket facing you and the gold fingers down. The five small bodies immediately to the right of J2 are C5, C2, C1, C3 and C4 from top to bottom. C6 is beside R1.

- Check whether the five share a supply rail and return. Is the non-ground pad of C6 separate from this bank, and does it connect to J2 pin 79?
- If you have a capacitance or LCR meter, record the **combined** value across the five if parallel and a **separate** value across C6 if isolated. Include the test frequency and level if known. If each part is already isolated, individual values are useful too. A reading taken across a parallel bank cannot identify each part.
- The replica uses six 1 µF parts in build A. Build B uses five 100 nF parts and a 1 µF C6. Neither is an Apple specification.

## 2. R1 and R2

Are both pads bare at each position, or is a component fitted? An oblique macro photo helps distinguish a dark component from solder. If accessible, note the resistance across each pair and the reading with the meter leads shorted together. A low reading alone cannot prove a resistor is fitted.

## 3. Bluetooth contacts

J1 uses **logic-board slot numbers**. J2 uses **card-socket pin numbers**. The table gives hypotheses to test on the isolated original. Please report either continuity or an open circuit. Use accessible points and skip closely spaced pins if needed.

| J1 slot | Replica finger | What to check |
| --- | --- | --- |
| 76 | F13 | Which J2 pin is connected, 75 or 73? |
| 77 | B12 | Resistance to known ground, to J2.77 and to J1 slot 43 (B29). |
| 78 | F12 | Which J2 pin is connected, 73 or 75? |
| 79 | B11 | Continuity to J2.79 and C6, and any connection to the five-capacitor rail. |
| 81 | B10 | Resistance to known ground, to slot 77 and any other accessible endpoint. |
| 80 | F11 | Ground reference to verify first, including continuity to J2.77. |

**J1 slot 77 and J2 pin 77 are different contacts.** R3 and R4 are optional links added to the replica. You do not need to find them on an original. The [two-sided pin map](print-1to1.pdf) shows both orientations. The [offline viewer](test-points.html) shows proposed connections only.

## 4. The 80-contact socket

A top and side macro of the socket, end details, logo, number or alignment features would help. If known, please give the part number and how you identified it. Our candidate is Kyocera 24 5602 080 031 829 H+. The proposed **2.80 mm** describes the gap between facing board surfaces when mated. This has yet to be measured on an original assembly. No need to mate or unmate a card for this check.

## 中文核对要点

[提交测量记录](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml) · [中文位号图](placement.zh-CN.png) · [原板照片对照](parts.zh-CN.md)

请只测已经断电、放电、与主板和无线卡分离的转接板。记录版本、板面、仪表和读数。无需拆焊、短接或强行扣合。能提供其中一项就有帮助。照片请遮住序列号和 MAC 地址。

1. 正面金手指朝下，母座右侧从上至下为 C5、C2、C1、C3、C4。先确认是否并联，再量整组总量。C6 在 R1 旁，确认分网后单独测量。若有已隔离的单件读数也欢迎提供。
2. 请分别核实 R1、R2 是否装件，尽量附斜拍近照与两端电阻。仅凭低阻读数无法判定是否装件。
3. 以上表的 80 脚为待验证的地参考。核对主板槽 76、77、78、79、81，特别是 77 对地、对槽 43 和对卡座 77 的电阻。R3、R4 为复刻新增，原板无需寻找。
4. 求母座顶面和端部侧面照片、厂标、丝印及确切料号。2.80 mm 为待核对的板间合高。
