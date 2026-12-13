#!/usr/bin/env python3
"""Generate the carrier PCB schematic (pcb/carrier.kicad_sch) from the netlist in PCB-PLAN.md.

Also writes the project's own symbol library (pcb/funny-cube.kicad_sym), sym-lib-table
and a minimal carrier.kicad_pro.

Usage:  python3 pcb/scripts/make_schematic.py [--force]

It refuses to overwrite an existing carrier.kicad_sch unless --force is given, so edits
made in KiCad are not lost by accident. Once the schematic is edited by hand in KiCad,
treat that file as the source and stop using this script.
"""
import copy
import os
import sys
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sexpr import Q, dump, find, find_all, parse  # noqa: E402

PCB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STOCK = '/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols'
PROJECT = 'carrier'
LIBNAME = 'funny-cube'
NS = uuid.UUID('6f1d2b8e-4c1a-4a57-9d0e-3b7f5d1c2a90')
ROOT = str(uuid.uuid5(NS, 'root'))
F = 1.27  # default font size


def uid(*k):
    return Q(str(uuid.uuid5(NS, '/'.join(map(str, k)))))


def font(size=F, bold=False):
    f = ['font', ['size', size, size]]
    if bold:
        f.append(['bold', 'yes'])
    return f


def effects(size=F, justify=None, hide=False, bold=False):
    e = ['effects', font(size, bold)]
    if justify:
        e.append(['justify'] + justify.split())
    if hide:
        e.append(['hide', 'yes'])
    return e


# ---------------------------------------------------------------- custom symbols

def lib_pin(kind, x, y, ang, name, num, length=2.54):
    return ['pin', kind, 'line', ['at', x, y, ang], ['length', length],
            ['name', Q(name), effects()], ['number', Q(num), effects()]]


def lib_prop(key, val, x, y, hide=False, justify=None):
    return ['property', Q(key), Q(val), ['at', x, y, 0], effects(justify=justify, hide=hide)]


def custom_symbol(name, ref, value, half_w, top, bottom, pins, descr, footprint=''):
    return ['symbol', Q(name),
            ['pin_names', ['offset', 1.016]],
            ['exclude_from_sim', 'no'], ['in_bom', 'yes'], ['on_board', 'yes'],
            lib_prop('Reference', ref, -half_w, top + 1.27, justify='left bottom'),
            lib_prop('Value', value, -half_w, bottom - 1.27, justify='left top'),
            lib_prop('Footprint', footprint, 0, 0, hide=True),
            lib_prop('Datasheet', '~', 0, 0, hide=True),
            lib_prop('Description', descr, 0, 0, hide=True),
            ['symbol', Q(name + '_0_1'),
             ['rectangle', ['start', -half_w, top], ['end', half_w, bottom],
              ['stroke', ['width', 0.254], ['type', 'default']], ['fill', ['type', 'background']]]],
            ['symbol', Q(name + '_1_1')] + pins,
            ['embedded_fonts', 'no']]


def supermini():
    # Left column, top to bottom: module pins 1-9. Right column, bottom to top: 10-18
    # (DIP-style count). Pin positions follow the SuperMini's two edges; confirm in Phase 0.
    left = ['IO43/TX', 'IO44/RX', 'IO1', 'IO2', 'IO3', 'IO4', 'IO5', 'IO6', 'IO7']
    right = ['5V', 'GND', '3V3', 'IO13', 'IO12', 'IO11', 'IO10', 'IO9', 'IO8']
    pins = []
    for i, n in enumerate(left):
        pins.append(lib_pin('bidirectional', -15.24, 10.16 - 2.54 * i, 0, n, str(i + 1)))
    for i, n in enumerate(right):
        kind = 'passive' if n in ('5V', 'GND', '3V3') else 'bidirectional'
        pins.append(lib_pin(kind, 15.24, 10.16 - 2.54 * i, 180, n, str(18 - i)))
    return custom_symbol('ESP32-S3_SuperMini', 'U', 'ESP32-S3 SuperMini', 12.7, 12.7, -12.7, pins,
                         'ESP32-S3 SuperMini module, castellated edge pads, 2.54 mm pitch')


