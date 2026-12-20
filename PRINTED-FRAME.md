# Printed frame – change plan for the v5 desk buddy

Plan to replace the **2 mm brass-rod frame** with a **3D-printed open frame** in black and grey. It is a skeleton like the brass one: the faces stay open, so the parts inside stay visible. The wiring inside stays **0.7 mm brass wire**. The four status LEDs move from a row on the top rail to scattered places all round the body.

Status: **first 3D model done** (2026-12-18): [`frame/frame.scad`](frame/frame.scad), described in section 9. [`Design-v5.drawio`](Design-v5.drawio), [`COMPONENTS.md`](COMPONENTS.md) and [`PCB-PLAN.md`](PCB-PLAN.md) still describe the brass frame. The carrier PCB doesn't change.

---

## 1. What changes

| Item | Brass frame (now) | Printed frame (new) |
|---|---|---|
| Structure | 2 mm brass rod: 2 end frames and 8 depth rails, soldered | Printed in PETG (or ASA): 2 end frames and 8 depth rails, black and grey |
| Ground (GND) | The frame itself is GND. Every module's GND, the LED cathodes and the carrier's 5 ground islands go to it | Plastic doesn't conduct. A **brass GND bus** inside the frame does this job (section 4) |
| Holding the parts | Brass wires and straps: carrier on W16–W19, cell on two 1.5 mm straps, SHT30 on a 1.5 mm bar, GY-45 on its GND wire W31 | Printed mounts: clips, cradles and screw bosses (section 3). The brass wires only carry current |
| Status LEDs | 4 in a row on the top rail above the display, cathodes soldered to the rail | 4 scattered round the body in printed sockets (section 5) |
| WiFi | The brass frame sits near the SuperMini's antenna | No metal frame, so the antenna is less shielded: expect better range |
| Pack straps | Brass straps round the cell are GND: a nicked cell wrap touching them bypasses the protection | Printed cradle: nothing conductive touches the cell cans |

---

## 2. The frame

### Shape and size

Keep the v5 shape: the screen face, 96 mm, and 7 equal sides of 27.7 mm, with all 8 corners on a Ø102.2 mm circle. That keeps the 7 stable sides and the screen angles the firmware expects (sides 0–6).

**Length needs to grow.** The brass frame is 50 mm long: the display (42.72 mm) plus 3.6 mm at each end, which only works with 2 mm rod. A printed end frame must be about 3–4 mm thick to be strong enough:

| End-frame thickness | Clearance to the display | Frame length needed |
|---|---|---|
| 3 mm | 0.5 mm each end | about 50 mm (tight) |
| 4 mm | 0.5 mm each end | about **52–53 mm** (recommended) |

The cross-section (88 × 100 mm) can stay as it is. The rails get thicker, so the space inside shrinks by about 1–1.5 mm per side. Check that the 18650 pack, the TP4056 module and the buck-boost still fit (section 7).

### Parts to print

| Part | Qty | Colour (suggestion) | Notes |
|---|---|---|---|
| End frame, far end | 1 | Grey | Octagon outline, 4 × 4 mm section. Sockets for the depth rails; mounts for the TP4056 module |
| End frame, port end | 1 | Grey | Same outline, with openings for the USB-C and the slide switch SW3 |
| Depth rail | 8 | Black | About 5 × 5 mm square, or Ø5 mm round, pegged into both end frames. Some rails carry LED sockets and clips for the GND bus |
| Display bezel / clips | 1 set | Black | Holds the display at the screen face, in place of the brass clips |
| Pack cradle | 1 | Grey | Holds the 2 × 18650 pack (about 37 × 18.5 × 65 mm) with a 0.5 mm gap round it, open sides for cooling |
| Module brackets | 3–4 | Grey | TP4056 module, buck-boost, SHT30 and GY-45 (section 3) |

- **Material:** PETG or ASA. Avoid PLA: it softens at about 55–60 °C, and the TP4056 turns about 1 W into heat while charging at 1 A, right beside the cells.
- **Two colours without a two-colour printer:** print the rails in black and the end frames and mounts in grey, then join them with pegs and glue (CA glue or epoxy). A single-piece print with a filament change part-way up also works, but the colour split then follows layer height, not the parts.
- **Printing:** print the end frames flat, and the rails lying down. Give the rail pegs a 0.2 mm clearance and glue them.
- **Feet:** the frame rests on its rails on any side. Add small rubber pads, or print the rails with a flat face on the outside, so it doesn't slide or scratch the desk.

---

## 3. Mounts (in place of the brass supports)

