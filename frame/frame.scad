// =====================================================================
//  ESP32-S3 desk buddy v5 – straight brass wire frame with printed junctions
//
//  Each of the 7 back/side faces is framed by its own STRAIGHT 1.6 mm brass
//  pieces (no bends) just inside that face. Every piece ends in a blind
//  hole in a printed part, glued with a drop of CA:
//  - 12 junctions (grey) at corners V1-V6, one at each end. Each has 4
//    holes, 2 per face: the face's end-edge piece and its long piece. So
//    every long edge shows two parallel wires, one per face. The junctions
//    at V1 and V6 also take the pack rods
//  The screen face is ONE printed part (black): a thin bezel with the
//  display pocket, plus rails 0 and 7. Its corners take the end-edge pieces
//  of faces 0 and 6; the rails stand in for those faces' long wire on the
//  screen side. The display drops into the pocket from behind (glue dots).
//  Width is set by the 65 mm 18650 cells lying across it; length by the
//  44.36 mm carrier.
//  Inside, as before:
//  - GND bus: two 1.5 mm brass rods in grooves in rails 0 and 7, joined
//    by a 0.7 mm link behind the carrier
//  - Carrier PCB: hangs on 0.7 mm wires from M1-M4 and GND-D to the GND rods
//  - Pack: two 1.5 mm brass rods, junction V1 to junction V6; two printed
//    trays slide onto them (holes) behind the pack
//  - Carrier: two printed end bars (far end and port end) grip its short
//    edges in a slot, front and back. Their ends slide onto the end-edge
//    pieces of faces 0 and 6 (closed holes), so fit the bars on the carrier,
//    lower it in, then thread those 4 pieces through the bars
//  - Display: a clamp strip glued under each carrier bar reaches over the
//    panel's back edge, so lowering the carrier presses the display into
//    its pocket (sand the clamp if it binds, shim with foam tape if loose)
//  - Sensors: GY-45 on a solid pad across the flat back face 3 (parallel to
//    the screen, glued, rigid); SHT30 on an open pad across face 5 (window to
//    the outside air, tied with 0.7 mm wire). Each pad slides onto its face's
//    two long pieces (closed holes)
//  - TP4056: on an open pad across face 1 (screen-bottom back side, far
//    from the SHT30), component side inward, window under it for cooling,
//    tied with 0.7 mm wire through holes past its ends
//  - Touch input (TTP223): in a pocket just inside face 6, the top face when
//    the buddy stands up, pad side out. 0.7 mm brass wires lie in grooves
//    flush with the face, across the window, on the pad (solder them to it).
//    The holder slides onto face 6's long
//    piece (closed hole) and its other edge is glued to the end of rail 7's leg
//  - MD0829: printed plate, hung by 0.7 mm wires (not placed yet)
//
//  Units: mm.  Axes (assembly):
//    X across the screen face (x = s - face_w/2; s = 0 at the screen's
//      bottom corner, s = face_w at its top corner)
//    Y depth into the body (y = 0 is the screen face plane)
//    Z along the length (z = 0 far end, z = L port / USB-C end)
//  Sources: PRINTED-FRAME.md, PCB-PLAN.md, display.png,
//  pcb/scripts/make_pcb.py.  Values marked (measure) are estimates.
// =====================================================================

/* [Output] */
part = "assembly"; // [assembly, print_layout, screen_frame, junction1, junction2, junction3, junction4, junction5, junction6, junction1_port, junction2_port, junction3_port, junction4_port, junction5_port, junction6_port, pack_tray, carrier_bar, carrier_bar_port, display_clamp, display_clamp_port, touch_holder, holder_gy45, holder_sht30, holder_tp4056, plate_md0829]
show_internals = true;   // display, carrier, pack, modules (assembly only)
show_brass     = true;   // brass rods and wires (assembly only)

/* [Frame shape] */
face_w = 72;     // screen face width (was 96): the 65 mm cells set the minimum (~70)
L      = 49;     // frame length (was 53): the 44.36 mm carrier sets the minimum
// back shape from Design-v5 (corners on Ø102.2 round a 96 mm face), squeezed across to face_w
R      = 51.1;
base_w = 96;

/* [Brass pieces + junctions] */
frame_wire = 1.6;  // straight brass pieces, 4 per side face (3 on faces 0 and 6)
w_skin  = 0.6;     // wire surface this far below the side face
w_a     = 2.0;     // long piece centre from the long edge, along the face
w_b     = 1.6;     // end-edge piece centre from the end face
sock_clear = 0.15; // hole clearance on the wire (diametral; tune from a test junction)
j_wall  = 1.0;     // junction wall round the hole
j_sleeve = 6.0;    // hole sleeve length from the corner point
j_stop  = 1.2;     // pieces stop this far short of the corner point (holes don't merge)
sf_hole = 1.0;     // face 0/6 end-edge piece end: this far from the screen corner

