# Help verify a board · 欢迎提交实测结果

Use the [measurement form](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml) for observations or [open a general issue](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new) for other questions. English and Chinese are both welcome.

[提交实测表单](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml) · [其他问题](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new)

Start with the [illustrated original-board checklist](docs/original-board.md) for C1–C6, R1/R2, the Bluetooth pins and J2. Partial observations are welcome.

原装板请参看[断电实测图表](docs/original-board.md)，欢迎只填写能核实的项目。

Include the exact board revision. Original hardware measurements are especially valuable.

| Record / 记录 | Include / 内容 |
| --- | --- |
| Specimen / 样品 | Original 820-1830-A, a different revision, or a replica with version and fabrication stack. 主板型号、卡号、转接板版本。 |
| Method / 方法 | Instrument, units, uncertainty and which side faces you. 测量工具、单位、误差和观察方向。 |
| Electrical / 电气 | With power removed and boards separated, record both endpoints, resistance and comparison to a known ground. 断电分板后记录两端编号、阻值及对照地。 |
| Mechanical / 机械 | Connector marks, standoff shoulders, hole spacing, finished tongue thickness and contact position. 实测母座、柱高、孔距、板舌厚度与触点位置。 |
| Result / 结论 | Separate direct observations from inference. Mark unknowns. 区分实测、推断和未确认项。 |

High priority checks are original continuity at slots 76–81, whether 77 is related to 43, identification of the card-side plug and independent measurement of the long USB run. Do not bridge pins, apply voltage or force a connector for a report. Never publish serial numbers, MAC addresses or photos without permission.

特别欢迎核对 76 至 81 脚、77 与 43 的关系、卡端公座及 USB 线距。不要为了提交报告而短接、通电或强行扣合。请遮挡序列号与 MAC 地址，只上传可公开的照片。

For design proposals, identify the source revision, include the reason and measurement evidence, and attach fresh KiCad ERC/DRC results. Regenerate all affected plots, manufacturing tables and print checks. Run `python3 tools/verify.py` on the v0.9 reference first. Identify the expected changes for later revisions. Contribute only material you can share under the applicable [project licenses](LICENSE.md).
