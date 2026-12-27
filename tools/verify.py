#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 ZYV5ge
"""Offline consistency checks for Runway v0.9 H28. Python 3.10+, standard library.

Reads the checked-in KiCad 9 text, X2 pad labels, drill coordinates and saved
reports. No CAD execution, connectivity extraction or hardware tests are run.
This reader deliberately targets the export format of this snapshot.
"""
import csv
import json
import re
import sys
from collections import Counter
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAD = ROOT / "hardware/kicad"
FAB = ROOT / "hardware/gerber"
ASM = ROOT / "hardware/assembly"
DATA = ROOT / "verification"
FITTED = {"C1", "C2", "C3", "C4", "C5", "C6", "J2"}
OPEN = {"R1", "R2", "R3", "R4"}
LAYERS = {
    "gtl": "Copper,L1,Top", "g1": "Copper,L2,Inr",
    "g2": "Copper,L3,Inr", "gbl": "Copper,L4,Bot",
    "gts": "Soldermask,Top", "gbs": "Soldermask,Bot",
    "gto": "Legend,Top", "gbo": "Legend,Bot",
    "gtp": "Paste,Top", "gm1": "Profile,NP",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))[1:]


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def check_project():
    required = ["fp-lib-table", "sym-lib-table", "runway.kicad_sym",
                "runway_replica.kicad_pro", "runway_replica.kicad_dru"]
    pcb = (CAD / "runway_replica.kicad_pcb").read_text(encoding="utf-8")
    sch = (CAD / "runway_replica.kicad_sch").read_text(encoding="utf-8")
    for text in pcb, sch:
        require('(rev "0.9-H28")' in text, "Unexpected project revision")
    require(re.search(r'\(general\s+\(thickness 1(?:\.0+)?\)', pcb), "Expected 1 mm PCB")
    for name in re.findall(r'\(footprint "runway:([^"]+)"', pcb):
        required.append("runway.pretty/" + name + ".kicad_mod")
    required.extend(re.findall(r'\(model "\$\{KIPRJMOD\}/([^"]+)"', pcb))
    for name in required:
        require((CAD / name).stat().st_size, f"Empty project file: {name}")
    for i in range(1, 7):
        ref = f"C{i}"
        key = f'(property "Reference" "{ref}"'
        fp = next(block for block in pcb.split('\n\t(footprint ') if key in block)
        part = next(block for block in sch.split('(symbol (lib_id ') if key in block)
        require(all('(property "Value" "1uF"' in block for block in (fp, part)), ref + " value")
        require('(property "MPN" "885012105012"' in part and '885012105012.pdf' in part, ref + " part")
        require('models/MLCC_1UF.step' in fp and 'MLCC_10' not in fp, ref + " model")
        require(ref + ".1" in load("copper.json")["+3V3_BT" if i == 6 else "+3V3"], ref + " supply")
        require(ref + ".2" in load("copper.json")["GND"], ref + " return")
    for ref in OPEN:
        key = f'(property "Reference" "{ref}"'
        block = next((s for s in pcb.split('\n\t(footprint ') if key in s), "")
        require(re.search(r'\(attr [^)]*\bdnp\b', block) and "F.Paste" not in block,
                f"{ref} must be DNP with no paste")
        symbol = next((s for s in sch.split('(symbol (lib_id ') if key in s), "")
        require("(dnp yes)" in symbol, f"{ref} must be DNP in schematic")
    drc, erc = load("drc.json"), load("erc.json")
    for field in "violations unconnected_items schematic_parity".split():
        require(drc[field] == [], f"Saved DRC report: {field}")
    require(erc["sheets"] and all(s["violations"] == [] for s in erc["sheets"]),
            "Check saved ERC report")
    print("OK  Local project resources, revision, saved ERC/DRC and parity reports")


def check_endpoints():
    groups = load("copper.json")
    nets = {pin: net for net, pins in groups.items() for pin in pins}
    require(len(groups) == 89 and len(nets) == sum(map(len, groups.values())) == 206,
            "Expected 206 unique endpoints in 89 groups")
    for net, pins in {
        "PCICLK": {"J1.F49", "J2.39"}, "CLKRUN#": {"J1.B29", "J2.4"},
        "USB_BT_N": {"J1.F13", "J2.75"}, "USB_BT_P": {"J1.F12", "J2.73"},
        "SLOT77": {"J1.B12", "R4.1"}, "SLOT81": {"J1.B10", "R3.1"},
        "+3V3_BT": {"J1.B11", "J2.79", "C6.1"},
    }.items():
        require(set(groups[net]) == pins, f"Unexpected group: {net}")
    require({"J1.F11", "J2.77", "R3.2", "R4.2"} <= set(groups["GND"]), "Ground mapping")
    expected = {}
    for pin, declared, extracted, members, count, layers, xy in rows(DATA / "endpoints.csv"):
        net = nets[pin]
        require(pin not in expected and declared.lstrip("'") == extracted.lstrip("'") == net,
                f"Inconsistent endpoint: {pin}")
        require(sorted(groups[net]) == sorted(members.split()) and len(groups[net]) == int(count),
                f"Group membership: {pin}")
        expected[pin] = {tuple(map(D, pair.split("/"))) for pair in xy.split(";")}
    require(expected.keys() == nets.keys(), "Incomplete endpoint table")
    return nets, expected