/* [Screen frame] */
rail_t = 4.0;    // rail wall thickness (rails 0 and 7)
rail_a = 4.5;    // rail leg width on the screen face
rail_s = 9.0;    // rail leg width on side faces 0 and 6 (holds the GND rod behind the pocket)

/* [Brass inside] */
wire_hole = 0.9;   // 0.7 mm wire holes
gnd_rails = [0, 7];
gnd_rod  = 1.5;
gnd_back = 6.5;     // GND rod centre: this far back along side face 0 / 6 (behind the display pocket)
gnd_in   = 2.2;     // ... and this far in from that side face
gnd_link_z = 4.8;
gnd_z0   = 3.4;     // GND rods run from here to L - gnd_z0
pack_rod = 1.5;

/* [Display (display.png)] */
lcm_s   = 60.26;
lcm_z   = 42.72;
lcm_t   = 2.45;
aa_s    = 48.96;
aa_z    = 36.72;
aa_top  = 3.02;   // active area to the panel's top edge (the FPC is at the bottom)
aa_side = 3.00;
lip     = 1.0;    // bezel in front of the panel
win_m   = 0.4;    // window margin round the active area
win_ch  = 0.6;    // window chamfer
pocket_clear = 0.2;   // display pocket clearance per side
fpc_z   = [14, 28.72];  // FPC fold-back notch, along the panel's 42.72 side

/* [Carrier PCB (PCB-PLAN.md)] */
pcb_s = 60.26;
pcb_z = 44.36;
pcb_t = 1.6;
gap   = 5;
// hanger pads [u up the screen, v from the far-end edge, GND rail], from make_pcb.py
m_pads = [[5.0, 6.0, 0], [58.66, 6.36, 7], [5.0, 40.7, 0], [55.6, 33.0, 7], [18.0, 30.0, 0]];  // M1 M2 M3 M4 GND-D

/* [18650 pack, 1S2P] */
pack_len = 65;
pack_w   = 37;
pack_t   = 18.5;
foam     = 1;
pack_rod_gap = 2.0;   // pack rod centre to pack end (along z)
tray_x   = [-18, 18];
tray_w   = 6;
tray_t   = 1.8;
tray_clear = 0.1;  // pack tray hole on the 1.5 mm rod (diametral, tight slide)

/* [Port end (measure)] */
usb_u = 41.13;    // USB-C centre from the carrier's bottom edge
usb_w = 12.5;
usb_h = 7.5;

/* [Carrier end bars] */
cb_grip  = 1.5;   // bar overlaps each carrier end by this much
cb_lip   = 1.2;   // lip in front of and behind the carrier
cb_clear = 0.15;  // slot clearance round the board, per side
cb_x     = 31.5;  // bar body half-width (carrier half-width 30.13)
cb_u     = 15;    // boss centre on the face 0/6 end-edge pieces, from the screen corner
cb_boss  = 6;     // boss length along the piece

/* [Display clamps (under the carrier bars)] */
dc_over = 2.2;          // reach onto the panel's back at each end (port end: clear of the M3 hanger)
dc_x    = [-30, 27];    // across the panel (x); clear of the GND link runs at +-31.6
dc_t    = 2.0;          // finger thickness past the bar (room for parts on the carrier's front)

/* [Touch input, TTP223 (measure)] */
tch_face  = 6;      // top face when standing (side face at the screen's top edge)
tch_z     = L / 2;  // centre along the length
tch_u     = 10.5;   // module centre along face 6, from V6 (clear of the long piece and the rail leg)
tch_w     = 11;     // module across the face
tch_h     = 15;     // module along z
tch_pcb   = 1.6;
tch_parts = 1.1;    // tallest part on the module's inner side (IC, cap)
tch_skin  = 0.7;    // = wire diameter: the wires sit flush with the face, on the pad
tch_wire  = 0.7;    // brass touch wires
tch_groove = 0.1;   // groove clearance on the touch wires
tch_pitch = 1.5;
tch_lip   = 1.0;    // window lip round the module
tch_end   = 1.0;    // end wall past the module pocket (holder ends)
tch_holes = false;  // false: wires end over the module and are soldered to its pad (shortest holder);
                    // true: wire ends bend in through holes past the module's ends (+1.8 mm)
tch_gap   = [27.6, 40];   // boss gap (z) where the SHT30 pad's boss sits on the face 5 piece beside it at V6

/* [Module holders: sensors + TP4056 (measure)] */
// [name, face, z centre, board along the face, board along z, open window?, ties: "none" | "side" | "end",
//  board offset along the face, gap [z0, z1] in the boss on the face's far-corner piece (or [])]
sensors = [["gy45", 3, 19.3, 16, 21, false, "none", 0, []],     // MMA8452: solid pad, glued (must be rigid)
           ["sht30", 5, 34.5, 14, 11, true, "side", 0, []],     // open to the outside air, tied beside it
           ["tp4056", 1, 25.7, 17.5, 26, true, "end", 0, []]];  // charger: long side along z (across, it hits the top
                                                                // cell's end); window for cooling
