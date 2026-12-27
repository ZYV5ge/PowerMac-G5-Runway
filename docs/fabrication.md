# Fabrication and assembly review

**Prototype only.** Ask the fabricator for a CAM comparison, a proposed stack and the finished thickness at the contact area. Do not authorize automatic shortening, beveling, or substitution of a 1.6 mm board. No vendor has accepted this particular design.

## File set

Use [hardware/gerber](../hardware/gerber/) for one board. Top to bottom the plots are GTL, G1, G2 and GBL. GTS and GBS are mask, GTO and GBO are legends, GTP is top paste and GM1 is the finished outline including the key slot. The metric PTH drill file contains all 189 holes. No separate NPTH or back paste file is expected. The two inner layers are ground references.

| Feature | Design value | Confirm before ordering |
| --- | --- | --- |
| Material | FR-4, 1.00 mm nominal, 35 µm copper, 0.15 / 0.53 / 0.15 mm dielectric | Final slot fit, copper weights and impedance stack |
| Outline | 58.32 × 59.60 mm, 42.56 mm tongue and 1.15 × 5.66 mm key notch | Slot key, cutter radius and insertion face |
| Edge contacts | 50 per side, 0.80 mm pitch, 0.30 mm tip setback | Selective wear-resistant hard gold on J1, solderable finish elsewhere. Agree nickel, gold thickness and plating tie removal |
| Clearances | 0.100 mm track, about 0.103 mm minimum different-net copper clearance and 0.110 mm J2 mask web | Supplier capability and mask registration |
| Finished plated holes | 182 × 0.20, 1 × 0.30, 2 × 0.70, 2 × 2.65, 2 × 3.50 mm | J2 locator holes require 0.70 ± 0.05 mm. Confirm tolerance explicitly |
| Assembly | 7 SMT placements, 92 paste apertures | J2 coplanarity, trial paste print and solder joint quality |

### Finish and edge exceptions

The design assumes no bevel for review. The nearest via is 0.714 mm from the contact measured from the drill edge, 0.564 mm from its annulus. Some general design guides recommend 1 mm. At JLC the published ordinary milling limit of 0.20 mm alone does not guarantee acceptance. The exposed tongue is shorter than the quoted 50 mm minimum for single-board beveling. The published standard immersion-gold option is different from the requested selective hard gold. ENIG without a bevel would be an alternate low-cycle prototype requiring explicit review.

Small R1–R4 silkscreen strokes are about 0.144 mm from the pad openings and the 77/81 text is 0.80 mm high. These fall below JLC's 0.15 mm and 1.0 mm guidance. Request a proof and review any clipping. See [the supplier checklist in Chinese](jlc.zh-CN.md).

## Parts and fit

- J2 candidate **24 5602 080 031 829 H+** is a 0.4 mm pitch, 80-position receptacle. The footprint has two columns 4.50 mm apart, 1.00 × 0.23 mm lands and two locator holes. The H28 designation refers to the 2.80 mm nominal gap between mated boards. The original card plug and mating force remain unknown.
- C1 is a proposed 10 µF 0402 capacitor. C2–C6 are proposed 1 µF 0402 parts. These values are estimates. C6 belongs to the independent Bluetooth supply. The proposed 0.10 mm stencil needs trial validation.
- Use the [parts list](../hardware/assembly/BOM.csv) and [coordinates](../hardware/assembly/positions.csv) together. Confirm origin, rotation and pin 1 before machine placement. **R1–R4 are unpopulated and have no paste.** R1 and R2 affect mechanical grounding, R3 and R4 select ground for 81 and 77 respectively.
- The STEP model omits the actual A1126, housing, antenna cables, adhesive and solder. Standoff dimensions are provisional. Do not pull the card into place with screws. Check both shoulders, two antenna snaps, cable bend space, the divider and nearby DIMM.
- Check the disconnected, unpowered replica with the [worksheet](../verification/continuity.csv). Verify isolation of the two supply nets from one another and ground, plus both jumper gaps. Recheck grounding with hardware installed. Do not power up on the strength of these file checks.

[Detailed assembly notes in Chinese](../hardware/assembly/assembly.zh-CN.md) · [Sources](sources.md) · [Outstanding electrical questions](verification.md)