def read_exports():
    files = {p.suffix[1:]: p for p in FAB.glob("runway_replica-*")}
    require(set(files) == set(LAYERS) | {"drl"} and len(list(FAB.glob("runway_replica-*"))) == 11,
            "Expected 10 Gerber layers and one drill file")
    data = {ext: path.read_text(encoding="ascii") for ext, path in files.items()}
    for ext, function in LAYERS.items():
        for token in (f"%TF.FileFunction,{function}*%", "%FSLAX46Y46*%", "%MOMM*%", "M02*"):
            require(token in data[ext].splitlines(), f"{ext}: missing {token}")
    return data


def flashes(text):
    pin = net = None
    for line in text.splitlines():
        if line == "%TD*%":
            pin = net = None
        elif line.startswith("%TO.P,"):
            part, number = line[6:-2].split(",")
            pin = f"{part}.{number}" if number else None  # unnumbered fiducials
        elif line.startswith("%TO.N,"):
            net = line[6:-2]
        elif line.endswith("D03*"):
            m = re.fullmatch(r"X(\d+)Y-(\d+)D03\*", line)
            require(m, f"Unexpected flash: {line}")
            yield pin, net, tuple(D(v) / 1_000_000 for v in m.groups())


def check_copper(data, nets, expected):
    found = {pin: set() for pin in expected}
    for side, ext in (("F", "gtl"), ("B", "gbl")):
        fingers = set()
        for pin, net, point in flashes(data[ext]):
            if pin is None:
                continue
            ref, number = pin.split(".")
            if net == f"unconnected-({ref}-Pad{number})":
                net = f"NC:{pin}"
            require(net == nets[pin], f"{ext}: X2 net mismatch for {pin}")
            found[pin].add(point)
            if ref == "J1":
                fingers.add(number)
        require(fingers == {side + str(i) for i in range(1, 51)}, f"{ext}: finger numbering")
    require(found == expected, "X2 copper pad coordinates differ from endpoint table")
    print("OK  206 endpoints, 89 groups, X2 pad labels, coordinates and 100 fingers")


def check_assembly(data, expected):
    require((ASM / "assembly_mechanical.step").stat().st_size, "Empty STEP assembly")
    positions = rows(ASM / "positions.csv")
    require(Counter(row[0] for row in positions) == Counter(FITTED), "Unexpected placements")
    for ref in OPEN | FITTED:
        entries = [row for row in rows(ASM / "BOM.csv") if ref in row[1].split()]
        require(len(entries) == 1, f"BOM reference count: {ref}")
        row = entries[0]
        if ref in OPEN:
            require(int(row[2]) == 0 and "DNP" in row[-1].upper(), f"BOM DNP: {ref}")
        else:
            require(int(row[2]) == len(row[1].split()), f"BOM quantity: {ref}")
    other = ASM / "alternate-B"
    for build, place, bom in [("A", positions, rows(ASM / "BOM.csv")),
                              ("B", rows(other / "positions-B.csv"), rows(other / "BOM-B.csv"))]:
        require(len(place) == len(positions), "Variant placement count")
        for a, b in zip(positions, place):
            ref = a[0]
            require(ref == b[0] and a[2:] == b[2:], ref + " placement changed")
            if ref == "J2":
                require(a == b, "J2 changed")
                continue
            sub = build == "B" and ref != "C6"
            mpn, val = ("885012205037", "100nF") if sub else ("885012105012", "1uF")
            matches = [r for r in bom if ref in r[1].split()]
            require(b[1] == val and len(matches) == 1 and mpn in matches[0][3]
                    and int(matches[0][2]) == len(matches[0][1].split()), build + " BOM " + ref)
        require([r for r in bom if r[0] != "MLCC"] == [r for r in rows(ASM / "BOM.csv")
                if r[0] != "MLCC"], build + " non-MLCC lines")
    print("OK  Build A and B assignments, matched parts, positions and power rails")
    pads = [xy for pin, points in expected.items() if pin.split(".")[0] in FITTED
            and pin.split(".")[1].isdigit() for xy in points]
    paste = [xy for _, _, xy in flashes(data["gtp"])]
    require(len(pads) == 92 and Counter(pads) == Counter(paste), "Paste pattern mismatch")
    print("OK  7 SMT placements, 92 paste flashes, R1-R4 left open")


def check_drills(text):
    tools, holes, diameter = {}, [], None
    for mode in ("G90", "METRIC", "; #@! TF.FileFunction,Plated,1,4,PTH", "M30"):
        require(mode in text.splitlines(), f"Missing drill declaration: {mode}")
    for line in text.splitlines():
        if m := re.fullmatch(r"(T\d+)C([\d.]+)", line):
            tools[m[1]] = D(m[2])
        elif line.startswith("T"):
            diameter = tools[line]
        elif line.startswith(("X", "Y")):
            m = re.fullmatch(r"X([\d.]+)Y-([\d.]+)", line)
            require(m and diameter, f"Unexpected drill hit: {line}")
            holes.append((D(m[1]), D(m[2]), diameter))
    table = rows(DATA / "barrels.csv")
    require(len(set(holes)) == len(holes) == 189 and sum(r[3] == "via" for r in table) == 183,
            "Expected 183 vias and 6 mechanical holes")
    require(sorted(holes) == sorted(tuple(map(D, r[:3])) for r in table),
            "Excellon coordinates or diameters differ from barrel table")
    print("OK  Four copper layers and all 189 plated holes")


def main():
    check_project()
    nets, expected = check_endpoints()
    data = read_exports()
    check_copper(data, nets, expected)
    check_assembly(data, expected)
    check_drills(data["drl"])
    print("File checks only. Re-run KiCad ERC/DRC after edits. Hardware remains untested.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, IndexError, csv.Error) as error:
        sys.exit(f"FAILED: {error}")