sens_t = 1.6;     // pad thickness

/* [Module plates (measure)] */
plates = [["md0829", 22, 17]];
plate_t = 1.6;

$fn = 40;

// ---------------------------------------------------------------------
// Geometry
// ---------------------------------------------------------------------
kx  = face_w / base_w;
a_s = 2 * asin(base_w / (2 * R));
a_k = (360 - a_s) / 7;
d0  = R * cos(a_s / 2);
th0 = 270 - a_s / 2;
// V0 = screen bottom corner, V1..V6 round the back, V7 = screen top corner.
// Side k runs V[k] -> V[k+1]; side 7 (V7 -> V0) is the screen face.
V = [for (i = [0:7]) let(t = th0 - i * a_k) [kx * R * cos(t), d0 + R * sin(t)]];

function E(k) = let(d = V[(k + 1) % 8] - V[k]) d / norm(d);
function N(k) = let(e = E(k)) [e[1], -e[0]];             // inward normal
function side_len(k) = norm(V[(k + 1) % 8] - V[k]);
function cross2(a, b) = a[0] * b[1] - a[1] * b[0];
function inset(t) = [for (i = [0:7])
    let(k1 = (i + 7) % 8, p1 = V[k1] + t * N(k1), d1 = E(k1),
        p2 = V[i] + t * N(i), d2 = E(i),
        s = cross2(p2 - p1, d2) / cross2(d1, d2)) p1 + s * d1];
function bis(i) = let(b = N((i + 7) % 8) + N(i)) b / norm(b);
function cdist(i, t) = t / (bis(i) * N(i));
function inpt(i, t) = V[i] + bis(i) * cdist(i, t);
function sx(s) = s - face_w / 2;
function v3(p, z = 0) = [p[0], p[1], z];

ri = frame_wire / 2 + w_skin;           // wire centre inset from its face
gr = (frame_wire + sock_clear) / 2;     // hole radius
jr = gr + j_wall;                       // sleeve radius
function cp(i, port) = v3(inpt(i, ri), port ? L - w_b : w_b);   // corner reference point

// wire point: face k, u along the face from V[k], z along the length
function fp(k, u, z) = v3(V[k] + E(k) * u + N(k) * ri, z);
// a face's corner point at junction i (face f = i-1 or i): where its two pieces' axes meet
function jc(i, f, port) = fp(f, f == i ? w_a : side_len(f) - w_a, port ? L - w_b : w_b);
// the two hole directions at that corner: along the face (away from the edge) and along the length
function jdirs(i, f, port) = [v3(f == i ? E(i) : -E(f)), [0, 0, port ? -1 : 1]];

// brass pieces [start, end]
function end_piece(k, port) = let(W = side_len(k), z = port ? L - w_b : w_b)
    [fp(k, k == 0 ? sf_hole : w_a + j_stop, z), fp(k, k == 6 ? W - sf_hole : W - w_a - j_stop, z)];
function long_piece(k, u) = [fp(k, u, w_b + j_stop), fp(k, u, L - w_b - j_stop)];
pieces = concat(
    [for (k = [0:6], port = [false, true]) end_piece(k, port)],
    [for (k = [0:6], s = [0, 1]) if (!(k == 0 && s == 0) && !(k == 6 && s == 1))
        long_piece(k, s == 0 ? w_a : side_len(k) - w_a)]);
function plen(p) = norm(p[1] - p[0]);
echo(str("cut list, 1.6 mm brass, end-edge pieces x2 each, faces 0-6: ", [for (k = [0:6]) round(plen(end_piece(k, false)) * 10) / 10],
         " mm; long pieces x12: ", round(plen(long_piece(1, w_a)) * 10) / 10, " mm"));

// stack behind the screen face (depths, y)
y_df = lip;
y_db = y_df + lcm_t;
y_cf = y_db + gap;
y_cb = y_cf + pcb_t;
y_pf = y_cb + foam;
y_pk = y_pf + pack_t;
y_usb = y_cf - 1.0 - 1.6;

aa_bot = lcm_s - aa_top - aa_s;                 // 8.28: the panel's FPC-side margin
s_d0 = face_w / 2 - aa_s / 2 - aa_bot;          // panel placed so the ACTIVE AREA is centred
s_c0 = face_w / 2 - pcb_s / 2;                  // carrier stays centred
z_d0 = L / 2 - lcm_z / 2;
z_c0 = L / 2 - pcb_z / 2;
aa_s0 = s_d0 + lcm_s - aa_top - aa_s;
aa_z0 = z_d0 + aa_side;
usb_s = s_c0 + usb_u;
pk_z0 = L / 2 - pack_w / 2;
rod_z = [pk_z0 - pack_rod_gap, L - pk_z0 + pack_rod_gap];
rod_y = inpt(1, ri)[1];
// GND rod centres in rails 0 and 7 (indexed by rail)
gnd_pt = [for (i = [0:7]) i == 0 ? V[0] + E(0) * gnd_back + N(0) * gnd_in
                        : i == 7 ? V[7] - E(6) * gnd_back + N(6) * gnd_in : [0, 0]];

