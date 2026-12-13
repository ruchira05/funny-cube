"""Generate the carrier PCB (pcb/carrier.kicad_pcb) from the schematic netlist.

Run with KiCad's own Python (it has the pcbnew module):

  /Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 \
      pcb/scripts/make_pcb.py [--force]

Single-sided board, copper on the FRONT (the side facing the display). Everything
is placed in the plan's coordinates (PCB-PLAN.md section 1), looking at the copper:

  u = 0..60.26 mm from the board's bottom edge (screen bottom), up the screen
  v = 0..44.36 mm from the far-end edge, toward the port (USB-C) end

KiCad's front view shows the board the same way: +v to the right, +u up.
All placements and traces are hand-planned below (no autorouter). Part positions
of the SuperMini pins and the FPC tail are provisional until Phase 0 measurements.
"""
import math
import os
import subprocess
import sys

import pcbnew as P

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from sexpr import parse, find_all, find  # noqa: E402

LIB = 'funny-cube'
W_BOARD, H_BOARD = 44.36, 60.26          # v extent, u extent
OX, OY = 100.0, 100.0                    # sheet position of the far-end / top corner


def XY(u, v):
    return P.VECTOR2I_MM(OX + v, OY + H_BOARD - u)


def mm(x):
    return P.FromMM(x)


# ------------------------------------------------------------------ netlist

def load_netlist():
    net_path = os.path.join(PCB, 'carrier.net')
    subprocess.run(['kicad-cli', 'sch', 'export', 'netlist', '--format', 'kicadsexpr',
                    os.path.join(PCB, 'carrier.kicad_sch'), '-o', net_path],
                   check=True, capture_output=True)
    doc = parse(open(net_path).read())
    os.remove(net_path)
    comps = {}
    for c in find_all(find(doc, 'components'), 'comp'):
        fields = {}
        for f in find_all(find(c, 'fields') or [], 'field'):
            name = find(f, 'name')[1]
            if len(f) > 2 and name not in ('Footprint', 'Datasheet', 'Description'):
                fields[str(name)] = str(f[2])
        comps[find(c, 'ref')[1]] = dict(
            value=find(c, 'value')[1],
            footprint=find(c, 'footprint')[1] if find(c, 'footprint') else '',
            uuid=str(find(c, 'tstamps')[1]), fields=fields)
    pins = {}
    for n in find_all(find(doc, 'nets'), 'net'):
        name = find(n, 'name')[1]
        for node in find_all(n, 'node'):
            pins[(find(node, 'ref')[1], find(node, 'pin')[1])] = name
    return comps, pins


# ------------------------------------------------------------------ footprints

def pad(fp, num, kind, shape, size, pos, drill=None):
    p = P.PAD(fp)
    p.SetNumber(num)
    p.SetShape({'rect': P.PAD_SHAPE_RECT, 'circle': P.PAD_SHAPE_CIRCLE,
                'roundrect': P.PAD_SHAPE_ROUNDRECT, 'oval': P.PAD_SHAPE_OVAL}[shape])
    if shape == 'roundrect':
        p.SetRoundRectRadiusRatio(0.2)
    p.SetSize(P.VECTOR2I_MM(*size))
    if kind == 'smd':
        p.SetAttribute(P.PAD_ATTRIB_SMD)
        ls = P.LSET(); ls.AddLayer(P.F_Cu); ls.AddLayer(P.F_Mask)
        p.SetLayerSet(ls)
    else:
        p.SetAttribute(P.PAD_ATTRIB_PTH)
        p.SetLayerSet(P.PAD.PTHMask())
        p.SetDrillSize(P.VECTOR2I_MM(drill, drill))
    p.SetFPRelativePosition(P.VECTOR2I_MM(*pos))
    fp.Add(p)
    return p


def rect(fp, layer, x0, y0, x1, y1, width=0.1):
    s = P.PCB_SHAPE(fp, P.SHAPE_T_RECT)
    s.SetStart(P.VECTOR2I_MM(x0, y0)); s.SetEnd(P.VECTOR2I_MM(x1, y1))
    s.SetLayer(layer); s.SetWidth(mm(width))
    fp.Add(s)


