# Power Mac G5 Runway

[简体中文](README.zh-CN.md) · [Download v0.9 H28](https://github.com/ZYV5ge/PowerMac-G5-Runway/releases/tag/v0.9-H28) · [v0.9 review (中文)](docs/review.zh-CN.md) · [OEM records (中文)](docs/oem-search.zh-CN.md) · [Schematic](docs/schematic.pdf) · [1:1 print sheets](docs/print-1to1.pdf) · [Report a measurement](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml)

Have an **A1126 AirPort Extreme / Bluetooth card** but no adapter? This project reconstructs the **820-1830-A / 922-7152** carrier that fits between the card and a **Late 2005 Power Mac G5** (PowerMac11,2) logic board.

**Led by [ZYV5ge](https://github.com/ZYV5ge)** · Created with [Claude Code](https://github.com/claude) and [OpenAI Codex](https://github.com/codex) · [Design credits](CREDITS.md)

> [!WARNING]
> **Untested prototype. For unpowered review only.** Keep R1–R4 unpopulated. The Bluetooth supply, USB polarity and connector fit still need physical measurements. No system or EMC tests have been run.

[**Original vs replica**](docs/parts.md) · [Placement drawing](docs/placement.png) · [Bare PCB](docs/board.png) · [Rear view](docs/underside.png) · [3D model (GLB)](docs/runway-h28.glb) · [STEP](hardware/assembly/assembly_mechanical.step)

![Assembled v0.9 H28 carrier with the socket, six capacitors and two posts](docs/assembly.png)

**Have an original 820-1830-A?** A single measurement or photo can help. See the [unpowered checks for C1–C6, R1/R2, Bluetooth and J2](docs/original-board.md) and the [measurement form](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml). Please leave parts in place.

## What goes on the board?

The carrier has **seven SMT placements** on the front. J2 takes the A1126. Beside it sit C5, C2, C1, C3 and C4, in that order from the top. C6 sits beside R1 on the separate Bluetooth supply. The rear has no SMT parts.

![Capacitor and resistor placement, front side](docs/placement.png)

**v0.9 H28 engineering sample.** [Build A](hardware/assembly/BOM.csv) uses six 1 µF capacitors. [Alternate B](hardware/assembly/alternate-B/README.md) changes C1–C5 to 100 nF each and keeps C6 at 1 µF. Use one matched BOM and placement list per build. [Original values and R1/R2 population](docs/parts.md) remain unverified.

<details>
<summary>See the bare PCB, socket detail and assembled rear</summary>

![Front and rear of the unpopulated Runway H28 board, rendered from the v0.9 manufacturing layers](docs/board.png)

![J2, the five main rail capacitors and C6 beside R1](docs/components.png)

![Rear of the assembled replica](docs/underside.png)

</details>

## Start with your hardware

| What you have | Where to start |
| --- | --- |
| An A1126 or a Late 2005 G5 | Print [seven A4 sheets](docs/print-1to1.pdf) at **100%**, without mirroring. Check the 100 mm and 50 mm rulers before comparing the connector, posts and antenna clearance. |
| An original Runway adapter | Save the [test-point viewer](docs/test-points.html) locally. Record the [unpowered readings](verification/continuity.csv) and [share your results](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml). J1 slot numbers differ from J2 pin numbers. |
| A KiCad workstation | Extract the [KiCad package](https://github.com/ZYV5ge/PowerMac-G5-Runway/releases/tag/v0.9-H28). Open [the project](hardware/kicad/runway_replica.kicad_pro) in KiCad 9 with the local libraries and models intact. |
| A fabrication or assembly question | Read the [CAM review](docs/fabrication.md) alongside the [BOM](hardware/assembly/BOM.csv), [placements](hardware/assembly/positions.csv), [STEP](hardware/assembly/assembly_mechanical.step) and [Gerbers](hardware/gerber/). |

## Target and dimensions

Compatibility with other generations of Power Mac G5 has not been assessed.

| Part | v0.9 H28 |
| --- | --- |
| PCB | 58.32 × 59.60 mm, 4 layers, **1.00 mm** nominal finished thickness |
| J1 | 100 edge contacts, 50 per face, 0.80 mm pitch |
| J2 | 80 contacts, 0.40 mm pitch. Kyocera 24 5602 080 031 829 H+ is a candidate |
| H28 | **2.80 mm** nominal board-to-board spacing with the card mated |
| Assembly | J2 and C1–C6. Four optional links ship open in the design |

## What still needs an original board

| Design assumption | Evidence needed |
| --- | --- |
| J1 slots 76 and 78 carry Bluetooth USB. Slot 79 has its own supply. | Verify polarity and power routing on the production board. The supply name in KiCad is provisional. |
| Slots 77 and 81 are isolated by default. | Check each contact against known ground and check 77 against 43. **J2.77 is a separate card-side ground.** |
| J2 and the posts locate the A1126 at 2.80 mm. | Identify the actual plug and check the shoulder heights, edge thickness and case clearance. |

See the [slot map](verification/slot.csv), [card map](verification/card.csv) and [design changes](CREDITS.md). The priority is an original 820-1830-A measured with the card and host disconnected.

## What has been checked

The saved KiCad 9.0.2 reports contain no ERC, DRC, schematic parity or unrouted findings. Reconstruction from the manufacturing data agreed with the project for 206 endpoints in 89 electrical groups. These checks establish consistency between files. They cannot establish the connections hidden inside an original board.

The latest [clock and USB review](docs/verification.md#clock-and-usb) found a local USB spacing difference from photographs. The v0.8 copper is preserved so the measurements are reproducible. Corrections discussed in that review have **not** been applied.

Run the offline checks from the repository root with Python 3.10 or newer.

```sh
python3 tools/verify.py
```

## Contribute and reuse

[Measurement guide](CONTRIBUTING.md) · [Source notes](docs/sources.md) · [Revision history](CHANGELOG.md) · [Design credits](CREDITS.md)

Independent community project, unaffiliated with Apple. [Hardware under CERN-OHL-S-2.0, software under MIT, documentation under CC BY 4.0](LICENSE.md).