// ---------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------
module oct_prism() { linear_extrude(L) polygon(V); }
module seg(p, q, d) {        // cylinder from p to q
    v = q - p; h = norm(v);
    translate(p) rotate([0, acos(v[2] / h), atan2(v[1], v[0])]) cylinder(d = d, h = h);
}
module wire(p, q, d = 0.7) { hull() { translate(p) sphere(d = d, $fn = 8); translate(q) sphere(d = d, $fn = 8); } }
// orthonormal frame: local X, Y, Z -> world, origin o
function M(o, X, Y, Z) = [[X[0], Y[0], Z[0], o[0]], [X[1], Y[1], Z[1], o[1]], [X[2], Y[2], Z[2], o[2]], [0, 0, 0, 1]];
function Minv(o, X, Y, Z) = [[X[0], X[1], X[2], -(X * o)], [Y[0], Y[1], Y[2], -(Y * o)], [Z[0], Z[1], Z[2], -(Z * o)], [0, 0, 0, 1]];

// ---------------------------------------------------------------------
// Junction at corner i (1..6), far or port end (assembly coords):
// 4 blind holes, 2 per face (faces i-1 and i)
// ---------------------------------------------------------------------
module junction(i, port = false) {
    fs = [(i + 7) % 8, i];
    P = cp(i, port);
    px = (i == 1) ? [1, 0, 0] : [-1, 0, 0];               // pack rod toward the middle
    pP = [P[0], rod_y, port ? rod_z[1] : rod_z[0]];
    difference() {
        intersection() {
            union() {
                for (f = fs) let(C = jc(i, f, port)) for (d = jdirs(i, f, port)) seg(C, C + d * j_sleeve, 2 * jr);
                hull() for (f = fs) translate(jc(i, f, port)) sphere(r = jr);   // corner node
                if (i == 1 || i == 6)                       // pack rod boss
                    hull() { translate(pP) sphere(d = 4.4); translate(pP + px * 7) sphere(d = 4.4); }
            }
            oct_prism();
        }
        for (f = fs) let(C = jc(i, f, port)) for (d = jdirs(i, f, port))
            seg(C + d * j_stop, C + d * (j_sleeve + 1), 2 * gr);
        if (i == 1 || i == 6) seg(pP + px * 2.4, pP + px * 12, pack_rod + sock_clear);
    }
}
// print: end face down
module junction_print(i, port) {
    P = cp(i, port);
    if (!port) translate([-P[0], -P[1], 0]) junction(i, false);
    else translate([-P[0], -P[1], 0]) translate([0, 0, L]) mirror([0, 0, 1]) junction(i, true);
}

// ---------------------------------------------------------------------
// Screen frame: bezel with the display pocket + rails 0 and 7, one black print
// ---------------------------------------------------------------------
module rail_profile(i) {
    kp = (i + 7) % 8; t = rail_t;
    a = i == 0 ? rail_s : rail_a;     // leg along side i
    b = i == 0 ? rail_a : rail_s;     // leg along side kp
    polygon([V[i], V[i] + E(i) * a, V[i] + E(i) * a + N(i) * t, inpt(i, t),
             V[i] - E(kp) * b + N(kp) * t, V[i] - E(kp) * b]);
}
// holes for the end-edge pieces of faces 0 and 6 at the screen corners [start, direction]
sf_holes = [for (port = [false, true]) let(z = port ? L - w_b : w_b)
    each [[fp(0, sf_hole, z), v3(E(0))], [fp(6, side_len(6) - sf_hole, z), v3(-E(6))]]];
