# Carrier PCB – design plan

Plan for the small carrier PCB that sits behind the display in the v5 desk buddy ([`Design-v5.drawio`](Design-v5.drawio), parts in [`COMPONENTS.md`](COMPONENTS.md)). The board is made at home by **toner transfer**, so everything below is chosen for a single-sided, hand-etched, hand-soldered board.

Status: **first layout done** (Phase 2 draft, KiCad 10 project in [`pcb/`](pcb/)): DRC clean, matches the schematic. Pad positions for the SuperMini and the display tail are still estimates: Phase 0 (measuring the real parts) can move them, and the layout is then regenerated.

---

## 1. What the board is

| Item | Value |
|---|---|
| Size | **60.3 × 44.4 mm** (same width as the display panel; runs from 3.6 mm in from the far end to 2 mm short of the port end) |
| Material | Single-sided FR4, 1.6 mm, 35 µm copper |
| Copper side | **Front** (the side facing the display) |
| Mounting | Four brass wires (W16–W19) from the corner pads M1–M4 to the screen-face rails, plus W34 from pad GND-D. They also join the board's GND to the frame |
| Gap in front | About 5 mm between the board and the back of the display: every part on the front must be **4.5 mm tall or less** |
| Gap behind | The cell is only 1–1.5 mm behind the board over most of its area: nothing may stick out of the back except flush-cut wire ends, covered with Kapton |

**Coordinates used in this plan**, looking at the copper (front) side with the display removed:

- **u** = distance from the board's bottom edge (screen bottom), 0–60.3 mm, pointing up the screen.
- **v** = distance from the far-end edge, 0–44.4 mm, pointing toward the port end (USB-C end).

### Why front copper

All the parts that need the most solder joints are on the front: the SuperMini (soldered flat by its castellated edge pads), the display's FPC tail, the resistors and capacitors, and the LED pads. Front copper lets all of them be soldered directly. Brass wires from the modules behind the board come through 1.0 mm holes and are soldered on the front.

The cost: a through-hole part on the front can't be soldered (its pins come out on the bare back). Every part on the board must be surface-mount, or have its legs bent flat onto pads.

---

## 2. What goes on the board

| Ref | Part | Footprint on the board | Notes |
|---|---|---|---|
| U1 | ESP32-S3 SuperMini | 2 rows of castellated pads, 2.54 mm pitch | Soldered flat, USB-C at the port-end edge. Pads stick out 1 mm past the module so the iron can reach |
| DS1 | Display FPC tail | 10 pads, 0.6 × 3.0 mm, 1.0 mm pitch | Finest feature on the board (0.4 mm gaps) |
| Q1, R1, R2, C16 | Backlight switch, current limit (on the K side), gate pull-down, display decoupling | SOT-23, 1206 | Next to the FPC pads |
| R4, C13 | Display power-on reset (10 kΩ to 3.3 V, 1 µF to GND) | 1206 | At FPC pin 2. Replaces the RST GPIO (see issue 5) |
| R10, R11, C11 | Battery-voltage divider | 1206 (C11 0805) | Top port-end corner, by the VSW pad |
| R12, R13 | USB-present divider | 1206 | Far end, by the 5V pad (TP5000 IN+) |
| R21–R24 | LED resistors | 1206 | Near the top edge |
| C10 | 3.3 V decoupling | 1206 | Next to the SuperMini 3V3 pin |
| C9 | 470 µF reserve, **off the board** | Two 1.0 mm holes (C9+, C9−) | Radial electrolytic standing on the back of the board at the port end, legs through the holes (issue 3) |
| — | Brass-wire pads | 1.0 mm holes, 2.2 mm pads (L1–L4: 2.0 × 1.5 mm lap pads, IO3: 2.0 × 1.2 mm, no hole) | VSW, 5V, 3V3-U, 3V3-S, SCL, SDA, ACC-INT, IO3 (spare), C9+, C9−, GND-B, GND-F1, GND-F2, M1–M4, GND-D, L1–L4 |

