# Sources and provenance

The starting point was an earlier Runway replica project (rev 0.3 and v0.4). This release carries forward the H28 work from v0.5 through v0.9. The maintainer credits Claude Code for the early reconstruction and OpenAI Codex for subsequent revisions and checks. The [design credits and pad comparison](../CREDITS.md) distinguish that account from observations in the PCB files. This is an independent reconstruction. It does not contain Apple manufacturing artwork. No claim is made to external material.

## Identifying the machine

- [Apple Power Mac G5 Developer Note, October 2005](https://developer.apple.com/library/archive/documentation/Hardware/Conceptual/PowerMac_G5_05Oct/Articles/PwrMacG5-0510_archi.html) describes the internal Bluetooth USB connection and shared antennas. It does not give the slot pinout.
- [Power Mac G5 Late 2005 service manual, mirror, pages 146–147](https://www.macdat.net/files/pdf/apple/servicesource/powermac_g5_late2005.pdf#page=146) shows installation. The pictured carrier is an earlier revision and cannot establish the dimensions of 820-1830-A.
- The Q63 prototype schematic, 051-6616 Rev. 24, pages 26, 94, 109 and 110, was used as a reference for signal names and possible paths. It is not a production netlist. See [the annotated slot table](../verification/slot.csv).
- [Logic board front](https://commons.wikimedia.org/wiki/File:Apple_Power_Mac_G5_(Late_2005)_-_49658009812.jpg) and [rear](https://commons.wikimedia.org/wiki/File:Apple_Power_Mac_G5_(Late_2005)_-_49657733926.jpg) are useful for following visible traces. Some runs disappear under parts or into internal layers.

## Optical references

The [Runway and A1126 photo album](https://imgur.com/a/SpImWqr) was also [shared on MorphZone](https://morph.zone/forum/hardware/14088-support-for-powermac11-2/page/2#post163609). Photo IDs in the tables are zero-based. Front views are 4, 9, 10 and 11. Rear views are 0, 7, 8 and 12. Card views are 1 and 2. The photo set may show a single specimen. Photographs and third-party drawings are linked rather than bundled.

Alignment uses the mounting features and the edge-contact array, with the rear view mirrored into front coordinates. The origin is the upper left of the board body, fingers down, X right and Y down. Add (60.08, 40.00) mm to get KiCad board coordinates. The files state which coordinate convention is in use. A bright ridge is evidence of a possible copper run, not proof of an electrical connection. The README illustration is generated from the replica's Gerbers.

## Parts and design guidance

- [Historical Kyocera 5602 series drawings, pp. 2–5](https://datasheet.octopart.com/245602040000829%2B-AVX-datasheet-12341013.pdf#page=3) and [Kyocera discontinued series sheet](https://ele.kyocera.com/sites/default/files/assets/static/discontinued/5602.pdf). The 80-position H28 candidate fits the drawing. Actual mating is open.
- [Würth 1 µF, C1–C6 in A and C6 in B](https://www.we-online.com/components/products/datasheet/885012105012.pdf), [100 nF for B only](https://www.we-online.com/components/products/datasheet/885012205037.pdf), [Yageo optional link](https://yageogroup.com/component-documentation/download/specsheet/RC0402JR-070RL).
- [Search for the original schematic and bill of materials](oem-search.zh-CN.md) covers 820-1830-A, 922-7152 and 630-7054.
- [TI differential routing](https://www.ti.com/lit/ug/sllu149e/sllu149e.pdf#page=19) and [return path guidance](https://www.ti.com/lit/an/slla414a/slla414a.pdf#page=8) inform design review. These are not Apple board specifications.
- [JLC process limits](https://www.jlc.com/portal/vtechnology.html), [domestic milling and bevel conditions](https://www.jlc.com/portal/server_guide_4110.html), [finish FAQ](https://www.jlc.com/portal/server_guide_10579.html/), [ENIG response](https://m.jlc.com/portal/q1i36038.html) and [general design article](https://jlcpcb.com/blog/pcb-gold-fingers). Confirm terms for the actual order.

These references are provided for study. See [licenses and attribution](../LICENSE.md).
