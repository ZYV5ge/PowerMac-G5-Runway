# Rebuild the board preview

The illustration shows the unpopulated v0.8 H28 PCB from each side, with the edge connector at the bottom. The rear view is flipped horizontally to show the board as seen from behind. Teal highlights surface copper under solder mask, amber indicates exposed copper, and white shows the legend. Colors are illustrative and do not specify the finish.

Use Python 3.13 with Pillow 13.0.0 and Gerbonara 1.6.3. Pass the directory containing the unpacked v0.8 Gerber and metric Excellon files.

```sh
python -m pip install Pillow==13.0.0 gerbonara==1.6.3
python tools/render.py hardware/gerber docs/board.png
```

The renderer reads both outer copper, mask and silkscreen layers, the routed board profile, and 189 plated drill positions. It checks 50 exposed edge contacts and 183 masked vias per face. This is a visual aid. Use the Gerber files for geometry and the separate print template for dimensional checks.

## Offline verification

From the project root, run `python3 tools/verify.py` with Python 3.10 or newer. It reads the X2 labels and saved connectivity tables, checks critical nets and drill data, and inspects saved ERC/DRC results. Run fresh checks in KiCad after any edits. A passing file check says nothing about original hardware fit or host voltages.