def circle(fp, layer, r, width):
    s = P.PCB_SHAPE(fp, P.SHAPE_T_CIRCLE)
    s.SetCenter(P.VECTOR2I_MM(0, 0)); s.SetEnd(P.VECTOR2I_MM(r, 0))
    s.SetLayer(layer); s.SetWidth(mm(width))
    fp.Add(s)


def new_fp(board, name, ref, value, body, round_body=False, back=False):
    fp = P.FOOTPRINT(board)
    fp.SetFPID(P.LIB_ID(LIB, name))
    fp.SetReference(ref); fp.SetValue(value)
    for t in (fp.Reference(), fp.Value()):
        t.SetLayer(P.F_Fab); t.SetTextSize(P.VECTOR2I_MM(0.8, 0.8)); t.SetTextThickness(mm(0.12))
    fp.Value().SetVisible(False)
    x0, y0, x1, y1 = body
    fab, crt = (P.B_Fab, P.B_CrtYd) if back else (P.F_Fab, P.F_CrtYd)
    if round_body:
        circle(fp, fab, x1, 0.1)
        circle(fp, crt, x1 + 0.25, 0.05)
    else:
        rect(fp, fab, x0, y0, x1, y1)
        rect(fp, crt, x0 - 0.25, y0 - 0.25, x1 + 0.25, y1 + 0.25, 0.05)
    return fp


def fp_two(board, name, ref, value, pitch, psize, body):
    fp = new_fp(board, name, ref, value, body)
    pad(fp, '1', 'smd', 'roundrect', psize, (-pitch / 2, 0))
    pad(fp, '2', 'smd', 'roundrect', psize, (pitch / 2, 0))
    return fp


def fp_r1206(board, ref, value):
    return fp_two(board, 'R_1206_Hand', ref, value, 3.2, (1.6, 1.8), (-2.4, -0.9, 2.4, 0.9))


def fp_c1206(board, ref, value):
    return fp_two(board, 'C_1206_Hand', ref, value, 3.2, (1.6, 1.8), (-2.4, -0.9, 2.4, 0.9))


def fp_c0805(board, ref, value):
    return fp_two(board, 'C_0805_Hand', ref, value, 2.0, (1.0, 1.3), (-1.5, -0.65, 1.5, 0.65))


def fp_sot23(board, ref, value):
    fp = new_fp(board, 'SOT-23_Hand', ref, value, (-1.5, -1.75, 1.5, 1.75))
    pad(fp, '1', 'smd', 'roundrect', (0.9, 1.2), (-0.95, 1.1))   # gate
    pad(fp, '2', 'smd', 'roundrect', (0.9, 1.2), (0.95, 1.1))    # source
    pad(fp, '3', 'smd', 'roundrect', (0.9, 1.2), (0.0, -1.1))    # drain
    return fp


def fp_brass(board, ref, value, d=2.2, hole=1.0):
    fp = new_fp(board, 'BrassPad_D2.2_H1.0', ref, value, (-d / 2, -d / 2, d / 2, d / 2), round_body=True)
    pad(fp, '1', 'pth', 'circle', (d, d), (0, 0), hole)
    return fp


def fp_lap(board, ref, value, name, w, h):
    fp = new_fp(board, name, ref, value, (-w / 2, -h / 2, w / 2, h / 2))
    pad(fp, '1', 'smd', 'rect', (w, h), (0, 0))
    return fp


def fp_c9(board, ref, value):
    # radial electrolytic standing on the BACK, legs through two holes; + is the square pad
    fp = new_fp(board, 'CP_Radial_Holes_P2.5', ref, value, (-3.15, -3.15, 3.15, 3.15), round_body=True, back=True)
    rect(fp, P.F_CrtYd, -2.4, -1.15, 2.4, 1.15, 0.05)
    pad(fp, '1', 'pth', 'rect', (1.8, 1.8), (-1.25, 0), 0.9)
    pad(fp, '2', 'pth', 'circle', (1.8, 1.8), (1.25, 0), 0.9)
    return fp