module screen_frame() {
    difference() {
        intersection() {
            union() {
                for (i = [0, 7]) linear_extrude(L) rail_profile(i);
                translate([-100, 0, 0]) cube([200, y_db, L]);      // bezel, as deep as the panel
                for (h = sf_holes) seg(h[0], h[0] + h[1] * rail_s, 2 * jr);
            }
            oct_prism();
        }
        // end-edge piece holes at the screen corners
        for (h = sf_holes) seg(h[0], h[0] + h[1] * (rail_s + 1), 2 * gr);
        // GND rod grooves, slotted open toward the inside: the rod drops in
        // sideways (glue), and the hanger wires solder to it through the slot
        for (i = gnd_rails) let(n = v3(i == 0 ? N(0) : N(6)), g = v3(gnd_pt[i], gnd_z0)) hull() {
            translate(g) cylinder(d = gnd_rod + 0.2, h = L - 2 * gnd_z0, $fn = 20);
            translate(g + n * 5) cylinder(d = gnd_rod + 2.5, h = L - 2 * gnd_z0, $fn = 20);
        }
        // USB-C plug clearance at the port end
        translate([sx(usb_s) - usb_w / 2, y_usb - usb_h / 2, L - 5]) cube([usb_w, usb_h, 6]);
        // display: window over the active area (chamfered), pocket, FPC fold-back notch
        let(w0 = [sx(aa_s0) - win_m, aa_z0 - win_m], w1 = [sx(aa_s0 + aa_s) + win_m, aa_z0 + aa_z + win_m]) {
            translate([w0[0], -1, w0[1]]) cube([w1[0] - w0[0], lip + 2, w1[1] - w0[1]]);
            hull() {
                translate([w0[0] - win_ch, -0.01, w0[1] - win_ch]) cube([w1[0] - w0[0] + 2 * win_ch, 0.01, w1[1] - w0[1] + 2 * win_ch]);
                translate([w0[0], win_ch, w0[1]]) cube([w1[0] - w0[0], 0.01, w1[1] - w0[1]]);
            }
        }
        translate([sx(s_d0) - pocket_clear, y_df, z_d0 - pocket_clear]) cube([lcm_s + 2 * pocket_clear, lcm_t + 1, lcm_z + 2 * pocket_clear]);
        translate([sx(s_d0) - 1.5, y_df, z_d0 + fpc_z[0]]) cube([1.7, lcm_t + 1, fpc_z[1] - fpc_z[0]]);
    }
}
// print: screen face down
module screen_frame_print() { rotate([90, 0, 0]) screen_frame(); }

// ---------------------------------------------------------------------
// Pack tray, module plate
// ---------------------------------------------------------------------
module xcyl(x0, x1, y, z, d) { translate([min(x0, x1), y, z]) rotate([0, 90, 0]) cylinder(d = d, h = abs(x1 - x0), $fn = 20); }
module pack_tray() {
    multmatrix([[0, 0, 1, -tray_w / 2], [0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1]]) linear_extrude(tray_w)
    difference() {
        union() {
            translate([rod_z[0], y_pk + 0.2]) square([rod_z[1] - rod_z[0], tray_t]);
            for (zr = rod_z) hull() {
                translate([zr, rod_y]) circle(r = 2.1);
                translate([zr - 2.1, y_pk + 0.2]) square([4.2, tray_t]);
            }
        }
        for (zr = rod_z) {
            translate([zr, rod_y]) circle(d = pack_rod + tray_clear);
        }
    }
}
module module_plate(w, h) {
    difference() {
        linear_extrude(plate_t) offset(r = 1.5) offset(delta = -1.5) square([w + 5, h + 5], center = true);
        for (x = [-1, 1], y = [-1, 1]) translate([x * (w / 2 + 1), y * (h / 2 + 1), -1]) cylinder(d = wire_hole, h = 5, $fn = 12);
        for (x = [-1, 1]) translate([x * w / 4 - 0.6, -1.75, -1]) cube([1.2, 3.5, 5]);
    }
}

// ---------------------------------------------------------------------
// Carrier end bars: a slot grips the carrier's short edge front and back;
// the ends hang on the face 0 and face 6 end-edge pieces (closed holes)
// ---------------------------------------------------------------------
function cb_pts(port) = let(z = port ? L - w_b : w_b)
    [[fp(0, cb_u, z), v3(E(0))], [fp(6, side_len(6) - cb_u, z), v3(-E(6))]];   // [boss centre, piece direction]
module carrier_bar(port = false) {
    ze = port ? z_c0 + pcb_z : z_c0;                 // carrier end edge
    zi = port ? ze - cb_grip : ze + cb_grip;         // inner end of the bar
    zo = port ? L : 0;                               // flush with the end face
    y0 = y_cf - cb_clear - cb_lip;
    y1 = y_cb + cb_clear + cb_lip;
    difference() {
        intersection() {
            union() {
                translate([-cb_x, y0, min(zi, zo)]) cube([2 * cb_x, y1 - y0, abs(zi - zo)]);
                for (b = cb_pts(port)) let(sg = sign(b[0][0])) hull() {     // arm up to the boss, behind the rail
                    seg(b[0] - b[1] * cb_boss / 2, b[0] + b[1] * cb_boss / 2, 2 * jr);
                    translate([sg > 0 ? cb_x - 2 : -cb_x, y_cb + cb_clear, min(zi, zo)]) cube([2, cb_lip, abs(zi - zo)]);
                }
            }
            oct_prism();
        }
        // carrier slot
        translate([-cb_x - 1, y_cf - cb_clear, port ? ze - cb_grip - 1 : ze - cb_clear])
            cube([2 * cb_x + 2, pcb_t + 2 * cb_clear, cb_grip + 1 + cb_clear]);
        // brass piece holes
        for (b = cb_pts(port)) seg(b[0] - b[1] * 10, b[0] + b[1] * 10, 2 * gr);
        if (port) {   // SuperMini + USB-C on the carrier's front: no front lip there; plug clearance
            translate([sx(usb_s) - 9.5, y0 - 1, L - 6]) cube([19, y_cf - y0 + 1, 7]);
            translate([sx(usb_s) - usb_w / 2, y_usb - usb_h / 2, L - 6]) cube([usb_w, usb_h, 7]);
        }
    }
}
// print: outer end face down
module carrier_bar_print(port) {
    if (!port) carrier_bar(false);
    else translate([0, 0, L]) mirror([0, 0, 1]) carrier_bar(true);
}

