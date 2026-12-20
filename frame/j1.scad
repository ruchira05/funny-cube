// =====================================================================
//  J1 – junction at corner V1 (standalone copy from frame.scad)
//
//  The 3-way joint at V1, the corner between side face 0 (screen-bottom
//  side) and back-side face 1. Holes:
//    - 2 upright 1.6 mm holes for the two long pieces (along the length)
//    - 2 sideways 1.6 mm holes for the two end-edge pieces
//    - 1 sideways socket for the 1.5 mm pack rod (the arm)
//  Printed end face down, as placed here. The pack-rod arm starts about
//  1.8 mm above the bed: use support "on build plate only" under it.
//
//  Geometry and values match frame.scad (Dec 2026). If you change a value
//  here, change it in frame.scad too.
// =====================================================================

port = false;        // false = far-end J1, true = port-end J1 (mirror image)

/* [Frame shape] */
face_w = 72;
L      = 49;
R      = 51.1;
base_w = 96;

/* [Brass pieces + junction] */
frame_wire = 1.6;
w_skin     = 0.6;
w_a        = 2.0;
w_b        = 1.6;
sock_clear = 0.15;   // hole clearance (diametral). Too tight on the test print: drill 1.7 mm, or raise this
j_wall     = 1.0;
j_sleeve   = 6.0;
j_stop     = 1.2;

/* [Pack rod] */
pack_rod     = 1.5;
pack_w       = 37;
pack_rod_gap = 2.0;

$fn = 40;

// ---------------------------------------------------------------------
// Geometry (same as frame.scad)
// ---------------------------------------------------------------------
kx  = face_w / base_w;
a_s = 2 * asin(base_w / (2 * R));
a_k = (360 - a_s) / 7;
d0  = R * cos(a_s / 2);
th0 = 270 - a_s / 2;
V = [for (i = [0:7]) let(t = th0 - i * a_k) [kx * R * cos(t), d0 + R * sin(t)]];

function E(k) = let(d = V[(k + 1) % 8] - V[k]) d / norm(d);
function N(k) = let(e = E(k)) [e[1], -e[0]];
function side_len(k) = norm(V[(k + 1) % 8] - V[k]);
function bis(i) = let(b = N((i + 7) % 8) + N(i)) b / norm(b);
function cdist(i, t) = t / (bis(i) * N(i));
function inpt(i, t) = V[i] + bis(i) * cdist(i, t);
function v3(p, z = 0) = [p[0], p[1], z];

ri = frame_wire / 2 + w_skin;
gr = (frame_wire + sock_clear) / 2;
jr = gr + j_wall;
function cp(i, port) = v3(inpt(i, ri), port ? L - w_b : w_b);
function fp(k, u, z) = v3(V[k] + E(k) * u + N(k) * ri, z);
function jc(i, f, port) = fp(f, f == i ? w_a : side_len(f) - w_a, port ? L - w_b : w_b);
function jdirs(i, f, port) = [v3(f == i ? E(i) : -E(f)), [0, 0, port ? -1 : 1]];

pk_z0 = L / 2 - pack_w / 2;
rod_z = [pk_z0 - pack_rod_gap, L - pk_z0 + pack_rod_gap];
rod_y = inpt(1, ri)[1];

module oct_prism() { linear_extrude(L) polygon(V); }
module seg(p, q, d) {
    v = q - p; h = norm(v);
    translate(p) rotate([0, acos(v[2] / h), atan2(v[1], v[0])]) cylinder(d = d, h = h);
}

// ---------------------------------------------------------------------
// Junction (assembly coords), then placed for printing
// ---------------------------------------------------------------------
module junction(i, port = false) {
    fs = [(i + 7) % 8, i];
    P = cp(i, port);
    px = (i == 1) ? [1, 0, 0] : [-1, 0, 0];
    pP = [P[0], rod_y, port ? rod_z[1] : rod_z[0]];
    difference() {
        intersection() {
            union() {
                for (f = fs) let(C = jc(i, f, port)) for (d = jdirs(i, f, port)) seg(C, C + d * j_sleeve, 2 * jr);
                hull() for (f = fs) translate(jc(i, f, port)) sphere(r = jr);
                if (i == 1 || i == 6)
                    hull() { translate(pP) sphere(d = 4.4); translate(pP + px * 7) sphere(d = 4.4); }
            }
            oct_prism();
        }
        for (f = fs) let(C = jc(i, f, port)) for (d = jdirs(i, f, port))
            seg(C + d * j_stop, C + d * (j_sleeve + 1), 2 * gr);
        if (i == 1 || i == 6) seg(pP + px * 2.4, pP + px * 12, pack_rod + sock_clear);
    }
}
module junction_print(i, port) {
    P = cp(i, port);
    if (!port) translate([-P[0], -P[1], 0]) junction(i, false);
    else translate([-P[0], -P[1], 0]) translate([0, 0, L]) mirror([0, 0, 1]) junction(i, true);
}

junction_print(1, port);