SM_PIN0_V, SM_PITCH = 42.9, 2.54          # first pin (USB-C end) and pitch, both rows
SM_TOP_U, SM_BOT_U = 49.88, 32.38         # pad centres: 2.5 mm pads, 1 mm past the module edge
SM_C = (41.13, SM_PIN0_V - 4 * SM_PITCH)  # footprint anchor (u, v)


def fp_supermini(board, ref, value):
    cu, cv = SM_C
    body = (21.84 - cv, -(50.13 - cu), 44.36 - cv, -(32.13 - cu))
    fp = new_fp(board, 'SuperMini_Carrier', ref, value, body)
    for k in range(9):
        lx = SM_PIN0_V - SM_PITCH * k - cv
        pad(fp, str(1 + k), 'smd', 'rect', (1.6, 2.5), (lx, -(SM_TOP_U - cu)))      # TX, RX, IO1..IO7
        pad(fp, str(18 - k), 'smd', 'rect', (1.6, 2.5), (lx, -(SM_BOT_U - cu)))     # 5V, GND, 3V3, IO13..IO8
    # antenna end and USB-C marks
    rect(fp, P.F_Fab, body[0], body[1], body[0] + 4.0, body[3], 0.05)
    rect(fp, P.F_Fab, body[2] - 7.3, -4.5, body[2] + 0.8, 4.5, 0.1)
    return fp


FPC_U = 7.0                                # pad centre; pads 0.6 x 3.0 at 1.0 mm pitch


def fpc_v(n):
    return 15.5 + n


def fp_fpc(board, ref, value):
    fp = new_fp(board, 'FPC10_P1.0_Lap', ref, value, (-5.3, -1.6, 5.3, 1.6))
    for n in range(1, 11):
        pad(fp, str(n), 'smd', 'rect', (0.6, 3.0), (fpc_v(n) - 21.0, 0))
    return fp


# ------------------------------------------------------------------ placement (u, v)

def place(fp, u, v, deg=0.0):
    fp.SetPosition(XY(u, v))
    fp.SetOrientationDegrees(deg)


def place2(fp, p1, p2):
    """Two-pin part with pad 1 at p1 and pad 2 at p2, both (u, v)."""
    (u1, v1), (u2, v2) = p1, p2
    deg = math.degrees(math.atan2(u2 - u1, v2 - v1))   # +u is up the screen (-y)
    place(fp, (u1 + u2) / 2, (v1 + v2) / 2, deg)
    got = fp.FindPadByNumber('1').GetPosition()
    want = XY(u1, v1)
    if abs(got.x - want.x) + abs(got.y - want.y) > mm(0.05):
        place(fp, (u1 + u2) / 2, (v1 + v2) / 2, deg + 180)


TWO_PIN = {   # ref: (pad 1, pad 2)
    'R1': ((10.0, 28.5), (10.0, 31.7)),        # BL_K (from FPC K) -> BL_D (Q1 drain)
    'R2': ((15.4, 35.3), (15.4, 32.1)),        # BL_PWM -> GND
    'C16': ((10.1, 23.8), (13.3, 23.8)),       # 3V3 (FPC VCC) -> GND
    'R4': ((3.1, 20.9), (3.1, 17.7)),          # 3V3 -> LCD_RST
    'C13': ((3.1, 15.6), (3.1, 12.4)),         # LCD_RST -> GND
    'C10': ((18.0, 38.4), (18.0, 41.6)),       # 3V3 -> GND
    'R10': ((58.8, 40.2), (58.8, 37.0)),       # VSW -> VBAT_SENSE
    'R11': ((58.8, 34.8), (58.8, 31.6)),       # VBAT_SENSE -> GND
    'C11': ((56.6, 37.6), (56.6, 35.6)),       # VBAT_SENSE -> GND (0805)
    'R12': ((19.13, 5.6), (19.13, 8.8)),       # 5V -> USB_SENSE
    'R13': ((16.9, 8.8), (13.7, 8.8)),         # USB_SENSE -> GND
    'R21': ((52.0, 22.58), (55.2, 22.58)),     # LED1 -> LED1_A
    'R22': ((52.0, 25.12), (55.2, 25.12)),
    'R23': ((52.0, 27.66), (55.2, 27.66)),
    'R24': ((52.0, 30.2), (55.2, 30.2)),
}