def gy45():
    # Pin numbers are provisional: no listing gives the GY-45 pin order (PCB-PLAN Phase 0).
    names = ['VCC', 'GND', 'SCL', 'SDA', 'INT1', 'INT2', 'SA0']
    pins = [lib_pin('passive', -10.16, 7.62 - 2.54 * i, 0, n, str(i + 1)) for i, n in enumerate(names)]
    return custom_symbol('GY-45_MMA8452', 'U', 'MMA8452 GY-45', 7.62, 10.16, -10.16, pins,
                         'MMA8452Q accelerometer module GY-45. PIN ORDER NOT CONFIRMED')


def display_fpc():
    names = ['GND', 'RST', 'SCL', 'RS', 'CS', 'SDA', 'SDO', 'VCC', 'A', 'K']
    pins = [lib_pin('passive', -10.16, 11.43 - 2.54 * i, 0, n, str(i + 1)) for i, n in enumerate(names)]
    return custom_symbol('ST7789_FPC10', 'DS', '2.4in ST7789V 10-pin FPC', 7.62, 13.97, -13.97, pins,
                         '2.4in ST7789V TFT, 10-pin welded FPC tail, 1.0 mm pitch')


CUSTOM = {s[1]: s for s in (supermini(), gy45(), display_fpc())}


# ---------------------------------------------------------------- stock symbols

_libcache = {}


def stock_symbol(lib, name):
    if lib not in _libcache:
        _libcache[lib] = {s[1]: s for s in find_all(parse(open(f'{STOCK}/{lib}.kicad_sym').read()), 'symbol')}
    syms = _libcache[lib]
    s = copy.deepcopy(syms[name])
    ext = find(s, 'extends')
    if ext:
        parent = copy.deepcopy(syms[ext[1]])
        own = {p[1]: p for p in find_all(s, 'property')}
        out = []
        for x in parent:
            if isinstance(x, list) and x[0] == 'property' and x[1] in own:
                out.append(own.pop(x[1]))
            elif isinstance(x, list) and x[0] == 'symbol':
                x[1] = Q(x[1].replace(ext[1] + '_', name + '_', 1))
                out.append(x)
            else:
                out.append(x)
        # properties only on the child go before the sub-symbols
        i = next(i for i, x in enumerate(out) if isinstance(x, list) and x[0] == 'symbol')
        out[i:i] = list(own.values())
        out[1] = Q(name)
        s = out
    return s


# ---------------------------------------------------------------- schematic builder

