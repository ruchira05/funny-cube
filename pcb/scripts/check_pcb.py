"""Check the carrier board's GND islands: each must hold a frame-bonded brass pad.

The carrier is single-sided, so GND comes in several copper islands that are joined
through the brass frame (pads M1-M4 and GND-D carry wires W16-W19 and W34 to it).
KiCad's DRC reports the island-to-island links as "unconnected"; this script shows
that every island has its own frame pad, so those reports are expected.

Run with KiCad's Python:  .../python3 pcb/scripts/check_pcb.py
"""
import os
import sys

import pcbnew as P

FRAME = {'TP11': 'M1', 'TP12': 'M2', 'TP13': 'M3', 'TP14': 'M4', 'TP24': 'GND-D'}
NAMES = {'TP7': 'GND-B', 'TP8': 'GND-F1', 'TP9': 'GND-F2'}

board = P.LoadBoard(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'carrier.kicad_pcb'))
board.BuildConnectivity()
conn = board.GetConnectivity()
gnd = board.FindNet('/GND').GetNetCode()

pads = [p for p in board.GetPads() if p.GetNetCode() == gnd]
items = pads + [t for t in board.GetTracks() if t.GetNetCode() == gnd]


def key(i):
    return i.m_Uuid.AsString()      # SWIG hands out a new proxy per call, so id() won't do


parent = {key(i): key(i) for i in items}


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def join(a, b):
    parent[find(a)] = find(b)


# pads and tracks: KiCad's connectivity, ignoring the zone (one zone object spans every island)
for it in items:
    for other in conn.GetConnectedItems(it):
        if key(other) in parent:
            join(key(it), key(other))

# each filled outline of the GND zone is its own node; join what overlaps it
shapes = {}
for it in items:
    ps = P.SHAPE_POLY_SET()
    it.TransformShapeToPolygon(ps, P.F_Cu, 0, P.FromMM(0.005), P.ERROR_INSIDE)
    shapes[key(it)] = ps
for z in board.Zones():
    if z.GetNetCode() != gnd:
        continue
    fills = z.GetFilledPolysList(P.F_Cu)
    for n in range(fills.OutlineCount()):
        node = f'fill{n}'
        parent[node] = node
        outline = P.SHAPE_POLY_SET()
        outline.AddOutline(fills.Outline(n))
        for k, ps in shapes.items():
            hit = P.SHAPE_POLY_SET(ps)
            hit.BooleanIntersection(outline)
            if hit.Area() > 0:
                join(k, node)

islands = {}
for p in pads:
    islands.setdefault(find(key(p)), []).append(p)


def label(p):
    ref = p.GetParentFootprint().GetReference()
    return FRAME.get(ref) or NAMES.get(ref) or f'{ref}.{p.GetNumber()}'


bad = 0
for n, members in enumerate(sorted(islands.values(), key=len, reverse=True), 1):
    refs = sorted(label(p) for p in members)
    frame = [p for p in members if p.GetParentFootprint().GetReference() in FRAME]
    ok = 'ok' if frame else 'NO FRAME PAD'
    bad += not frame
    print(f'island {n}: {ok:12s} {", ".join(refs)}')
print('every GND island is bonded to the frame' if not bad else f'{bad} island(s) float')
sys.exit(1 if bad else 0)