PADS = {      # brass / lap pads: ref -> (u, v)
    'TP4': (58.6, 42.7),     # VSW      <- W9 buck-boost VIN
    'TP5': (19.13, 2.86),    # 5V       <- W5 TP5000 IN+
    'TP6': (26.0, 37.82),    # 3V3-U    <- W11 buck-boost VOUT
    'TP7': (13.13, 40.6),    # GND-B    <- W4 protection board P-
    'TP8': (22.13, 2.86),    # GND-F1   <- W6 TP5000 IN-
    'TP9': (38.13, 2.86),    # GND-F2   <- W7 TP5000 BAT-
    'TP11': (5.0, 6.0),      # M1 -> W16 frame
    'TP12': (58.66, 6.36),   # M2 -> W17 frame
    'TP13': (5.0, 40.7),     # M3 -> W18 frame
    'TP14': (55.6, 33.0),    # M4 -> W19 frame
    'TP15': (55.9, 40.3),    # SDA      <- W14
    'TP16': (53.3, 42.5),    # SCL      <- W13
    'TP17': (29.0, 37.82),   # 3V3-S    <- W12 SHT30 VIN
    'TP22': (53.4, 35.0),    # ACC-INT  <- W32
    'TP24': (18.0, 30.0),    # GND-D -> W34 frame (grounds Q1, R2, C16)
    'TP18': (58.7, 12.36),   # L1 lap pads <- W20..W23
    'TP19': (58.7, 18.36),
    'TP20': (58.7, 24.36),
    'TP21': (58.7, 29.4),
    'TP23': (52.3, 32.74),   # IO3 spare (lap pad on the pin)
}
C9_PLUS, C9_MINUS = (23.0, 40.0), (20.5, 40.0)
Q1_C = (12.0, 34.6)

# ------------------------------------------------------------------ traces: (net, width, [(u, v), ...])

def sm(pin_k, top):
    return (SM_TOP_U if top else SM_BOT_U, SM_PIN0_V - SM_PITCH * pin_k)


def lane(k, fpc_n, v_turn_u, width=0.5):
    """Display lane from bottom-row pin k to FPC pad: along u at pin level, 45 deg, then the 1 mm fan."""
    u_p, v_p = sm(k, False)
    v_f = fpc_v(fpc_n)
    u1 = v_turn_u + (v_p - v_f)
    return [(width, [(u_p, v_p), (u1, v_p), (v_turn_u, v_f)]), (0.5, [(v_turn_u, v_f), (FPC_U, v_f)])]


TRACKS = []


def T(net, width, pts):
    TRACKS.append((net, width, pts))


