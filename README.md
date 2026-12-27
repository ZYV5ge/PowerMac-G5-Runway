# Power Mac G5 Runway

**A replacement carrier for the A1126 AirPort Extreme and Bluetooth card in the Late 2005 Power Mac G5.** This project reconstructs the missing Runway adapter, Apple 820-1830-A / 922-7152, as an editable KiCad design.

[简体中文](README.zh-CN.md) · [Schematic](docs/schematic.pdf) · [1:1 check sheets](docs/print-1to1.pdf) · [Test points](docs/test-points.html) · [Verification](docs/verification.md)

> [!WARNING]
> **v0.8 H28 is an untested prototype.** No physical fit, power-on, Wi-Fi, Bluetooth or EMC test has been completed. Keep R1–R4 unpopulated. The production logic board's Bluetooth pin assignments and supply still require measurements. Read the [open questions](docs/verification.md) before ordering or plugging anything in.

![Front and rear of the unpopulated Runway H28 board, rendered from the v0.8 manufacturing layers](docs/board.png)

## Who this is for

The A1126 combo card needs a carrier to connect to a **PowerMac11,2** logic board. If you have the card but are missing the carrier, this repository provides the design files and a way to check the fit before making a board. Compatibility with other G5 generations is outside the scope of this design.

| Part | v0.8 H28 |
| --- | --- |
| PCB | 58.32 × 59.60 mm, 4 layers, **1.00 mm** nominal finished thickness |
| J1 | 100 edge contacts, 50 per face, 0.80 mm pitch |
| J2 | 80 contacts, 0.40 mm pitch. Kyocera 24 5602 080 031 829 H+ is a candidate |
| H28 | **2.80 mm** nominal board-to-board spacing with the card mated |
| Assembly | J2 and C1–C6. Four optional links ship open in the design |

## Start here

1. Download the [v0.8 H28 prerelease](https://github.com/ZYV5ge/PowerMac-G5-Runway/releases/tag/v0.8-H28) or clone this repository. Open [runway_replica.kicad_pro](hardware/kicad/runway_replica.kicad_pro) in KiCad 9 with the neighboring libraries and models intact.
2. Print the [seven A4 pages](docs/print-1to1.pdf) at **100% / Actual size**. Check the 100 mm horizontal and 50 mm vertical bars. The reverse views already account for orientation. The sheets include Chinese labels and component identifiers.
3. Review [fabrication and assembly](docs/fabrication.md), [BOM](hardware/assembly/BOM.csv), [placements](hardware/assembly/positions.csv) and [nominal STEP assembly](hardware/assembly/assembly_mechanical.step). The [Gerbers and plated drills](hardware/gerber/) are for engineering review.
4. Save [the offline test-point viewer](docs/test-points.html) locally and open it in a browser. Use the [blank continuity worksheet](verification/continuity.csv) to record actual measurements. Check the [100-pin slot](verification/slot.csv) and [80-pin card connector](verification/card.csv) separately. Their numbering differs.

## What has been checked

The saved KiCad 9.0.2 reports contain no ERC, DRC, schematic parity or unrouted findings. Reconstruction from the manufacturing data agreed with the project for 206 endpoints in 89 electrical groups. These checks establish consistency between files. They cannot establish the connections hidden inside an original board.

The latest [clock and USB review](docs/verification.md#clock-and-usb) found a local USB spacing difference from photographs. The v0.8 copper is preserved so the measurements are reproducible. Corrections discussed in that review have **not** been applied.

Run the offline checks from the repository root with Python 3.10 or newer.

```sh
python3 tools/verify.py
```

## Help verify an original board

The most useful contributions are unpowered continuity measurements from an original 820-1830-A, connector identification, and dimensions from a matching logic board and A1126. See [how to report measurements](CONTRIBUTING.md) and [source notes](docs/sources.md).

Maintained by [@ZYV5ge](https://github.com/ZYV5ge). Independent community hardware project, unaffiliated with Apple. [Hardware under CERN-OHL-S-2.0, software under MIT, documentation under CC BY 4.0](LICENSE.md).