// ---------------------------------------------------------------------
// Display clamp: glued to the carrier bar's front face; full height under
// the bar (bar front face to the bezel / panel back), then a thinner finger
// onto the panel's back edge
// ---------------------------------------------------------------------
module display_clamp(port = false) {
    zo = port ? L : 0;
    zb = port ? z_c0 + pcb_z - cb_grip : z_c0 + cb_grip;           // bar's inner end
    zd = port ? z_d0 + lcm_z - dc_over : z_d0 + dc_over;            // finger tip
    y0 = y_cf - cb_clear - cb_lip;                                  // bar's front face
    difference() {
        union() {
            translate([dc_x[0], y_db, min(zo, zb)]) cube([dc_x[1] - dc_x[0], y0 - y_db, abs(zb - zo)]);
            translate([dc_x[0], y_db, min(zo, zd)]) cube([dc_x[1] - dc_x[0], dc_t, abs(zd - zo)]);
        }
        if (port) translate([sx(usb_s) - 9.5, -1, L - 10]) cube([19, 20, 11]);   // SuperMini + USB-C: same gap as the bar
    }
}
module display_clamp_print(port) {   // outer end face down
    if (!port) display_clamp(false);
    else translate([0, 0, L]) mirror([0, 0, 1]) display_clamp(true);
}

// ---------------------------------------------------------------------
// Touch holder: local frame X = u along face 6 from V6, Y inward from the
// face plane, Z along the length (origin at V6, z = tch_z)
// ---------------------------------------------------------------------
function tch_frame() = [v3(V[tch_face], tch_z), v3(E(tch_face)), v3(N(tch_face)), [0, 0, 1]];
tch_ue  = side_len(tch_face) - rail_s;               // rail 7's leg end (glue face)
tch_th  = tch_skin + tch_pcb;
tch_zh  = tch_h / 2 + 0.15 + (tch_wire + 0.2) / 2;   // wire end holes, against the module's ends (wire bends in beside it)
tch_hz  = tch_holes ? 2 * (tch_zh + (tch_wire + 0.2) / 2 + tch_end) : tch_h + 0.3 + 2 * tch_end;
tch_wl  = tch_holes ? tch_zh : tch_h / 2 - 0.3;      // wire half-length
tch_win = [tch_w - 2 * tch_lip, tch_h - 2 * tch_lip];
tch_nw  = floor(tch_win[0] / tch_pitch);
function tch_wu(i) = tch_u - (tch_nw - 1) * tch_pitch / 2 + i * tch_pitch;
module touch_holder_local() {
    difference() {
        union() {
            translate([w_a, ri, -tch_hz / 2]) cylinder(r = jr, h = tch_hz);
            translate([w_a, 0, -tch_hz / 2]) cube([tch_ue - w_a, tch_th, tch_hz]);
        }
        translate([w_a, ri, -tch_hz]) cylinder(r = gr, h = 2 * tch_hz);                  // brass piece hole
        translate([w_a - 5, -5, tch_gap[0] - tch_z]) cube([5 + jr + 0.2, 15, tch_gap[1] - tch_gap[0]]);   // boss gap
        translate([tch_u - tch_w / 2 - 0.15, tch_skin, -tch_h / 2 - 0.15])                  // module pocket, from inside
            cube([tch_w + 0.3, 10, tch_h + 0.3]);
        translate([tch_u - tch_win[0] / 2, -1, -tch_win[1] / 2]) cube([tch_win[0], 10, tch_win[1]]);   // window
        for (i = [0:tch_nw - 1]) let(u = tch_wu(i)) {                                       // wire grooves + end holes
            translate([u - (tch_wire + tch_groove) / 2, -1, -tch_wl]) cube([tch_wire + tch_groove, 1 + tch_wire, 2 * tch_wl]);
            if (tch_holes) for (sz = [-1, 1]) translate([u, -1, sz * tch_zh]) rotate([-90, 0, 0]) cylinder(d = tch_wire + 0.2, h = 10, $fn = 12);
        }
    }
}
module touch_holder() {
    f = tch_frame();
    difference() {
        intersection() { multmatrix(M(f[0], f[1], f[2], f[3])) touch_holder_local(); oct_prism(); }
        for (p = pieces) seg(p[0], p[1], 2 * gr);
    }
}
module touch_holder_print() {    // outer face down
    f = tch_frame();
    multmatrix([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])
        multmatrix(Minv(f[0], f[1], f[2], f[3])) touch_holder();
}
module touch_module() {          // PCB + parts block (for checks and the render)
    f = tch_frame();
    multmatrix(M(f[0], f[1], f[2], f[3])) {
        translate([tch_u - tch_w / 2, tch_skin, -tch_h / 2]) cube([tch_w, tch_pcb, tch_h]);
        translate([tch_u - tch_w / 2 + 1, tch_th, -tch_h / 2 + 3]) cube([tch_w - 2, tch_parts, tch_h - 6]);
    }
}
module touch_wires() {
    f = tch_frame();
    multmatrix(M(f[0], f[1], f[2], f[3])) for (i = [0:tch_nw - 1]) let(u = tch_wu(i)) {
        seg([u, tch_wire / 2, -tch_wl], [u, tch_wire / 2, tch_wl], tch_wire);
        if (tch_holes) for (sz = [-1, 1]) seg([u, tch_wire / 2, sz * tch_zh], [u, tch_th + 0.8, sz * tch_zh], tch_wire);
    }
}