def build_tracks():
    # display: SCK, DC, CS, MOSI in FPC order (no crossings)
    for k, n, ut, net in ((7, 3, 15.8, 'LCD_SCK'), (6, 4, 15.2, 'LCD_DC'), (5, 5, 14.6, 'LCD_CS'), (4, 6, 14.0, 'LCD_MOSI')):
        for w, pts in lane(k, n, ut):
            T(net, w, pts)
    # 3V3: pin -> along the band edge -> down the outer (bottom-edge) side to R4; stubs
    p3 = sm(2, False)
    T('3V3', 1.0, [p3, (3.1, p3[1]), (3.1, 20.9)])
    T('3V3', 1.4, [(3.1, 24.0), (6.0, 24.0)])                   # FPC VCC + A outer ends
    for u, v in (C9_PLUS, (18.0, 38.4)):
        T('3V3', 0.8, [(u, v), (u, p3[1])])
    T('3V3', 0.5, [(FPC_U + 0.5, fpc_v(8)), (10.1, fpc_v(8))])    # VCC inner end -> C16
    # backlight: IO13 -> R2/Q1 gate; Q1 drain -> R1 -> K
    T('BL_PWM', 0.6, [sm(3, False), (15.4, sm(3, False)[1]), (13.1, 35.55)])
    T('BL_D', 0.6, [(10.9, 34.6), (10.0, 31.7)])
    T('BL_K', 0.5, [(10.0, 28.5), (10.0, fpc_v(10)), (FPC_U, fpc_v(10))])
    # reset: FPC pin 2 outer end -> R4 / C13
    T('LCD_RST', 0.4, [(FPC_U - 1.0, fpc_v(2)), (3.1, fpc_v(2)), (3.1, 15.6)])
    # USB sense: IO8 -> down beside the lanes -> R12/R13
    p8 = sm(8, False)
    T('USB_SENSE', 0.6, [p8, (21.5, p8[1]), (21.5, 8.8), (19.13, 8.8)])
    T('USB_SENSE', 0.6, [(19.13, 8.8), (16.9, 8.8)])
    # 5V: pad (far end) -> along the far edge -> bottom edge -> port edge -> SuperMini 5V pin
    T('5V', 0.6, [(19.13, 2.86), (19.13, 5.6)])
    T('5V', 1.0, [(19.13, 2.86), (19.13, 1.1), (1.1, 1.1), (1.1, 43.3)])
    T('5V', 0.8, [(1.1, 43.3), (31.6, 43.3)])
    # GND: island inside the 3V3 loop -> GND-D (W34 to the frame)
    T('GND', 0.6, [(13.1, 33.65), (13.1, 32.1), (15.4, 32.1), (18.0, 30.0)])
    T('GND', 0.6, [(13.3, 23.8), (18.0, 30.0)])
    # GND: port-corner island (U1 GND, C9-, C10, GND-B, M3)
    T('GND', 0.6, [sm(1, False), (26.5, sm(1, False)[1]), (25.0, 41.9), (18.0, 41.9), (13.13, 40.6), (5.0, 40.7)])
    T('GND', 0.6, [C9_MINUS, (C9_MINUS[0], 41.9)])
    # GND: FPC pin 1 -> C13 -> M1
    T('GND', 0.6, [(FPC_U, fpc_v(1)), (FPC_U, 12.4), (3.1, 12.4), (3.1, 8.0), (5.0, 6.0)])
    # GND: M4 (W19 to the frame) -> R11, C11
    T('GND', 0.6, [(55.6, 33.0), (57.0, 31.6), (58.8, 31.6)])
    T('GND', 0.6, [(55.6, 33.0), (56.6, 34.0), (56.6, 35.6)])
    # top row
    T('SCL', 0.6, [sm(0, True), (53.3, 42.5)])
    T('SDA', 0.6, [sm(1, True), (54.0, sm(1, True)[1]), (55.9, 40.3)])
    T('VBAT_SENSE', 0.6, [sm(2, True), (58.8, sm(2, True)[1]), (58.8, 34.8)])
    T('VSW', 0.8, [(58.6, 42.7), (58.8, 40.2)])
    T('ACC_INT1', 0.6, [sm(3, True), (53.4, 35.0)])
    T('IO3_SPARE', 0.6, [sm(4, True), (52.3, 32.74)])
    for i, k in enumerate((8, 7, 6, 5)):          # IO7..IO4 -> R21..R24
        T(f'LED{i + 1}', 0.6, [sm(k, True), (52.0, sm(k, True)[1])])
    T('LED4_A', 0.5, [(55.2, 30.2), (58.7, 29.4)])
    T('LED3_A', 0.5, [(55.2, 27.66), (59.1, 27.66), (59.1, 24.36)])
    T('LED2_A', 0.5, [(55.2, 25.12), (56.95, 25.12), (56.95, 18.36), (58.7, 18.36)])
    T('LED1_A', 0.5, [(55.2, 22.58), (55.2, 14.0), (58.7, 12.36)])


# ------------------------------------------------------------------ build