| Part | Brass frame (now) | Printed frame (new) |
|---|---|---|
| Display | Clips at the screen face | Printed bezel or 4 corner clips. Leave room for the FPC tail folded behind it |
| Carrier PCB | Brass wires W16–W19 and W34 from pads M1–M4 and GND-D to the rails | 4 printed standoffs (5 mm tall, keeping the 5 mm gap behind the display), with an M2 screw or a printed clip over each corner. The M pads still take brass wires, now to the GND bus (section 4) |
| 18650 pack | Two 1.5 mm brass straps to the side rails | Printed cradle, plus a strap of Kapton, Velcro or a cable tie. Keep a foam pad between the pack and the carrier |
| TP4056 module | Stood in the far-end gap on its legs W5–W7 | Slot in the far-end frame. Legs W5–W7 still go to pads 5V, GND-F1 and GND-F2. Leave air round it |
| Buck-boost (MD0829) and SW3 | Brass bracket at the top port corner | Bracket printed into the port-end frame: the switch slider pokes out of a slot beside the USB-C opening |
| SHT30 | 1.5 mm brass holder bar between the back rails | Printed bar or clip across the back. Keep it open to the air and away from the TP4056 |
| MMA8452 (GY-45) | Held rigid by its GND wire W31 to the back rail | Screwed (M2) or glued to a printed pad on the back. **It must be rigid**: the firmware reads which side is down from it |

---

## 4. Ground without a metal frame

The brass frame was the GND conductor. A printed frame isn't, so **this section must be built, not skipped.** The carrier's ground copper is split into **5 islands** that only join through the frame wires (pads M1–M4 and GND-D; see [`PCB-PLAN.md`](PCB-PLAN.md) section 5). If they aren't joined, parts of the board have no ground. The bench test showed this: the backlight stayed dark until GND-D was grounded.

**Build a brass GND bus:**

- Use **1.5 mm brass rod** (the rod freed from the old pack straps and SHT30 bar). Run it as a loop behind the carrier, round the edge of the board, held in printed clips on the rails.
- Solder these to the loop:
  - the carrier pads **M1, M2, M3, M4 and GND-D**, by short 0.7 mm brass wires (the old W16–W19 and W34, now much shorter);
  - the **buck-boost GND** (old W10), the **SHT30 GND** (old W15) and the **GY-45 GND** (old W31);
  - the **LED cathodes** (old W24–W27), or a branch of the bus that runs to them.
- One extra 0.7 mm wire can take the bus to the LEDs on the far side of the body (section 5).

**Check before fitting the pack:** with power off, measure continuity from each of M1, M2, M3, M4 and GND-D to the SuperMini's GND pin. Every one must read about 0 Ω.

The GND bus is U3's OUT−, the protected −. As before, the pack's − (U3 B−, wire W1) and the cell cans must never touch it.

---

## 5. Status LEDs round the body

Four 3 mm LEDs, scattered so that at least one shows whichever side the buddy rests on. Each sits in a printed socket on a rail or an end frame, with its lens flush with the outside of the frame. It must not stick out, because the frame rests on its rails.

**Starting positions** (picked to spread round the body; move them on the 3D model if a wire route is awkward). Distances are measured from the far end, along the length.

| LED | GPIO | Where | Approximate position |
|---|---|---|---|
| LED1 | 7 | Rail between sides 1 and 2 | 12 mm from the far end |
| LED2 | 6 | Rail between sides 3 and 4 | 37 mm from the far end |
| LED3 | 5 | Far-end frame, middle of the side 0 edge | On the end face |
| LED4 | 4 | Rail between sides 5 and 6 | 24 mm from the far end |

Rules for moving them:

- Keep them away from the **port end's top corner** (USB-C, switch and buck-boost) and from the **SuperMini's antenna end**.
- Keep each anode wire at least 3 mm from the pack and 2.5 mm from other bare wires. Use heatshrink where a route has to pass closer.