class Sheet:
    def __init__(self):
        self.lib = {}       # lib_id -> lib symbol node (unprefixed name)
        self.items = []
        self.refs = set()

    def need(self, lib_id):
        if lib_id in self.lib:
            return self.lib[lib_id]
        lib, name = lib_id.split(':')
        node = copy.deepcopy(CUSTOM[name]) if lib == LIBNAME else stock_symbol(lib, name)
        self.lib[lib_id] = node
        return node

    def pins(self, lib_id):
        out = {}
        for sub in find_all(self.need(lib_id), 'symbol'):
            for p in find_all(sub, 'pin'):
                at = find(p, 'at')
                out[find(p, 'number')[1]] = (float(at[1]), float(at[2]), int(float(at[3])))
        return out

    def part(self, lib_id, ref, value, x, y, footprint='', on_board=True, props=None, label_right=False):
        assert ref not in self.refs, ref
        self.refs.add(ref)
        node = self.need(lib_id)
        lp = {p[1]: p for p in find_all(node, 'property')}
        if footprint == '' and 'Footprint' in lp:
            footprint = lp['Footprint'][2]
        footprint = board_footprint(ref, footprint) if on_board else ''

        def place(key):
            if label_right:  # two-pin vertical parts: text to the right, horizontal
                dy = {'Reference': -1.27, 'Value': 1.27}.get(key, 0)
                return ['at', x + 2.54, y + dy, 0], 'left'
            at = find(lp[key], 'at')
            just = find(find(lp[key], 'effects'), 'justify')
            return ['at', x + float(at[1]), y - float(at[2]), 0], ' '.join(just[1:]) if just else None

        sym = ['symbol', ['lib_id', Q(lib_id)], ['at', x, y, 0], ['unit', 1],
               ['exclude_from_sim', 'no'], ['in_bom', 'yes'], ['on_board', 'yes' if on_board else 'no'],
               ['dnp', 'no'], ['uuid', uid('sym', ref)]]
        for key, val, hide in (('Reference', ref, False), ('Value', value, False),
                               ('Footprint', footprint, True), ('Datasheet', '~', True)):
            at, just = place(key) if not hide else (['at', x, y, 0], None)
            sym.append(['property', Q(key), Q(val), at, effects(justify=just, hide=hide)])
        for k, v in (props or {}).items():
            sym.append(['property', Q(k), Q(v), ['at', x, y, 0], effects(hide=True)])
        for num in self.pins(lib_id):
            sym.append(['pin', Q(num), ['uuid', uid('pin', ref, num)]])
        sym.append(['instances', ['project', Q(PROJECT),
                                  ['path', Q('/' + ROOT), ['reference', Q(ref)], ['unit', 1]]]])
        self.items.append(sym)
        return Part(self, lib_id, ref, x, y)

    def wire(self, a, b):
        self.items.append(['wire', ['pts', ['xy', a[0], a[1]], ['xy', b[0], b[1]]],
                           ['stroke', ['width', 0], ['type', 'default']], ['uuid', uid('w', a, b)]])

    def label(self, net, x, y, ang):
        just = 'right bottom' if ang == 180 else 'left bottom'
        self.items.append(['label', Q(net), ['at', x, y, ang], effects(justify=just),
                           ['uuid', uid('lbl', net, x, y)]])

    def nc(self, x, y):
        self.items.append(['no_connect', ['at', x, y], ['uuid', uid('nc', x, y)]])

    def text(self, s, x, y, size=F, bold=False):
        self.items.append(['text', Q(s), ['exclude_from_sim', 'no'], ['at', x, y, 0],
                           effects(size, 'left top', bold=bold), ['uuid', uid('txt', s[:40], x, y)]])

    def box(self, x1, y1, x2, y2, title):
        self.items.append(['rectangle', ['start', x1, y1], ['end', x2, y2],
                           ['stroke', ['width', 0], ['type', 'dash']], ['fill', ['type', 'none']],
                           ['uuid', uid('box', title)]])
        self.text(title, x1 + 2.54, y1 + 2.54, 2.0, bold=True)

    def write(self, path, title, comments):
        lib_symbols = ['lib_symbols']
        for lib_id, node in self.lib.items():
            n = copy.deepcopy(node)
            n[1] = Q(lib_id)
            lib_symbols.append(n)
        tb = ['title_block', ['title', Q(title)], ['date', Q('2026-12-13')], ['rev', Q('A')]]
        for i, c in enumerate(comments, 1):
            tb.append(['comment', str(i), Q(c)])
        doc = ['kicad_sch', ['version', '20250610'], ['generator', Q('eeschema')],
               ['generator_version', Q('10.0')], ['uuid', Q(ROOT)], ['paper', Q('A3')], tb,
               lib_symbols] + self.items + [
            ['sheet_instances', ['path', Q('/'), ['page', Q('1')]]], ['embedded_fonts', 'no']]
        with open(path, 'w') as f:
            f.write(dump(doc) + '\n')


OUT = {0: (-1, 0), 180: (1, 0), 90: (0, 1), 270: (0, -1)}  # lib pin angle -> outward step (sheet coords)


class Part:
    def __init__(self, sheet, lib_id, ref, x, y):
        self.s, self.ref, self.x, self.y = sheet, ref, x, y
        self.pins = sheet.pins(lib_id)

    def end(self, num):
        px, py, ang = self.pins[num]
        return round(self.x + px, 3), round(self.y - py, 3), OUT[ang]

    def net(self, num, net, stub=2.54):
        """Short wire out of the pin, net label at its end."""
        x, y, (dx, dy) = self.end(num)
        ex, ey = round(x + dx * stub, 3), round(y + dy * stub, 3)
        self.s.wire((x, y), (ex, ey))
        self.s.label(net, ex, ey, 180 if dx < 0 else 0)
        return self

    def nc(self, num):
        x, y, _ = self.end(num)
        self.s.nc(x, y)
        return self


# ---------------------------------------------------------------- the carrier

R1206 = 'Resistor_SMD:R_1206_3216Metric'
C1206 = 'Capacitor_SMD:C_1206_3216Metric'