Off the board, joined by brass wires: the cell, the TP5000 charger, the protection board, the **on/off switch SW3** and the buck-boost (both outboard at the top port corner, issue 4), the SHT30, the **MMA8452 (GY-45)**, **C9** and the LEDs. No battery current crosses the carrier.

---

## 3. Netlist

GPIO numbers follow the pin map in issue 5 below (the same map is in [`COMPONENTS.md`](COMPONENTS.md#pin-map-esp32-s3-supermini-v5)).

| Net | Connects |
|---|---|
| **GND** | SuperMini GND · FPC pin 1 · Q1 source · R2, R11, R13 low ends · C9−, C10−, C11, C13, C16 · pads GND-B, GND-F1, GND-F2, M1–M4 and GND-D (frame) · buck-boost GND and GY-45 GND (off the board, brass to the frame) |
| **3V3** | SuperMini 3V3 · pad 3V3-U (buck-boost VOUT) · pad 3V3-S (SHT30 VIN, which also feeds the GY-45) · FPC pins 8 (VCC) and 9 (A) · R4 · C9+, C10+, C16 |
| **BAT** | Off the board, all brass: cell + · protection board B+ (W3) · TP5000 BAT+ (W8) · SW3 common (W2) |
| **VSW** | SW3 "on" contact → W33 → buck-boost VIN → W9 → pad VSW · R10 top |
| **5V** | SuperMini 5V · pad 5V (TP5000 IN+) · R12 top (a trace round the far and bottom edges) |
| VBAT_SENSE | R10/R11 midpoint · C11 · GPIO 1 |
| USB_SENSE | R12/R13 midpoint · GPIO 8 |
| SDA | GPIO 44 (RX) · pad SDA (SHT30 SDA, GY-45 SDA chained on). No pull-ups on the carrier: both modules have their own |
| SCL | GPIO 43 (TX) · pad SCL (SHT30 SCL, GY-45 SCL chained on) |
| ACC_INT1 | GPIO 2 · pad ACC-INT (brass wire to GY-45 INT1) |
| LCD_RST | FPC pin 2 · R4 · C13 (power-on reset, no GPIO) |
| LCD_SCK | GPIO 9 · FPC pin 3 |
| LCD_DC | GPIO 10 · FPC pin 4 |
| LCD_CS | GPIO 11 · FPC pin 5 |
| LCD_MOSI | GPIO 12 · FPC pin 6 |
| BL_K | FPC pin 10 · R1 |
| BL_D | R1 · Q1 drain |
| BL_PWM | GPIO 13 · Q1 gate · R2 |
| LED1–LED4 | GPIO 7, 6, 5, 4 → R21–R24 → pads L1–L4 |
| Spare | GPIO 3 → pad IO3 (for a brass jumper later, for example back to display RST) |
| Not connected | FPC pin 7 (SDO) · SW3 "off" contact · GY-45 INT2 and SA0 (left as the module sets them; the driver tries both addresses) |

---

## 4. Known layout problems to solve

These came out of checking the current 3D layout against a single-sided board.

1. **The MMA8452 sat where the display tail lands. Decided: the GY-45 comes off the board.** The FPC tail lands at about u 5–9, v 16–26, right where the GY-45 was drawn. The GY-45 now hangs on 0.7 mm brass wires **behind the cell, on the back of the frame next to the SHT30**, where there is about 23 mm of free space between the cell and the back rails:
   - **Position:** flat, facing the back (side 3), on the far-end side of the SHT30 (which takes z 35–48). About z 10–31, centred across the back face, 3–6 mm in from the back rails.
   - **Wiring:** VCC, SCL and SDA go by short brass wires to the SHT30's VIN, SCL and SDA pins, so the two I2C sensors share the wires W12–W14 to the carrier. GND goes to the nearest back rail (frame = GND). INT1 is one long brass wire over the cell's port end, beside W12–W14, to carrier pad **ACC-INT**.
   - **Carrier:** one pad (ACC-INT) in place of the GY-45's header pads. The FPC landing area is clear, and C12 is dropped (the GY-45 has its own decoupling).
   - **Firmware:** the 7 side directions are recorded on the finished frame (`ACCEL_DEBUG`), so the module's new orientation doesn't matter.
   - **Keep it rigid:** the GND wire to the rail (W31) is its main anchor. If the module has a mounting hole, tie it to the rail with brass as well. A loose module still reads tilt, but wobble gives false motion wakes.
2. **Through-hole parts can't be soldered on a front-copper board.** Solved by moving the switch off the board (issue 4). The brass wires are fine: they come from behind and are soldered on the front. (The GY-45 header is no longer on the board: issue 1.)
3. **C9 (470 µF) was too tall. Decided: C9 goes off the board, through two holes.** Use a radial electrolytic, 470 µF 6.3 V or more (6.3 × 11 mm typical; 8 mm across for 10 V). It **stands on the back of the board at the port end**, where the cell curves away from the board, 1 mm from the protection board and about 2 mm from the cell (put Kapton on the cell there). Its legs go straight through two 1.0 mm holes **C9+ and C9−** next to the SuperMini's 3V3 and GND pins; extend them with 0.7 mm brass only if they are short. + (the longer leg) goes to 3V3. Drawn on the 2D, 3D and Brass wiring pages of `Design-v5.drawio`.
4. **The power pads were spread across the board. Decided: the switch and buck-boost go off the board, and no battery copper is on the carrier.** The cell + entered at the top far-end corner, the charger at the far end, the protection board at the bottom port-end corner, and the switch and VSW sat in opposite port-end corners with the SuperMini blocking the edge between them. Now:
   - **SW3** is a right-angle through-hole slide switch **outboard of the carrier's top edge at the port end** (s 80–88.6, z 44–48.4 in the drawing), slider out the port end next to the USB-C, its metal legs held to the frame by a brass bracket.
   - **BAT is all brass:** W2 cell + → SW3 common; W3 protection B+ joins W2 at the cell's + end (a µA sense wire); W8 TP5000 BAT+ → cell + tab. Pads BAT-F, BAT-C and BAT-B are gone.
   - **The buck-boost** sits outboard too, behind SW3. W33 SW3 "on" → buck-boost VIN; W9 VIN → pad VSW (battery divider); W10 GND → frame rail; W11 VOUT → pad 3V3-U. Pad GND-U is gone.
   - **5V** is now a carrier trace round the far and bottom edges to the SuperMini's 5V pin: no brass link.
   - **Backlight:** FPC pin 9 (A) goes straight to 3V3 and R1 moves to the K side (K → R1 → Q1 drain), so the 3V3 trace has no branch inside the display fan.
   - **GND-D**, a new frame pad (W34), grounds the island of Q1, R2 and C16 that the 3V3 trace encloses.
   - **R14/R15 dropped** (both sensor modules carry I2C pull-ups).
5. **The pin map needed reshuffling for single-sided routing. Decided: new map.** Each SuperMini pin row now serves the side of the board it faces:

   | Bottom row (faces the display tail), from the USB-C end | Signal | Goes to |
   |---|---|---|
   | 5V | 5V | Trace from pad 5V round the far and bottom edges (issue 4) |
   | GND | GND | Copper fill |
   | 3V3 | 3V3 | C9+, C10, 3V3-U, 3V3-S; then round the outer ends of the FPC pads to VCC, A and R4 |
   | GPIO 13 | BL_PWM | Q1 gate (Q1 sits just past the FPC's K end) |
   | GPIO 12 | LCD_MOSI | FPC pin 6 |
   | GPIO 11 | LCD_CS | FPC pin 5 |
   | GPIO 10 | LCD_DC | FPC pin 4 |
   | GPIO 9 | LCD_SCK | FPC pin 3 |
   | GPIO 8 | USB_SENSE | Down to R12/R13 at pad 5V (ADC1) |

   | Top row (faces the top strip), from the USB-C end | Signal | Goes to |
   |---|---|---|
   | TX (43) | SCL | Pad SCL |
   | RX (44) | SDA | Pad SDA |
   | GPIO 1 | VBAT_SENSE | R10/R11 at the VSW pad (ADC1) |
   | GPIO 2 | ACC_INT1 | Pad ACC-INT (RTC pin, wakes from deep sleep) |
   | GPIO 3 | spare | Pad IO3 |
   | GPIO 4 | LED4 | R24 → L4 |
   | GPIO 5 | LED3 | R23 → L3 |
   | GPIO 6 | LED2 | R22 → L2 |
   | GPIO 7 | LED1 | R21 → L1 |

   Why this order:
   - **Display lines in FPC order.** Pin 1 is on the left seen from the front, and the left is the far end. Folding the tail behind the panel keeps that order along the board, so from the port-end side the FPC pads read K, A, VCC, SDO, MOSI, CS, DC, SCK, RST, GND. GPIO 13 down to 9 reach them in the same order, so the traces fan out without crossing. The fold test (Phase 0) confirms pin 1; if it is at the port end instead, the display lines are reassigned in Phase 2.
   - **No RST GPIO.** It cost a pin and a crossing. The display gets a power-on reset (R4 10 kΩ to 3.3 V, C13 1 µF to GND), and the driver uses the software reset command (LovyanGFX / TFT_eSPI: RST pin = −1). If that ever proves unreliable, join pad IO3 to FPC pin 2 with a brass jumper.
   - **SPI through the GPIO matrix.** These aren't the IO-MUX SPI pins, which is fine: the display is write-only, and its datasheet write clock is about 15 MHz.
   - **TX as SCL.** TX sends boot messages at power-on, but SDA (on RX, an input at boot) stays high. An I2C start needs SDA to fall while SCL is high, so the sensors ignore the chatter. LED4 no longer blinks at boot.
   - **LEDs in pad order.** GPIO 4–7 sit at the far end of the top row, next to L4–L1, highest pin to highest pad.
   - **ADC1 for sensing.** GPIO 1 and 8 are ADC1. GPIO 11–13 are ADC2, which doesn't work while WiFi is on.
   - **One spare pin (GPIO 3).** It is a strapping pin, but only read if an eFuse is set, so it is free for later use.
6. **Antenna keep-out. Done.** No copper fill at u 31.5–51, v 17–27 (the SuperMini's antenna end and 5 mm past it); no traces cross it.
7. **Switch rating. Solved by issue 4.** SW3 is off the board now, so it can be any right-angle through-hole SPDT slide switch rated 1 A or more (peak current is about 0.7 A at low battery in WiFi bursts).

---

## 5. Toner-transfer design rules

| Rule | Value | Why |
|---|---|---|
| Signal traces | 0.6 mm (0.5 mm in the display fan and to the LED pads) | Survive toner transfer and etching |
| Power traces (3V3, 5V) | 1.0 mm (5V 0.8 mm along the port edge) | Under 0.5 A on the carrier: no battery current crosses it |
| Clearance | 0.5 mm (0.4 mm only at the FPC pads) | Toner spreads a little when ironed |
| Brass-wire pads | 1.0 mm hole, 2.2 mm round pad | 0.7 mm brass plus solder |
| Header-pin pads | 0.8 mm hole or flat lap pad, 1.8 mm | |
| SuperMini pads | 1.6 × 2.5 mm, 1 mm past the module edge | Iron access |
| 1206 pads | 1.6 × 1.8 mm, 1.6 mm apart | Easy to hand-solder |
| Ground | Copper fill, 0.6 mm clearance, thermal spokes. It comes in 5 islands, each with its own frame wire (M1–M4, GND-D) | Less etching, solid ground |
| Pad centres | Small hole mark in each hole pad | Centres the drill bit |
| Text | Board name and "FRONT" in copper, 1.2 mm tall | Shows the print isn't flipped |
| Print | **Mirrored** for transfer (copper is read from the front) | |
| Scale check | 50 mm scale bar on every print | Printers sometimes scale |

---

## 6. Phases

### Phase 0 – Measure the real parts (needed before layout)

Online sizes don't agree, so the real boards have to be measured. For example, the ESP32-S3 SuperMini is listed as 23.2 × 18.2 mm by one seller and 25 × 18 mm or 22.5 × 18 mm elsewhere, and no listing gives the GY-45's pin order. Measure with calipers, and photograph both sides of each board next to a ruler.

| Part | Measure / check |
|---|---|
| ESP32-S3 SuperMini | Length and width; distance between the two pin rows (centre to centre); distance from the USB-C end to the first pin; that the pins are castellated; any parts or pads on the underside |
| MMA8452 GY-45 | Length and width; pin order from the silkscreen (the listing has an 8-pin header); mounting holes (for tying it to the back rail) |
| Display | **Fold test:** fold the tail behind the panel over a 5 mm spacer, mark where the contacts land, check they face away from the panel, and note which side pin 1 is on |
| Slide switch | Which one you can buy; footprint (pin pitch, SMD or through-hole); actuator length; current rating |
| C9 | The 470 µF radial you can buy: diameter, length, leg spacing and leg length |
| Buck-boost, TP5000, protection board | Pin order and positions (they decide where the brass pads go) |
| Copper-clad board | Thickness (1.6 mm assumed) and single-sided FR4 |

Output: a short measurements table added to this file.

### Phase 1 – Schematic

- **Done (2026-12-13):** KiCad 10 schematic [`pcb/carrier.kicad_sch`](pcb/carrier.kicad_sch), PDF copy [`pcb/carrier-schematic.pdf`](pcb/carrier-schematic.pdf). Updated the same day for issue 4. ERC gives 0 errors and 1 expected warning (the BAT label has only SW3's pin, because the rest of BAT is brass off the board). 27 nets; only FPC pin 7 and the SW3 "off" contact unconnected. The GY-45 and SW3 are in the schematic but marked "not on board", so they stay out of the PCB.
- Generated by [`pcb/scripts/make_schematic.py`](pcb/scripts/make_schematic.py), which also writes the project symbol library `pcb/funny-cube.kicad_sym` (SuperMini, GY-45, display FPC). It refuses to overwrite the schematic without `--force`; once the schematic is edited in KiCad, that file is the source.
- Still to do: confirm the GY-45 pin order and the SuperMini pin positions (Phase 0), then update the symbols and make the pin map in `COMPONENTS.md` final.

### Phase 2 – Layout

- **First draft done (2026-12-13):** [`pcb/carrier.kicad_pcb`](pcb/carrier.kicad_pcb), generated by [`pcb/scripts/make_pcb.py`](pcb/scripts/make_pcb.py) (run with KiCad's own Python; it refuses to overwrite the board without `--force`). It makes the project footprint library `pcb/funny-cube.pretty`, places every part, routes all traces by hand-set paths (no autorouter), fills GND and writes the DRC rules (`pcb/carrier.kicad_dru`).
- **Checks:** KiCad DRC finds 0 violations and 0 schematic-parity issues. It lists 4 "unconnected" GND links: those are the 5 GND islands, joined through the brass frame. [`pcb/scripts/check_pcb.py`](pcb/scripts/check_pcb.py) confirms each island has a frame pad.
- **Prints:** `sh pcb/scripts/export_prints.sh` writes the files below.
- **Still to do after Phase 0:** move the SuperMini pads (row spacing, first-pin distance) and the FPC landing to the measured values in `make_pcb.py`, regenerate, and re-check. If the fold test puts FPC pin 1 at the port end, the display lines are reassigned.
- The drawing (`Design-v5.drawio`) and the brass wire list follow the board's pad positions.

Outputs (in [`pcb/`](pcb/)):

| File | Use |
|---|---|
| `carrier-copper-mirrored.pdf` | Toner-transfer print, 1:1, mirrored, with a 50 mm scale bar |
| `carrier-copper.pdf` | The same, not mirrored, for checking against the parts |
| `carrier-drill.pdf` | Drill guide: hole positions, 1:1 |
| `carrier-placement.pdf` | Part placement at 2:1, with references and the outlines of the parts behind the board |
| `carrier.kicad_pcb` | The layout itself (open in KiCad) |

If the 0.4 mm FPC gaps prove too hard to etch, the same layout can be exported as Gerber files and ordered from a PCB maker instead.

### Phase 3 – Paper check (before any etching)

1. Print `carrier-copper.pdf` at 100 % and measure the 50 mm scale bar.
2. Lay the real SuperMini and resistors on the print: every pad must line up.
3. Fold the display tail onto the print: the contacts must sit on the FPC pads.
4. Hold the print behind the display, inside the frame: check the mounting pads line up with the rails, and the board clears the cell and the modules.
5. Fix the layout and repeat until everything fits.

### Phase 4 – Make the board

1. Print `carrier-copper-mirrored.pdf` on glossy paper with a **laser** printer at 100 %. Check the scale bar.
2. Clean the copper with a scouring pad, then isopropyl alcohol. Don't touch it afterwards.
3. Iron the print face-down onto the copper (hottest cotton setting, firm pressure, 3–5 minutes), or run it through a laminator 8–10 times.
4. Soak in warm water, then rub the paper off gently.
5. Check under a magnifier, especially the FPC pads. Fill gaps with a fine permanent marker; scrape bridges with a knife.
6. Etch in ferric chloride, warm and gently rocked, until the bare copper is gone (10–20 minutes).
7. Remove the toner with acetone. Check the FPC gaps again for bridges.
8. Drill: 1.0 mm for brass-wire pads, 0.9 mm for C9's legs. Use a drill stand if you can.
9. Cut the outline, file the edges square, and check the board fits behind the display.
10. Optional: tin the copper with a thin layer of solder (or liquid tin) so it doesn't tarnish.
11. Test with a multimeter: no continuity between GND and 3V3, VSW or 5V, and none between neighbouring FPC pads.

### Phase 5 – Assemble and test, one block at a time

| Step | Fit | Test |
|---|---|---|
| 1 | SuperMini | Plug in USB, flash a test sketch, check 3.3 V at the 3V3 pad |
| 2 | Q1, R1, R2, R4, C13, C16, display tail | Display test sketch (RST pin −1): colour fill, backlight dimming |
| 3 | GY-45 and SHT30 on their brass wires (bench test with temporary wires first) | I2C scan finds `0x1C` or `0x1D` and `0x44`; tilt readings change; INT1 on GPIO 2 fires on motion |
| 4 | R10–R13, C11 | Read GPIO 1 and GPIO 8 with USB in and out |
| 5 | R21–R24, then the LEDs on brass (W20–W27) | Each LED on, off and dimmed by itself |
| 6 | C10, C9 through its holes (+ to the square C9+ pad) | No shorts between 3V3 and GND |
| 7 | Board into the frame (W16–W19, W34), then the modules, SW3 and SHT30 | Follow the order on the Brass wiring page. Power the buck-boost from a bench supply before the cell; check switch continuity |
| 8 | Cell last (W1, then W3, W8 and W2, switch off) | 3.3 V with USB unplugged; 5V pin about 0 V (see the power path check in `COMPONENTS.md`) |

### Phase 6 – Firmware bring-up

- Update `config.h` to the final pin map: display pins, `PIN_ACCEL_INT`, backlight, LEDs, sense pins.
- Store the 7 side directions for the frame (`FACE_DIR_*`).
- Set the battery cut-off from the GPIO 1 reading.

---

## 7. Decisions still open

| Question | Needed by |
|---|---|
| Real sizes and pin orders (Phase 0 table) | Final layout |
| C9 size (the radial you can buy) | Phase 2 |
| Slide switch part (right-angle through-hole, 1 A) | Before assembly |
| 3 or 4 LEDs | Phase 2 (4 is drawn; 3 frees GPIO 4) |
| Home-etched or ordered board, if the FPC pads won't etch cleanly | Phase 4 |