// ---------------------------------------------------------------------
// Sensor holders: a pad just inside face k, between its two long pieces
// (closed holes). Local frame: X along the face from its middle, Y inward
// from the face plane, Z along the length; the board sits on the inner side
// ---------------------------------------------------------------------
function sens_frame(sn) = let(k = sn[1], W = side_len(k))
    [v3(V[k] + E(k) * W / 2, sn[2]), v3(E(k)), v3(N(k)), [0, 0, 1]];
function sens_len(sn) = sn[4] + (sn[6] == "end" ? 4.6 : sn[5] ? 2 : 1);   // pad length along z
module sensor_holder_local(sn) {
    W = side_len(sn[1]); xp = W / 2 - w_a; h = sens_len(sn); yi = ri + jr;
    difference() {
        union() {
            for (x = [-xp, xp]) translate([x, ri, -h / 2]) cylinder(r = jr, h = h);
            translate([-xp, yi - sens_t, -h / 2]) cube([2 * xp, sens_t, h]);
        }
        for (x = [-xp, xp]) translate([x, ri, -h]) cylinder(r = gr, h = 2 * h);
        if (len(sn[8]) == 2)                                                                     // boss gap (neighbour's clip)
            translate([xp - jr - 0.1, -5, sn[8][0] - sn[2]]) cube([jr + 5, 15, sn[8][1] - sn[8][0]]);
        if (sn[5]) let(wx = min(sn[3] / 2 - 1.5, xp - jr - 0.8))                               // window, clear of the bosses
            translate([-wx, -1, -sn[4] / 2 + 1.5]) cube([2 * wx, 10, sn[4] - 3]);
        if (sn[6] != "none") for (x = [-1, 1], z = [-1, 1])                                     // tie holes
            translate(sn[6] == "side" ? [x * (sn[3] / 2 + 1), -1, z * (sn[4] / 2 - 2)]
                                      : [sn[7] + x * sn[3] / 4, -1, z * (sn[4] / 2 + 1)])
                rotate([-90, 0, 0]) cylinder(d = wire_hole, h = 10, $fn = 12);
    }
}
module sensor_holder(n) {      // assembly coords
    sn = sensors[n]; f = sens_frame(sn);
    difference() {
        intersection() { multmatrix(M(f[0], f[1], f[2], f[3])) sensor_holder_local(sn); oct_prism(); }
        for (p = pieces) seg(p[0], p[1], 2 * gr);
    }
}
module sensor_holder_print(n) {  // board side down
    sn = sensors[n]; f = sens_frame(sn);
    multmatrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, ri + jr], [0, 0, 0, 1]])
        multmatrix(Minv(f[0], f[1], f[2], f[3])) sensor_holder(n);
}
module sensor_boards() {
    for (sn = sensors) let(f = sens_frame(sn)) multmatrix(M(f[0], f[1], f[2], f[3]))
        translate([sn[7] - sn[3] / 2, ri + jr, -sn[4] / 2]) cube([sn[3], 1.6, sn[4]]);
}

// ---------------------------------------------------------------------
// Assembly
// ---------------------------------------------------------------------
grey  = "#8c9096";
black = "#26272b";
brass = "#c9a44c";
steel = "#d8dadf";