def board_footprint(ref, default):
    """Footprints from the project library pcb/funny-cube.pretty (written by make_pcb.py)."""
    if ref == 'U1': return f'{LIBNAME}:SuperMini_Carrier'
    if ref == 'DS1': return f'{LIBNAME}:FPC10_P1.0_Lap'
    if ref == 'Q1': return f'{LIBNAME}:SOT-23_Hand'
    if ref == 'C9': return f'{LIBNAME}:CP_Radial_Holes_P2.5'
    if ref == 'C11': return f'{LIBNAME}:C_0805_Hand'
    if ref.startswith('R'): return f'{LIBNAME}:R_1206_Hand'
    if ref.startswith('C'): return f'{LIBNAME}:C_1206_Hand'
    if ref in ('TP18', 'TP19', 'TP20', 'TP21'): return f'{LIBNAME}:LapPad_2.0x1.5'
    if ref == 'TP23': return f'{LIBNAME}:LapPad_2.0x1.2'
    if ref.startswith('TP'): return f'{LIBNAME}:BrassPad_D2.2_H1.0'
    return default


def build():
    s = Sheet()

    def R(ref, val, x, y, top, bottom, fp=R1206, sym='Device:R', props=None):
        return s.part(sym, ref, val, x, y, fp, label_right=True, props=props).net('1', top).net('2', bottom)

    def C(ref, val, x, y, top, bottom, fp=C1206, sym='Device:C'):
        return R(ref, val, x, y, top, bottom, fp, sym)

    def pad(ref, name, x, y, net, wire):
        return s.part('Connector:TestPoint', ref, name, x, y, props={'Wire': wire}).net('1', net)

    s.text('Desk buddy v5 – carrier PCB schematic', 17.78, 13.97, 2.5, bold=True)
    s.text('Generated by pcb/scripts/make_schematic.py from the netlist in PCB-PLAN.md. '
           'Net labels with the same name are connected.', 17.78, 19.05)

    # --- MCU
    s.box(15.24, 25.4, 137.16, 116.84, 'ESP32-S3 SuperMini')
    u1 = s.part(f'{LIBNAME}:ESP32-S3_SuperMini', 'U1', 'ESP32-S3 SuperMini', 76.2, 68.58)
    for num, net in zip(map(str, range(1, 10)),
                        ['SCL', 'SDA', 'VBAT_SENSE', 'ACC_INT1', 'IO3_SPARE', 'LED4', 'LED3', 'LED2', 'LED1']):
        u1.net(num, net)
    for num, net in zip(map(str, range(18, 9, -1)),
                        ['5V', 'GND', '3V3', 'BL_PWM', 'LCD_MOSI', 'LCD_CS', 'LCD_DC', 'LCD_SCK', 'USB_SENSE']):
        u1.net(num, net)
    pad('TP23', 'IO3', 121.92, 45.72, 'IO3_SPARE', 'spare: brass jumper later')
    s.text('Module pin numbers 1–18 follow the two castellated edges and are provisional\n'
           '(confirm against the real module in Phase 0). USB-C at the port-end edge.\n'
           'TX/RX are used as GPIO: log and flash over native USB (USB CDC on boot).',
           20.32, 99.06)

    # --- Display and backlight
    s.box(142.24, 25.4, 292.1, 116.84, 'Display FPC and backlight')
    ds1 = s.part(f'{LIBNAME}:ST7789_FPC10', 'DS1', '2.4in ST7789V FPC', 177.8, 63.5)
    for num, net in zip(map(str, range(1, 11)),
                        ['GND', 'LCD_RST', 'LCD_SCK', 'LCD_DC', 'LCD_CS', 'LCD_MOSI', None, '3V3', '3V3', 'BL_K']):
        ds1.nc(num) if net is None else ds1.net(num, net)
    R('R1', '4R7', 210.82, 50.8, 'BL_K', 'BL_D')
    q1 = s.part('Transistor_FET:AO3400A', 'Q1', 'AO3400A', 241.3, 68.58)
    q1.net('3', 'BL_D').net('2', 'GND').net('1', 'BL_PWM')
    R('R2', '10k', 220.98, 88.9, 'BL_PWM', 'GND')
    C('C16', '100n', 271.78, 50.8, '3V3', 'GND')
    R('R4', '10k', 256.54, 88.9, '3V3', 'LCD_RST')
    C('C13', '1u', 271.78, 88.9, 'LCD_RST', 'GND')
    s.text('FPC tail: 10 pads, 0.6 × 3.0 mm at 1.0 mm pitch.\n'
           'Pin 7 (SDO) not connected: the display is never read.\n'
           'Pin 2 (RST): power-on reset R4/C13, no GPIO (driver RST = −1).\n'
           'Backlight A on 3V3; R1 sits on the K side (K → R1 → Q1),\n'
           'which routes without a crossing. R1: 3.9–6.8 Ω after measuring.\n'
           'R2 keeps the backlight off while the ESP32 boots. C16 at the VCC pad.',
           147.32, 99.06)

    # --- Power
    s.box(15.24, 124.46, 190.5, 200.66, 'Power and brass-wire pads')
    sw3 = s.part('Switch:SW_SPDT', 'SW3', 'SPDT slide', 83.82, 144.78, on_board=False)
    sw3.net('2', 'BAT').net('1', 'VSW').nc('3')
    pad('TP4', 'VSW', 109.22, 142.24, 'VSW', 'W9: buck-boost VIN (W33 from SW3 on)')
    pad('TP5', '5V', 124.46, 142.24, '5V', 'W5: TP5000 IN+')
    pad('TP6', '3V3-U', 139.7, 142.24, '3V3', 'W11: buck-boost VOUT')
    C('C9', '470u', 160.02, 144.78, '3V3', 'GND', fp='', sym='Device:C_Polarized')  # off-board, 2 holes
    C('C10', '10u', 175.26, 144.78, '3V3', 'GND')
    gnd = [('GND-B', 'W4: protection board P−'), ('GND-F1', 'W6: TP5000 IN−'), ('GND-F2', 'W7: TP5000 BAT−'),
           ('M1', 'W16: frame'), ('M2', 'W17: frame'),
           ('M3', 'W18: frame'), ('M4', 'W19: frame'), ('GND-D', 'W34: frame')]
    for i, (name, wire) in enumerate(gnd):
        pad(f'TP{7 + i}' if i < 3 else f'TP{8 + i}' if i < 7 else 'TP24', name, 25.4 + 15.24 * i, 172.72, 'GND', wire)
    s.text('Pads (1.0 mm hole, 2.2 mm pad) and their brass wires:\n'
           'VSW ← W9 buck-boost VIN    5V ← W5 TP5000 IN+    3V3-U ← W11 buck-boost VOUT    GND-B ← W4 protection P−\n'
           'GND-F1/F2 ← W6/W7 TP5000    M1–M4: mounting pads, W16–W19 to the frame (frame = GND)\n'
           'GND-D ← W34 to the frame (grounds Q1/C16 inside the 3V3 loop).    Buck-boost GND → frame (W10).\n'
           'SW3 is OFF the board (brass, by the buck-boost): BAT never touches the carrier. "Off" contact not connected.\n'
           'C9: radial, standing on the back of the board, legs through holes C9+ / C9−.',
           20.32, 182.88)

    # --- Sensing
    s.box(198.12, 124.46, 292.1, 200.66, 'Battery and USB sensing')
    for x, top, mid, r_a, r_b in ((210.82, 'VSW', 'VBAT_SENSE', 'R10', 'R11'),
                                  (261.62, '5V', 'USB_SENSE', 'R12', 'R13')):
        a = s.part('Device:R', r_a, '100k', x, 146.05, R1206, label_right=True).net('1', top)
        b = s.part('Device:R', r_b, '100k', x, 161.29, R1206, label_right=True).net('2', 'GND')
        (x1, y1, _), (x2, y2, _) = a.end('2'), b.end('1')
        s.wire((x1, y1), (x1, (y1 + y2) / 2))
        s.wire((x1, (y1 + y2) / 2), (x2, y2))
        s.label(mid, x1, (y1 + y2) / 2, 180)
    C('C11', '100n', 231.14, 161.29, 'VBAT_SENSE', 'GND')
    s.text('VBAT ÷ 2 → IO1 (taken after SW3: no drain when off).\n'
           'USB 5V ÷ 2 → IO8, read as analog. R12/R13 sit at\n'
           'the 5V pad (far end).', 203.2, 182.88)

    # --- I2C and accelerometer
    s.box(15.24, 208.28, 190.5, 284.48, 'I2C: SHT30 and accelerometer (both off the board)')
    u5 = s.part(f'{LIBNAME}:GY-45_MMA8452', 'U5', 'MMA8452 GY-45', 53.34, 243.84, on_board=False)
    u5.net('1', '3V3').net('2', 'GND').net('3', 'SCL').net('4', 'SDA').net('5', 'ACC_INT1').nc('6').nc('7')
    pad('TP15', 'SDA', 96.52, 256.54, 'SDA', 'W14: SHT30 SDA')
    pad('TP16', 'SCL', 111.76, 256.54, 'SCL', 'W13: SHT30 SCL')
    pad('TP17', '3V3-S', 127.0, 256.54, '3V3', 'W12: SHT30 VIN')
    pad('TP22', 'ACC-INT', 142.24, 256.54, 'ACC_INT1', 'GY-45 INT1')
    s.text('U5 is OFF the board (on brass, at the back beside the SHT30). Pin numbers provisional.\n'
           'U5 VCC/SCL/SDA chain onto the SHT30 pins; U5 GND → frame; INT1 → pad ACC-INT.\n'
           'INT2 and SA0 left as the module sets them; driver tries 0x1C and 0x1D.\n'
           'No pull-ups on the carrier: the SHT30 and GY-45 boards carry their own. SDA/SCL/3V3-S → W14/W13/W12.',
           20.32, 266.7)

    # --- LEDs
    s.box(198.12, 208.28, 292.1, 284.48, 'Status LEDs (off-board)')
    for i in range(4):
        x = 210.82 + 15.24 * i
        R(f'R{21 + i}', '470', x, 233.68, f'LED{i + 1}', f'LED{i + 1}_A')
        s.part('Connector:TestPoint', f'TP{18 + i}', f'L{i + 1}', x, 256.54,
               props={'Wire': f'W{20 + i}: LED{i + 1} anode'}).net('1', f'LED{i + 1}_A')
    s.text('L1–L4: lap pads → W20–W23 → LED anodes.\n'
           'Cathodes → W24–W27 → top rail (GND).\n'
           'R21–R24: 470 Ω red/orange/yellow,\n'
           '100 Ω green/blue/white/pink (~3 mA).',
           203.2, 266.7)

    # --- Notes
    s.box(299.72, 25.4, 406.4, 127.0, 'Pin map')
    s.text('Top row (from USB-C end):\n'
           'TX (IO43) – SCL\n'
           'RX (IO44) – SDA\n'
           'IO1 – VBAT_SENSE (ADC1)\n'
           'IO2 – ACC_INT1 (wakes from deep sleep)\n'
           'IO3 – spare (pad IO3)\n'
           'IO4 – LED4 → R24 → L4\n'
           'IO5 – LED3 → R23 → L3\n'
           'IO6 – LED2 → R22 → L2\n'
           'IO7 – LED1 → R21 → L1\n\n'
           'Bottom row (from USB-C end):\n'
           '5V, GND, 3V3\n'
           'IO13 – BL_PWM → Q1 gate\n'
           'IO12 – LCD_MOSI    IO11 – LCD_CS\n'
           'IO10 – LCD_DC    IO9 – LCD_SCK\n'
           'IO8 – USB_SENSE (ADC1)\n\n'
           'Display lines are in FPC pad order (PCB-PLAN issue 5).',
           304.8, 33.02)
    return s