def main():
    out = os.path.join(PCB, 'carrier.kicad_pcb')
    if os.path.exists(out) and '--force' not in sys.argv:
        sys.exit(f'{out} exists; use --force to overwrite it (edits made in KiCad would be lost).')
    comps, pins = load_netlist()
    board = P.BOARD()
    board.SetCopperLayerCount(2)
    bds = board.GetDesignSettings()
    bds.m_CopperEdgeClearance = mm(0.5)

    nets = {}

    def net(name):
        if not name.startswith(('/', 'unconnected-')):
            name = '/' + name          # schematic nets are root-sheet local labels
        if name not in nets:
            ni = P.NETINFO_ITEM(board, name)
            board.Add(ni)
            nets[name] = ni
        return nets[name]

    makers = {'R_1206_Hand': fp_r1206, 'C_1206_Hand': fp_c1206, 'C_0805_Hand': fp_c0805,
              'SOT-23_Hand': fp_sot23, 'BrassPad_D2.2_H1.0': fp_brass, 'CP_Radial_Holes_P2.5': fp_c9,
              'SuperMini_Carrier': fp_supermini, 'FPC10_P1.0_Lap': fp_fpc}
    library = {}
    for ref, comp in sorted(comps.items()):
        value, fpname = comp['value'], comp['footprint']
        if not fpname:
            continue                                # off-board parts (U5, SW3)
        name = fpname.split(':')[1]
        if name == 'LapPad_2.0x1.5':
            fp = fp_lap(board, ref, value, name, 1.5, 2.0)
        elif name == 'LapPad_2.0x1.2':
            fp = fp_lap(board, ref, value, name, 1.2, 2.0)
        else:
            fp = makers[name](board, ref, value)
        library.setdefault(name, (ref, value))
        fp.SetPath(P.KIID_PATH('/' + comp['uuid']))          # link to the schematic symbol
        fp.SetSheetname('carrier'); fp.SetSheetfile('carrier.kicad_sch')
        for fname, ftext in comp['fields'].items():
            f = P.PCB_FIELD(fp, fp.GetNextFieldOrdinal(), fname)
            f.SetText(ftext); f.SetVisible(False); f.SetLayer(P.F_Fab)
            fp.Add(f)
        board.Add(fp)
        if ref in TWO_PIN:
            place2(fp, *TWO_PIN[ref])
        elif ref in PADS:
            place(fp, *PADS[ref])
        elif ref == 'U1':
            place(fp, *SM_C)
        elif ref == 'DS1':
            place(fp, FPC_U, 21.0)
        elif ref == 'Q1':
            place(fp, *Q1_C, 180)
        elif ref == 'C9':
            place2(fp, C9_PLUS, C9_MINUS)
        else:
            raise SystemExit(f'no position for {ref}')
        for p in fp.Pads():
            n = pins.get((ref, p.GetNumber()))
            if n:
                p.SetNet(net(n))

    build_tracks()
    for name, width, pts in TRACKS:
        for a, b in zip(pts, pts[1:]):
            t = P.PCB_TRACK(board)
            t.SetStart(XY(*a)); t.SetEnd(XY(*b))
            t.SetWidth(mm(width)); t.SetLayer(P.F_Cu); t.SetNet(net(name))
            board.Add(t)

    # board outline
    e = P.PCB_SHAPE(board, P.SHAPE_T_RECT)
    e.SetStart(XY(H_BOARD, 0)); e.SetEnd(XY(0, W_BOARD))
    e.SetLayer(P.Edge_Cuts); e.SetWidth(mm(0.1))
    board.Add(e)

    def outline(z, u0, v0, u1, v1):
        o = z.Outline(); o.NewOutline()
        for u, v in ((u0, v0), (u0, v1), (u1, v1), (u1, v0)):
            q = XY(u, v); o.Append(q.x, q.y)

    # GND fill
    z = P.ZONE(board)
    z.SetLayer(P.F_Cu); z.SetNet(net('GND'))
    outline(z, 0, 0, H_BOARD, W_BOARD)
    z.SetLocalClearance(mm(0.6)); z.SetMinThickness(mm(0.5))
    z.SetPadConnection(P.ZONE_CONNECTION_THERMAL)
    z.SetThermalReliefGap(mm(0.6)); z.SetThermalReliefSpokeWidth(mm(0.8))
    z.SetIslandRemovalMode(P.ISLAND_REMOVAL_MODE_ALWAYS)
    board.Add(z)
    # antenna keep-out: no fill under / just past the SuperMini's antenna end
    k = P.ZONE(board)
    k.SetIsRuleArea(True); k.SetDoNotAllowZoneFills(True)
    k.SetDoNotAllowTracks(False); k.SetDoNotAllowVias(True); k.SetDoNotAllowPads(False)
    k.SetDoNotAllowFootprints(False)
    k.SetLayer(P.F_Cu)
    outline(k, 31.5, 17.0, 51.0, 27.0)
    board.Add(k)

    # text in copper (shows the print is not flipped) and notes on a drawing layer
    def text(s, u, v, layer, size, deg=0):
        t = P.PCB_TEXT(board)
        t.SetText(s); t.SetPosition(XY(u, v)); t.SetLayer(layer)
        t.SetTextSize(P.VECTOR2I_MM(size, size)); t.SetTextThickness(mm(size * 0.18))
        t.SetTextAngleDegrees(deg)
        board.Add(t)
    text('FUNNY CUBE v5', 41.5, 10.0, P.F_Cu, 1.2)
    text('FRONT', 38.8, 10.0, P.F_Cu, 1.2)
    text('Carrier PCB, single-sided, copper on the front (display side). Print mirrored for toner transfer.',
         H_BOARD + 4, W_BOARD / 2, P.Dwgs_User, 1.2)
    # off-board parts behind the board (dashed outlines on Dwgs.User), (u0, v0, u1, v1)
    for label, (u0, v0, u1, v1) in (('protection board (behind)', (0.13, 39.86, 18.13, 42.86)),
                                    ('C9 (behind)', (18.6, 36.85, 24.9, 43.15)),
                                    ('TP5000 (behind)', (17.13, -1.14, 43.13, 2.86)),
                                    ('buck-boost (outboard)', (60.63, 39.86, 72.63, 42.86))):
        s = P.PCB_SHAPE(board, P.SHAPE_T_RECT)
        s.SetStart(XY(u1, v0)); s.SetEnd(XY(u0, v1)); s.SetLayer(P.Dwgs_User); s.SetWidth(mm(0.1))
        board.Add(s)
    # 50 mm scale bar for prints
    s = P.PCB_SHAPE(board, P.SHAPE_T_SEGMENT)
    s.SetStart(XY(-4, -2.8)); s.SetEnd(XY(-4, 47.2)); s.SetLayer(P.Cmts_User); s.SetWidth(mm(0.3))
    board.Add(s)
    text('50 mm', -6, 22.2, P.Cmts_User, 1.2)            # Cmts.User goes on every print (scripts/export_prints.sh)

    board.BuildConnectivity()
    P.ZONE_FILLER(board).Fill(board.Zones())
    board.Save(out)
    print('wrote', out)

    # project footprint library (one copy of each footprint, unrotated, no nets)
    lib_dir = os.path.join(PCB, LIB + '.pretty')
    os.makedirs(lib_dir, exist_ok=True)
    tmp = P.BOARD()
    io = P.PCB_IO_MGR.FindPlugin(P.PCB_IO_MGR.KICAD_SEXP)
    for name, (ref, value) in library.items():
        if name.startswith('LapPad'):
            w, h = (1.5, 2.0) if name.endswith('1.5') else (1.2, 2.0)
            fp = fp_lap(tmp, 'REF**', name, name, w, h)
        else:
            fp = makers[name](tmp, 'REF**', name)
        io.FootprintSave(lib_dir, fp)
    with open(os.path.join(PCB, 'fp-lib-table'), 'w') as f:
        f.write('(fp_lib_table\n\t(version 7)\n\t(lib (name "%s")(type "KiCad")'
                '(uri "${KIPRJMOD}/%s.pretty")(options "")(descr "Desk buddy footprints"))\n)\n' % (LIB, LIB))
    with open(os.path.join(PCB, 'carrier.kicad_dru'), 'w') as f:
        f.write('(version 1)\n'
                '(rule "toner clearance" (constraint clearance (min 0.5mm)))\n'
                '(rule "toner track width" (constraint track_width (min 0.4mm)))\n'
                '(rule "FPC pads 0.4" (condition "A.memberOfFootprint(\'DS1\') || B.memberOfFootprint(\'DS1\')")\n'
                '  (constraint clearance (min 0.4mm)))\n'
                '(rule "board edge" (constraint edge_clearance (min 0.5mm)))\n')


if __name__ == '__main__':
    main()
