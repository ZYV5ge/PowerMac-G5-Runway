# What v0.9 verifies

This is an engineering review of the **H28** revision. No sample has been powered or fitted. The original carrier, the reconstructed design and the host logic board are three different sources of evidence.

## File checks

| Check | Result | Evidence |
| --- | --- | --- |
| KiCad 9.0.2 | No saved ERC or DRC violations, no unconnected items or schematic mismatches | [ERC](../verification/erc.json), [DRC](../verification/drc.json) |
| Fabrication output | 4 copper layers, 189 plated holes including 183 vias, 92 top paste apertures | [Holes](../verification/barrels.csv), [layer files](../hardware/gerber/) |
| Connectivity | 206 endpoints across 89 groups, including 26 singletons. Two optical fiducials excluded | [Expected nets](../verification/copper.json), [reconstructed groups](../verification/endpoints.csv) |
| Regeneration | Saved fills and a fresh refill both reproduced 10 plots plus the drill file after excluding dates | [Release checks](../tools/README.md) |

The v0.9 review reconstructed conductors from plots and plated drills. The included Python check compares the saved tables, X2 attributes, coordinates, drills, optional links and saved reports. It does not repeat the full reconstruction or invoke KiCad. Rerun ERC, DRC, schematic parity and CAM review whenever you change the project.

Build A and the temporary B variant passed ERC, DRC and schematic parity. Both reproduced the same plots, drill data and placement coordinates. See the [v0.9 review](review.zh-CN.md) for simulation assumptions, DFM flags and measurements still needed. The photo studies below were carried forward after verifying unchanged conductors and drills.

## Clock and USB

The original photos support the main paths and transition positions, with short bends, some glare and hidden runs under J2. Neither the assignment of internal copper nor signal polarity follows from a photograph.

| Signal in this project | Slot → J2 | Transition holes from J1 | Track length, excluding barrels | Nearest GND distances in order |
| --- | --- | --- | --- | --- |
| PCICLK | 4 → 39 | 185, 131 | 39.536 mm | 0.717, 0.759 mm |
| CLKRUN# | 43 → 4 | 71, 110, 146 | 43.264 mm | 0.846, 0.788, 1.600 mm |
| USB_BT_P | 78 → 73 | 9, 47 | 36.866 mm | 0.761, 0.760 mm |
| USB_BT_N | 76 → 75 | 8, 45 | 37.417 mm | 0.761, 0.760 mm |

Hole IDs are one-based rows of [barrels.csv](../verification/barrels.csv), including mechanical holes. The [four-path comparison](../verification/clock-usb-traces.csv) covers 59 segments. Nineteen short segments and two runs under J2 could not be judged independently. Image numbers refer to the [photo sources](sources.md). Several photos may be of the same board.

The 33 MHz PCI clock and active-low clock control are distinct. The 1 mm return-via warning is on **CLKRUN#**, near 146. [Local alignment](../verification/j2-holes.csv) supports a 1.60–1.62 mm spacing between 146 and 147 in four rear views. Only the reconstruction establishes GND at 147. Ground holes 7, 41, 49, 115 and 140 were added in earlier replica revisions and lack reliable optical matches. Do not remove them solely to match a photo. The local analysis supersedes the older photo grades in [critical-vias.csv](../verification/critical-vias.csv).

**USB discrepancy.** On the front straight run near J2, the design pitch is 0.360 mm. Three readings of four photographs suggest about 0.31–0.32 mm. See [cross sections](../verification/usb-section.csv) and [profile correlations](../verification/usb-profile.csv). The rear diagonal is about 0.317 mm in the design. Under the nominal geometry, a 2D odd-mode estimate gives 96.8 Ω for the front and 91.0 Ω for the rear. A proposed 0.312 mm front pitch gives about 90.2 Ω with 0.15 mm outer dielectric, but only about 84 Ω at 0.12 mm. See [sensitivity table](../verification/usb-impedance.csv). This estimate omits connectors, vias, adjacent nets and etch profiles. Obtain the intended fabrication stack before changing the spacing. The proposal is not in the Gerbers.

## EMC screening

A heuristic checker reported 7 errors, 22 warnings and 14 information items, scoring 0/100. The score is a rule penalty, not a lab measurement or failure probability.

- Three adjacent-signal-layer flags relied on KiCad layer classifications. All 985 routed segments are on the outer layers. The two inner layers have matching main ground pours connected by 68 ground vias.
- One reference-plane flag is on the mechanical Z2 network. R2 is normally open. Measure chassis continuity again after fitting hardware.
- One return-via flag points to CLKRUN# hole 146. Two differential-pair flags follow directly from changing layers. The four USB transitions each have a ground via within 0.762 mm.
- An independent [full count](../verification/signal-vias.csv) found 56 of 88 signal vias across 42 of 56 interface networks farther than 1 mm from the nearest ground via. This geometric threshold alone does not establish return inductance. [Per-net lengths and gaps](../verification/routing.csv) include separate front and back lengths.

## Open questions

| Logic-board slot | v0.9 destination | Remaining check |
| --- | --- | --- |
| 76 / 78 | J1.F13 to J2.75 / J1.F12 to J2.73 | Proposed D− / D+. Trace both paths independently to known host-side endpoints |
| 77 | J1.B12 to R4.1 only | Determine whether 77 can be tied to ground. Check for a relationship to slot 43 |
| 79 | J1.B11 to J2.79 and C6.1 | Independent supply, nominal 3.3 V in this model. Production voltage and timing unknown |
| 80 | J1.F11 to ground including J2.77 | Reference for continuity checks. J2.80 is ROM_CS# |
| 81 | J1.B10 to R3.1 only | Production purpose unresolved. Keep open |

The Q63 prototype marks the pair as reserved for USB without assigning polarity to individual contacts. The production images are consistent with the proposed routing via the RE208 / RE209 area, with parts of both paths hidden. Do not use a continuity beep as permission to fit a jumper.

Two card photos under 54 alignment variations support the orientation. Median connector-center mismatch was 0.161 mm and reversed mounting moved the center by about 43 mm. This [sensitivity study](../verification/card-alignment.csv) cannot set production tolerances. Confirm the plug, standoffs, slot thickness, antenna snaps and chassis fit on real hardware.

After independent electrical and mechanical validation, the outstanding functional tests include device enumeration, simultaneous Wi-Fi and Bluetooth transfers, sleep/wake, signal integrity and system emissions. Please [share measurements](../CONTRIBUTING.md) with the board revisions.
