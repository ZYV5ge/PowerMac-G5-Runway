# Runway · design credits / 创作来源

[Project home](README.md) · [中文首页](README.zh-CN.md) · [Revision history](CHANGELOG.md) · [External references](docs/sources.md)

| Contributor | Work on this design | 创作分工 |
| --- | --- | --- |
| [@ZYV5ge](https://github.com/ZYV5ge) | Project lead and maintainer. Selected the Late 2005 target and H28 variant, supplied the early project and directed the revisions and release. | 发起并维护项目，提供早期工程，确定目标机型、合高方案、修订方向和发布许可。 |
| [Claude Code](https://github.com/claude) · [Anthropic](https://github.com/anthropics) | AI-assisted design work on the early Runway reconstruction, including the v0.4 KiCad layout and preliminary pin mapping. | 参与早期复刻，形成 v0.4 KiCad 布局与初版引脚映射。 |
| [Codex](https://github.com/codex) · [OpenAI](https://github.com/openai) | AI-assisted engineering on v0.5 through v0.9 H28, including layout revisions, photo comparisons, file checks, test-point tools and publication. | 参与 v0.5 至 v0.9 H28 修订、照片比对、文件核查、测点工具和公开资料整理。 |

The maintainer supplied the project history for the early design. The first public Git snapshot was v0.8 H28. Earlier work took place before the repository existed. These credits describe the design process. No vendor endorsement, independent certification or physical test is claimed.

早期贡献依据维护者提供的工程和交接记录整理。GitHub 首次公开的是 v0.8 H28，提交人数无法体现建库前的工作。以上署名说明创作过程，未取得厂商背书或硬件认证，也未完成实机验证。

## What carried forward / 版本对照

The table compares pad assignments in two KiCad PCB files. The slot numbers use the [Runway cross-reference](verification/slot.csv). The assignments describe **replicas**. An original adapter and a production logic board still need independent measurements.

下表按 [J1 端子表](verification/slot.csv) 对照两代复刻工程的焊盘网络。两版定义相同的地方也需要实测原板和量产主板。

| Slot · J1 pad | v0.4 | v0.8 H28 |
| --- | --- | --- |
| 76 · F13 | USB_BT_N | USB_BT_N → J2.75 |
| 77 · B12 | GND | SLOT77 → R4.1, open / 空焊 |
| 78 · F12 | USB_BT_P | USB_BT_P → J2.73 |
| 79 · B11 | +3V3_BT | +3V3_BT → J2.79, C6.1 |
| 80 · F11 | GND | GND, including J2.77 |
| 81 · B10 | GND | SLOT81 → R3.1, open / 空焊 |

**Leave R1–R4 unpopulated.** The USB polarity and supply name are working assumptions. [Read the outstanding checks](docs/verification.md#open-questions) before using these files.

**R1 至 R4 均留空。** 旧版把 77、81 接地不能证明原板如此连接。79 的网络名也不能证明量产主板的供电电压。

<details>
<summary>PCB file fingerprints · 板文件 SHA-256</summary>

These values identify the original board files, before opening or saving them in another editor. They apply to the uncompressed PCB files only.

| Source | SHA-256 |
| --- | --- |
| v0.4 input, archived by the maintainer | `25db74e58af34049ea1fa2601a6e4e6cbd8f9221bddbc52095896acecf434776` |
| [v0.8 H28 published PCB](https://github.com/ZYV5ge/PowerMac-G5-Runway/blob/v0.8-H28/hardware/kicad/runway_replica.kicad_pcb) | `db8ea65bce9fede9d28e4417a45d961dc45fcfcc4167565c643899f2057f6342` |

</details>

For reuse and redistribution, see [license scope and notices](LICENSE.md). External photographs, schematics and component drawings belong to their respective owners.