module internals() {
    color("#111") translate([sx(s_d0), y_df, z_d0]) cube([lcm_s, lcm_t, lcm_z]);
    color("#2a6fdb") translate([sx(aa_s0), y_df - 0.05, aa_z0]) cube([aa_s, 0.1, aa_z]);
    color("#1f7a3a") translate([sx(s_c0), y_cf, z_c0]) cube([pcb_s, pcb_t, pcb_z]);
    color("#203060") translate([sx(usb_s) - 9, y_cf - 1, z_c0 + pcb_z - 23]) cube([18, 1, 23]);
    color(steel) translate([sx(usb_s) - 4.5, y_cf - 1 - 3.2, z_c0 + pcb_z - 7.3 + 0.5]) cube([9, 3.2, 7.3]);
    color("#5b4fa8") for (dz = [-1, 1])
        translate([sx(face_w / 2) - pack_len / 2, y_pf + pack_t / 2, L / 2 + dz * pack_t / 2])
            rotate([0, 90, 0]) cylinder(d = 18.2, h = pack_len);
}
module brass_frame() {          // straight pieces only
    for (p = pieces) seg(p[0], p[1], frame_wire);
}
module brass_inside() {
    for (i = gnd_rails) translate([gnd_pt[i][0], gnd_pt[i][1], gnd_z0]) cylinder(d = gnd_rod, h = L - 2 * gnd_z0, $fn = 16);
    // link: straight out through each groove's slot, then behind the carrier
    // (the vertical runs pass just outside the carrier's edges)
    let(a = gnd_pt[0], b = gnd_pt[7], yl = y_cb + 1.5, za = gnd_link_z, ao = a + N(0) * 2.6, bo = b + N(6) * 2.6) {
        wire(v3(a, za), v3(ao, za)); wire(v3(ao, za), [ao[0], yl, za]);
        wire([ao[0], yl, za], [bo[0], yl, za]);
        wire([bo[0], yl, za], v3(bo, za)); wire(v3(bo, za), v3(b, za));
    }
    for (m = m_pads) let(p = [sx(s_c0 + m[0]), (y_cf + y_cb) / 2, z_c0 + m[1]], g = gnd_pt[m[2]])
        wire(p, [g[0], g[1], p[2]]);
    for (zr = rod_z) xcyl(inpt(1, ri)[0] + 2.4, inpt(6, ri)[0] - 2.4, rod_y, zr, pack_rod);
}
module assembly() {
    color(black) screen_frame();
    color(grey) for (i = [1:6], port = [false, true]) junction(i, port);
    color(grey) for (x = tray_x) translate([x, 0, 0]) pack_tray();
    color(grey) for (port = [false, true]) carrier_bar(port);
    color(black) for (port = [false, true]) display_clamp(port);
    color(grey) touch_holder();
    color(grey) for (n = [0:len(sensors) - 1]) sensor_holder(n);
    if (show_internals) { internals(); color("#1d5e8c") { sensor_boards(); touch_module(); } }
    if (show_brass) color(brass) touch_wires();
    if (show_brass) color(brass) { brass_frame(); brass_inside(); }
}

// ---------------------------------------------------------------------
// Print orientation
// ---------------------------------------------------------------------
module pack_tray_print() { translate([0, 0, tray_w / 2]) rotate([0, -90, 0]) pack_tray(); }
module plate_part(name) { for (p = plates) if (p[0] == name) module_plate(p[1], p[2]); }

module print_layout() {
    screen_frame_print();
    for (i = [1:6], p = [0:1]) translate([-50 + (i - 1) * 16, -75 - p * 16, 0]) junction_print(i, p == 1);
    for (j = [0:1]) translate([110, -100 - j * 12, 0]) pack_tray_print();
    for (p = [0:1]) translate([0, 95 + p * 22, 0]) carrier_bar_print(p == 1);
    for (p = [0:1]) translate([0, 60 + p * 12, 0]) display_clamp_print(p == 1);
    translate([60, 60, 0]) touch_holder_print();
    for (n = [0:len(sensors) - 1]) translate([-60 + n * 40, 150, 0]) sensor_holder_print(n);
    for (j = [0:len(plates) - 1]) translate([20 + j * 32, 150, 0]) plate_part(plates[j][0]);
}

if (part == "assembly") assembly();
else if (part == "print_layout") print_layout();
else if (part == "screen_frame") screen_frame_print();
else if (part == "pack_tray") pack_tray_print();
else if (part == "carrier_bar") carrier_bar_print(false);
else if (part == "carrier_bar_port") carrier_bar_print(true);
else if (part == "display_clamp") display_clamp_print(false);
else if (part == "touch_holder") touch_holder_print();
else if (part == "display_clamp_port") display_clamp_print(true);
else {
    for (i = [1:6]) {
        if (part == str("junction", i)) junction_print(i, false);
        if (part == str("junction", i, "_port")) junction_print(i, true);
    }
    for (p = plates) if (part == str("plate_", p[0])) module_plate(p[1], p[2]);
    for (n = [0:len(sensors) - 1]) if (part == str("holder_", sensors[n][0])) sensor_holder_print(n);
}
