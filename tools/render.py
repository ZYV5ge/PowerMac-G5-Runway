#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 ZYV5ge
"""Render two bare-board views of Runway H28 v0.8. Pass the unpacked Gerber directory."""
import argparse
from pathlib import Path
import re

from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageOps
from gerbonara.rs274x import GerberFile
from gerbonara import graphic_primitives as gp

# Nominal board coordinates in KiCad's metric plot space, with Gerber Y mirrored.
X0, Y0 = 60.08, 40.0
PX = 36
SIZE = (round(58.32 * PX), round(59.60 * PX))
OUT = (4800, 2640)


def xy(x, y):
    return round((x-X0)*PX), round((-y-Y0)*PX)


def layer(root, ext):
    (path,) = root.glob('*.'+ext)
    return GerberFile.open(path).objects


def profile(root):
    # The midpoint of each cut, including the circular tip of the key slot.
    segments = []
    for obj in layer(root, 'gm1'):
        for line in (obj.approximate(max_error=.001) if hasattr(obj, 'approximate') else [obj]):
            segments.append((xy(line.x1, line.y1), xy(line.x2, line.y2)))
    segments = [(a,b) for a,b in segments if a != b]
    chain = list(segments.pop())
    while segments:
        for i, segment in enumerate(segments):
            if chain[-1] in segment:
                chain.append(segment[1] if segment[0] == chain[-1] else segment[0])
                segments.pop(i)
                break
        else:
            raise ValueError('Unclosed board profile')
    assert chain[0] == chain[-1]
    result = Image.new('L', SIZE)
    ImageDraw.Draw(result).polygon(chain, 255)
    return result


def render(root, ext):
    plate = Image.new('L', SIZE)
    draw = ImageDraw.Draw(plate)
    for obj in layer(root, ext):
        for p in obj.to_primitives():
            v = 255 if p.polarity_dark else 0
            if isinstance(p, gp.Circle):
                draw.circle(xy(p.x, p.y), p.r * PX, v)
            elif isinstance(p, gp.Line):
                a, b = xy(p.x1, p.y1), xy(p.x2, p.y2)
                w = max(1, round(p.width*PX))
                draw.line((a, b), v, width=w)
                for end in (a, b):
                    draw.circle(end, (w-1)/2, v)
            elif isinstance(p, (gp.ArcPoly, gp.Rectangle)):
                poly = p.to_arc_poly()
                assert not any(poly.arc_centers)
                draw.polygon([xy(x, y) for x, y in poly.outline], v)
            else:
                raise ValueError(f'Unexpected {ext} primitive {p!r}')
    return plate


def drills(root):
    (path,) = root.glob('*.drl')
    txt = path.read_text()
    assert 'METRIC' in txt and 'G90' in txt
    diam = {n:float(d) for n,d in re.findall(r'^T(\d+)C([\d.]+)$', txt, re.M)}
    holes = []
    for line in txt.splitlines():
        if re.fullmatch(r'T\d+', line):
            tool = line[1:]
        elif line.startswith('X'):
            x, y = line[1:].split('Y')
            holes.append((xy(float(x),float(y)), diam[tool]))
    assert len(holes) == 189
    return holes


def board(root, rear):
    shape = profile(root)
    copper, mask, silk = [render(root, ext) for ext in
                          (('gbl','gbs','gbo') if rear else ('gtl','gts','gto'))]
    # Spot-check this revision against the original flashed pad and via locations.
    flashes = [o for o in layer(root, 'gbl' if rear else 'gtl')
               if type(o).__name__ == 'Flash']
    visible = [o for o in flashes if mask.getpixel(xy(o.x, o.y))]
    assert len(flashes) - len(visible) == 183
    assert len(visible) == (58 if rear else 158)
    assert sum(-o.y >= 96.56 for o in visible) == 50
    # KiCad mask files plot openings. Exposed material requires both mask and copper.
    exposed = ImageChops.multiply(mask, copper)
    b = Image.new('RGB', SIZE, '#054d50')
    b.paste('#168a82', mask=copper)
    b.paste('#f9c267', mask=exposed)
    b.paste('#ebfcf8', mask=silk)
    d = ImageDraw.Draw(b)
    for center, diameter in drills(root):
        if diameter < .4:
            d.circle(center, PX*diameter/2, '#07383c')
        else:
            ImageDraw.Draw(shape).circle(center, PX*diameter/2, 0)
    b.putalpha(shape)
    return ImageOps.mirror(b) if rear else b


def labels(im, x, heading, tag):
    draw = ImageDraw.Draw(im)
    end = x + SIZE[0]
    draw.text((x,156), heading, '#ecf6fb', font=ImageFont.load_default(size=80), anchor='ls')
    draw.text((end,151), tag, '#91d4cb', font=ImageFont.load_default(size=54), anchor='rs')
    draw.line((x,207,end,207), '#355360', width=3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('gerbers', type=Path)
    parser.add_argument('output', type=Path, nargs='?', default=Path('board.png'))
    args = parser.parse_args()
    im = Image.new('RGB', OUT, '#0e2130')
    for x, rear, heading, tag in [(186,False,'Front','J2   /   80 contacts'),
                                   (OUT[0]-186-SIZE[0],True,'Back','J1   /   2 x 50 fingers')]:
        b = board(args.gerbers, rear)
        labels(im, x, heading, tag)
        im.paste(b, (x,285), b)
    im = im.resize((OUT[0]//2,OUT[1]//2), Image.Resampling.LANCZOS)
    im.save(args.output, optimize=True)


if __name__ == '__main__':
    main()
