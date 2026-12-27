# Reading the data

These are records of the v0.9 outputs and earlier photographic studies on unchanged copper. The columns for actual readings in [continuity.csv](continuity.csv) are intentionally blank. Read [the review](../docs/verification.md) before interpreting these tables.

- `slot.csv` and `card.csv` separate the 100 host contacts from the 80 card contacts. English net labels are shared across tables. Some measurement headings and notes are in Chinese.
- `copper.json` and `endpoints.csv` capture the logical grouping and manufacturing comparison. `barrels.csv` uses KiCad coordinates. Row 1 after the header is hole 1. Leading apostrophes protect spreadsheet cells that contain a leading plus or minus.
- `routing.csv` summarizes 56 routes. `signal-vias.csv` includes every interface signal transition. `critical-vias.csv` retains the historical optical grades. `j2-holes.csv` is a subsequent local analysis of contacts under the socket.
- `clock-usb-traces.csv` records per-segment evidence. `usb-section.csv`, `usb-profile.csv` and `usb-impedance.csv` compare the optical spacing and estimated impedance. `card-alignment.csv` varies assumed dimensions to test orientation.
- `drc.json` and `erc.json` are stored results. They are not automatically refreshed when the project changes.