def write_library(path):
    lib = ['kicad_symbol_lib', ['version', '20251024'], ['generator', Q('make_schematic')],
           ['generator_version', Q('10.0')]] + list(CUSTOM.values())
    with open(path, 'w') as f:
        f.write(dump(lib) + '\n')


def main():
    force = '--force' in sys.argv
    sch = os.path.join(PCB, PROJECT + '.kicad_sch')
    if os.path.exists(sch) and not force:
        sys.exit(f'{sch} exists; use --force to overwrite it (edits made in KiCad would be lost).')
    build().write(sch, 'Desk buddy v5 – carrier PCB', [
        'Single-sided, copper on the front (display side), toner transfer',
        'Netlist: PCB-PLAN.md section 3. Pin map: COMPONENTS.md',
        'Board: carrier.kicad_pcb (pcb/scripts/make_pcb.py)'])
    write_library(os.path.join(PCB, LIBNAME + '.kicad_sym'))
    with open(os.path.join(PCB, 'sym-lib-table'), 'w') as f:
        f.write('(sym_lib_table\n\t(version 7)\n\t(lib (name "%s")(type "KiCad")'
                '(uri "${KIPRJMOD}/%s.kicad_sym")(options "")(descr "Desk buddy parts"))\n)\n'
                % (LIBNAME, LIBNAME))
    pro = os.path.join(PCB, PROJECT + '.kicad_pro')
    if not os.path.exists(pro):
        with open(pro, 'w') as f:
            f.write('{\n  "meta": {\n    "filename": "%s.kicad_pro",\n    "version": 3\n  }\n}\n' % PROJECT)
    print('wrote', sch)


if __name__ == '__main__':
    main()
