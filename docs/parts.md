# Runway assembly and original parts

[Project home](../README.md) · [简体中文](parts.zh-CN.md) · [Original front](https://i.imgur.com/OChKQ7b.jpg) · [Original rear](https://i.imgur.com/DJJLsti.jpg) · [Download 3D model (GLB)](runway-h28.glb) · [Mechanical STEP](../hardware/assembly/assembly_mechanical.step)

**Power Mac G5 Late 2005 · 820-1830-A · v0.9 H28**  
The replica has seven planned placements on the front, J2 and C1–C6. **Leave R1–R4 empty.** The six original capacitances and the factory population of R1 and R2 remain unknown. For unpowered review only. Fit and function have yet to be tested.

![Complete front assembly of the adapter with the socket, six capacitors and two posts](assembly.png)

## Original and replica, part by part

Hold the adapter front up with the fingers down. The [board marking](https://i.imgur.com/OChKQ7b.jpg) reads 820-1830-A. The [parts listing](https://www.macpartstore.com/product/922-7152-runway-card-power-mac-g5-late-2005-820-1830-a-630-7054/) cross-references 922-7152 and 630-7054. The [service manual, p. 146](https://www.macdat.net/files/pdf/apple/servicesource/powermac_g5_late2005.pdf#page=146) shows an earlier revision. The Q63 host schematic cannot establish the production adapter's BOM.

| Reference and location | Evidence on the original 820-1830-A | v0.9 H28 build A |
| --- | --- | --- |
| C5 · first down the right of J2 | Body visible, value unknown | 1 µF, main rail |
| C2 · second | Body visible, value unknown | 1 µF, main rail |
| C1 · third | Body visible, value unknown, see dates below | **1 µF**, main rail |
| C3 · fourth | Body visible, value unknown | 1 µF, main rail |
| C4 · fifth | Body visible, value unknown | 1 µF, main rail |
| C6 · left of R1 | Body visible, value unknown | 1 µF, separate Bluetooth rail at J2.79 |
| R1 · right of C6 | Two highlights, body and resistance unresolved | Empty, GND ↔ SDF2 |
| R2 · by upper right mount Z2 | Two highlights, body and resistance unresolved | Empty, SDF2 ↔ CHASSIS_Z2 |
| R3, R4 · lower left | Added for this replica, original grounding unknown | Both empty, optional paths to ground for J1 slots 81 and 77 respectively |
| J2 · A1126 socket | Two rows of leads, exact part unidentified | Kyocera 24 5602 080 031 829 H+ candidate, 80 contacts at 0.40 mm, mating untested |
| SDF1, SDF2 · posts | Locations visible, shoulders, tails and threads unverified | Two simplified posts for 2.80 mm board spacing |
| Z1, Z2 · top mounts | Both locations visible | Two Ø3.50 mm finished holes, fasteners to check |
| Black patch below SDF1 | Present, material and thickness unknown | Reserve space to check antenna clearance |
| J1 · edge fingers | Split contact rows on both faces | 50 per face, provisional 1.00 mm PCB, finish and edge under review |

![Socket detail with five capacitors to its right, C6, R1 and SDF2 to its lower left](components.png)

A uses six [Würth 885012105012](https://www.we-online.com/components/products/datasheet/885012105012.pdf) 1 µF 10 V X5R ±20% capacitors. [B](../hardware/assembly/alternate-B/README.md) substitutes [885012205037](https://www.we-online.com/components/products/datasheet/885012205037.pdf) 100 nF 16 V X7R ±10% at C1–C5 only. Both use EIA 0402 lands.

## Can the original capacitances be identified?

The 10 µF discussed below was the v0.8 trial choice. It is absent from both v0.9 variants.

**No factory parts list, carrier schematic or credible set of isolated measurements was located for these six positions.** The photos support the placements. Body colour cannot give capacitance. The date matters for C1.

- [Taiyo Yuden's October 2006 announcement](https://www.yuden.co.jp/en/news/category/upload/061002en.pdf) described 4.7 µF in EIA 0402 (metric 1005, 1.0 × 0.5 mm) as an industry first. Its earlier 10 µF part used the larger EIA 0603 case.
- [ET News in December 2007](https://www.etnews.com/200712050201) reported Samsung Electro-Mechanics' development of a 10 µF ceramic capacitor in metric 1005.

If C1 was an **EIA 0402 fitted in 2005**, a factory value of 10 µF is highly unlikely. The visible ceramic band at C1 looks similar in width to the other five in four views. A larger package, a later build or rework would change the inference. This evidence cannot identify a replacement value or validate performance of the replica.

## Were R1 and R2 fitted?

The [photo album](https://imgur.com/a/SpImWqr) was shared on [MorphZone](https://morph.zone/forum/hardware/14088-support-for-powermac11-2/page/2#post163609). Four angles may show one physical board. Each site has bright ends. There is no consistently discernible body spanning the gap or readable marking. Bare tinned pads fit this appearance, as could a dark, unmarked part. **Neither factory omission nor a 0 Ω link is confirmed.**

| View, zero-based | R1 centre x, y | R2 centre x, y | C6 centre x, y |
| --- | --- | --- | --- |
| [4](https://i.imgur.com/OChKQ7b.jpg) | 1408, 1641 | 2137, 410 | 1284, 1643 |
| [9](https://i.imgur.com/gCEP8XQ.jpg) | 2329, 2240 | 3304, 584 | 2157, 2238 |
| [10](https://i.imgur.com/iEKgmHf.jpg) | 2163, 2219 | 3154, 475 | 1982, 2219 |
| [11](https://i.imgur.com/rfAuAZ0.jpg) | 2171, 2186 | 3165, 437 | 1988, 2185 |

Pixels run right and down from the top left of each full image. [All 32 observations](part-observations.csv) include centres for each part, source URLs and SHA-256 digests.

<details>
<summary>How to check the pixel readings</summary>

Register the mounting features and fingers, then project the midpoint between the two solder highlights in board coordinates back to the original image. spot_spacing_px is the separation of the highlights in pixels. The centre window is 0.18 × 0.25 mm. The two end windows are 0.20 × 0.24 mm at ±0.50 mm. Each level is the mean of three channel medians in RGB, from 0 to 255. Both ends were brighter than the centre for all eight resistor observations. Shadows and glare prevent a reliable decision by brightness.

band40, band50 and band60 are apparent widths of the ceramic-coloured band. For each 0.01 mm vertical step, take the median red minus blue of the nearest source pixels at horizontal offsets −0.09 to +0.09 mm in 0.02 mm steps. Measure the continuous span around the centre exceeding or equalling 40%, 50% or 60% of its central value. At 50%, C1 spans about 0.46–0.51 mm across views. The full range across all thresholds and parts is about 0.38–0.58 mm. Perspective, height and glare affect the result. The sampling step does not establish precision or a physical package size.

</details>

## What would resolve this?

1. Disconnect the original adapter from all power, the host, A1126 and chassis. Photograph the revision and both resistor sites from above and at a low angle under magnification. Look for a raised body. Record pad-to-pad resistance and shorted probe resistance. Exclude parallel paths through posts, chassis or copper. A continuity beep cannot identify a 0 Ω part.
2. In the replica C1–C5 share a rail and total a nominal 5 µF in A or 0.5 µF in B. A combined reading cannot resolve five values. C6 has its own rail. Check the original topology first. Where rework is permitted, a qualified technician can isolate at least one end of each part and record individual LCR readings, test frequency, AC level and DC bias. Allow for tolerance and ageing. [Capacitance measurement reference](https://www.keysight.com/blogs/en/tech/educ/capacitance-measurement)
3. [Report a measurement](https://github.com/ZYV5ge/PowerMac-G5-Runway/issues/new?template=measurement.yml) with the revision, reference and test conditions. Omit serial numbers and MAC addresses. Oblique macro photos alone are useful if the board must remain intact.

## Placement, bare PCB and rear assembly

![Green capacitor sites and four empty resistor sites in orange](placement.png)

R1 and R2 were marked DNP in the early v0.3 and v0.4 replica schematics. v0.5 removed their four stencil apertures while retaining the copper pads. v0.9 has 92 paste apertures, 80 for J2 and 12 for the six capacitors. The rear has no SMT placements.

![Unpopulated front and rear from the Gerbers](board.png)
![Assembled rear showing the post tails and edge contacts](underside.png)

The renders combine the PCB, six capacitors, J2 and posts from the [mechanical STEP](../hardware/assembly/assembly_mechanical.step) with [Gerber artwork](../hardware/gerber/). Download the [GLB](runway-h28.glb) and rotate it in a glTF 2.0 viewer. Colours, contacts and posts are illustrative. Solder, threads, fasteners, the black patch, the separate A1126 card, antennas and chassis are omitted. Use the [1:1 print sheets](print-1to1.pdf) for scale checks.

[BOM](../hardware/assembly/BOM.csv) · [Placements](../hardware/assembly/positions.csv) · [Electrical endpoints](../verification/continuity.csv) · [Fabrication notes](fabrication.md) · [Sources](sources.md) · [Credits](../CREDITS.md)
