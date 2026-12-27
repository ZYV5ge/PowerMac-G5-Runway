# Design history

## [v0.9 H28](https://github.com/ZYV5ge/PowerMac-G5-Runway/releases/tag/v0.9-H28) · untested engineering sample

- Default A fits six 1 µF MLCCs. Alternate B keeps C6 at 1 µF and fits 100 nF at C1–C5. The [two builds](hardware/assembly/alternate-B/README.md) share one PCB. Neither has been verified on Apple hardware.
- Replaced the v0.8 trial 10 µF at C1. Updated the schematic, both legends, package drawing, six identical body envelopes, two assembly lists and placement exports, views, 1:1 sheets and measurement instructions.
- Rechecked KiCad, plotted copper, drill connectivity, power models and assembly. The previous nine fabrication files outside the two legends are geometrically unchanged. [Review](docs/review.zh-CN.md).

## Community documentation

- Credit [ZYV5ge, Claude Code and OpenAI Codex](CREDITS.md) and compare the v0.4 and v0.8 H28 interface assignments.
- Add a [measurement form](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml) and bilingual navigation for card owners, original-board owners and designers.
- The [v0.8 H28 release](https://github.com/ZYV5ge/PowerMac-G5-Runway/releases/tag/v0.8-H28) retains its original files and checksums. The board design is unchanged.

## v0.8 H28 · first public prototype

- Shifted the Z2 rear contact and mask 0.25 mm in X without moving its hole.
- Adjusted AD10 near AD4, removed two redundant trace stubs and moved fiducial labels.
- Reserved placement space below SDF1 for the antenna area.
- Preserved the v0.7 connectivity. The later USB spacing comparison and vendor review are documented only. No board has been tested.

## Earlier engineering revisions

- v0.7 added the R4 option for slot 77. R3 for slot 81 remains independent.
- v0.6 narrowed the mechanical study to H28 and added return vias.
- v0.5 and earlier were development baselines. No earlier Gerbers or alternative stack heights are supplied here.