**Wiring** (the circuit doesn't change):

- **Anode (long leg):** GPIO → R21–R24 on the carrier → pads L1–L4 → a 0.7 mm brass wire (W20–W23) → the LED. The routes are now longer (about 40–110 mm instead of 25 mm) and depend on the final positions.
- **Cathode (flat side):** a short brass wire (W24–W27) to the nearest point on the GND bus.
- The resistors stay on the carrier side, so if an anode wire touches GND the current is still limited.
- **Firmware:** no change. Same GPIOs (7, 6, 5, 4), same PWM.
- **3 LEDs only:** leave out LED4, R24 and wires W23 and W27, as before.

The LEDs no longer face the viewer in a row, so a single LED's meaning, such as charging or WiFi, should be shown by colour or blink pattern rather than by position.

---

## 6. Brass wiring changes

| Wire | Before | After |
|---|---|---|
| W1, W2, W5–W9, W11–W14, W28–W30, W32, W33 | Unchanged connections | Same connections. Re-measure the lengths on the new model: the frame is longer and the parts move slightly |
| W10 | Buck-boost GND → frame rail | Buck-boost GND → GND bus |
| W15 | SHT30 GND → frame | SHT30 GND → GND bus |
| W16–W19, W34 | Carrier M1–M4, GND-D → frame rails (they also held the carrier) | Carrier M1–M4, GND-D → GND bus (electrical only; printed standoffs hold the carrier) |
| W20–W23 | LED anodes → pads L1–L4, 25 mm each | Same pads, new routes to the scattered LEDs, about 40–110 mm |
| W24–W27 | LED cathodes → top rail | LED cathodes → GND bus |
| W31 | GY-45 GND → back rail (also its main anchor) | GY-45 GND → GND bus (a printed pad holds it now) |
| New: W35 | — | GND bus loop, 1.5 mm brass rod, about 180–220 mm (measure on the model) |

Because the inside is on show, route the brass neatly: bends on a 1:1 printout, parallel runs, and matching heatshrink colours. The visible wiring becomes part of the look.

---

## 7. Effects to check

- **Fit:** the thicker rails take up space, and the 18650 pack is a different shape from the 32700. Draw the pack, the TP4056 module, the buck-boost and C9 in the new frame before printing. The thinner pack (18.5 mm instead of 32 mm) may free room behind the carrier, for example for C9.
- **Weight and balance:** the brass frame weighed about 26 g; a printed one weighs about 15–25 g (estimate). The 18650 pack weighs about 95 g against the 32700's 141 g. The stability margins on the drawing assume the old weights, so re-check that every side still rests steadily, especially sides 0 and 6 (5.7 mm margin).
- **WiFi:** better than with the brass frame. Test range with the pack fitted.
- **Heat:** the TP4056 at 1 A gives off about 1 W. In a printed frame nothing carries that heat away, so leave its face open and keep it a few mm from the cells and the SHT30. The SHT30 will still read a little high while charging.
- **Safety:** nothing metal now touches the cells except their own wires, which is safer than the brass straps. Still fit the fish-paper rings and wrap the pack.

---

## 8. Next steps

1. Measure the real parts: the 18650 pack, TP4056 module, MD0829 buck-boost, SuperMini and display, as in Phase 0 of [`PCB-PLAN.md`](PCB-PLAN.md).
2. ~~Model the frame in CAD~~ Done: [`frame/frame.scad`](frame/frame.scad), edges only with brass-hung mounts (section 9). Still to do: place the module plates and add a mount for SW3.
3. Print the far ring and two rails first: check the screw fit, the GND rod groove, an LED socket and the USB-C opening.
4. Update [`Design-v5.drawio`](Design-v5.drawio), the wire list in [`COMPONENTS.md`](COMPONENTS.md) and [`PCB-PLAN.md`](PCB-PLAN.md) (mounting row and the "frame = GND" notes) once the positions are fixed.
5. Build order: carrier on its standoffs → GND bus and its wires (check continuity) → modules in their brackets → LEDs → sensors → pack last, switch off.

---

## 9. 3D model: [`frame/frame.scad`](frame/frame.scad)

**Design (2026-12-18): print the edges only, and hang everything inside on brass.** Only the 24 edges of the prism are printed: 2 end rings and 8 corner rails. The faces are completely open. The display, carrier, pack and modules sit on small printed mounts, joined to the edges by brass wire and rod. The screws at the corners stay visible (exposed hardware).

This replaces the earlier panel-and-bezel model. STLs are **not exported yet**: run `frame/export.sh` once the design is final.

![Assembly, screen side](frame/frame-preview.png)
![Assembly, port end](frame/frame-preview-back.png)

### How to use it

1. Install OpenSCAD.
   - With Homebrew: `brew install --cask openscad@snapshot`. The stable package is disabled in Homebrew.
   - Without Homebrew: download it from openscad.org.
2. Open `frame/frame.scad` and press F5.
   - **Window → Customizer** shows the settings: `part`, `explode`, `show_internals`, `show_brass`, and every size.
   - Sizes marked *(measure)* are estimates.
3. When the design is final, run `frame/export.sh`. It writes every part to `frame/stl/`, already in print position.

### Printed parts

| Part | `part` | Qty | Colour | Print | Notes |
|---|---|---|---|---|---|
| Far end ring | `ring_far` | 1 | Grey | Flat, outer face down | 4.5 × 4 mm octagon outline. Holds the LED3 socket (side 0), the side numbers 0–6 (engraved), the sockets for the GND rods, and 0.9 mm wire anchor holes in its inner edge |
| Port end ring | `ring_port` | 1 | Grey | Flat, outer face down | Same as the far ring, plus the USB-C opening |
| Corner rail | `rail0`–`rail7` | 8 | Black | Standing on its end | Angle section, 4.5 mm on each face and 3.8 mm thick, 45 mm long.<br>Rails 0 and 7 (screen corners) have a groove for the GND rod.<br>Rails 1–6 have 0.9 mm wire anchor holes every 8 mm.<br>Rails 2, 4 and 6 hold LED1, LED2 and LED4.<br>Rails 1 and 6 hold the pack rods |
| Display frame | `display_frame` | 1 | Black | Front face down | Thin frame: a 1.0 mm lip in front of the display and 0.8–1.5 mm walls. The window sits over the active area. Has an FPC exit at the screen bottom and 4 wire ears |
| Pack tray | `pack_tray` | 2 | Grey | On its side | A strip behind the pack. It snaps onto both pack rods |
| Module plate | `plate_tp4056`, `plate_md0829`, `plate_sht30`, `plate_gy45` | 1 each | Grey | Flat | 1.6 mm plate with 4 wire holes at the corners and a slot for a cable tie. Hang it anywhere by 4 wires to the anchor holes |

- **Printed volume:** frame and mounts are about **22 cm³, roughly 25–28 g in PETG**; the module plates add about 3 cm³. The earlier panel model was 29 cm³, the braced one 42.5 cm³.
- **Material:** PETG or ASA (section 2), 0.2 mm layers, 3–4 walls, no supports.

### Brass and hardware

| Item | Qty | Job |
|---|---|---|
| M2 × 10 countersunk screw | 16 | Rings to rails: one through each ring corner into the rail end. The heads show on both end faces |
| 1.5 mm brass rod, 49 mm | 2 | **GND bus**: one rod in the groove of rail 0 and one in rail 7, with each end pushed 2 mm into a ring socket |
| 0.7 mm brass wire | — | GND link between the two rods, behind the carrier (W35). The carrier hangers M1–M4 and GND-D (W16–W19, W34) and the 4 display-frame hangers are all soldered to the GND rods |
| 1.5 mm brass rod, about 97 mm | 2 | **Pack rods**: rail 1 to rail 6, just past each end of the pack. The pack trays clip onto them, and the rods also stop the pack sliding along the length |
| 0.7 mm brass wire | 4 per plate | Module plates to the anchor holes. Bend a 2 mm leg into the hole and fix it with a drop of CA glue |
| 3 mm LED | 4 | Pushed in from inside until the flange stops. Rails 2, 4 and 6 point them out through the corner, so each one shows on both faces |

### How the inside is held

- **GND = brass, as in the original design.** The carrier's GND islands join through M1–M4 and GND-D to the two GND rods, exactly as they joined the brass frame before (section 4). The display hangers, LED cathodes (W24–W27) and module GNDs (W10, W15, W31) also go to the rods or the link.
- **Carrier:** it hangs on its 4 corner wires, 5 mm behind the display, as in the brass design. Bend the wires on a printed 1:1 jig so the gap stays even.
- **Display:** it sits in the frame's pocket. Hold it with a thin strip of double-sided tape. The frame hangs on 4 short wires (about 10 mm) soldered to the GND rods. Its front sits 0.6 mm behind the screen-face plane.
- **Pack:**
  - The carrier side has a 1 mm foam pad.
  - The back rests on the two trays.
  - The ends are stopped by the pack rods.
  - A cable tie round the pack and both trays stops it shifting sideways.
- **Modules:** these are not placed in the model yet. Hang each plate from the nearest anchor holes; there is about 30 mm of free depth behind the pack.
  - TP4056: keep it a few mm from the cells (section 7).
  - MD0829: hang it near SW3 at the port end.
  - GY-45: it must be rigid, so use 4 short, tight wires.

### Assembly order

1. Lay the GND rods in rails 0 and 7.
2. Screw all 8 rails to the far ring (M2 × 10).
   - Put the pack rods into rails 1 and 6 before those two are screwed down.
3. Put the port ring on and screw it down. The rails, the GND rods and the pack rods all go into it.
4. Hang the display frame with the display fitted, then the carrier (M1–M4, GND-D), and solder the GND link.
   - **Check continuity:** M1–M4, GND-D and the SuperMini GND must all read about 0 Ω to the rods.
5. Fit the LEDs, the module plates, and the rest of the brass wiring.
6. Fit the pack last, with the switch off.

### Still to do

- Place the module plates in the model once the modules are measured.
- Add a mount for **SW3**: it is not modelled, and the ends are now open.
- Check the real 18650 pack length. The pack rods sit 2.6 mm past each end of the pack.
