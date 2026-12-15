# ESP32-S3 desk buddy v5 – Parts list and datasheets

Every part for the v5 desk buddy ([`Design-v5.drawio`](Design-v5.drawio)): an **ESP32-S3 SuperMini** on a small home-etched carrier PCB behind a **2.4" 240 × 320 colour TFT (ST7789V)**, with an **MMA8452 accelerometer (GY-45)** and an **SHT30** sensor, powered from **USB-C and a 32700 LiFePO4 cell** (charging while in use). The modules sit around the cell and are joined by **0.7 mm brass wires**; the 2 mm brass frame is GND. Everything is **hand-soldered**.

Where the details live:

- **Carrier PCB:** [`PCB-PLAN.md`](PCB-PLAN.md) and the KiCad project in [`pcb/`](pcb/) (schematic `carrier.kicad_sch`, layout `carrier.kicad_pcb`).
- **Brass wiring:** the *Brass wiring* page of `Design-v5.drawio`, summarised [below](#brass-wiring-and-carrier-pads).
- **Older plan:** [`display-module-schematic.drawio`](display-module-schematic.drawio) is the earlier standalone ESP32-S3-WROOM-1 board. It is not the v5 circuit; its leftover parts are listed under [Not used in v5](#not-used-in-v5).

The specs come from the datasheets linked at the end, or from the seller's spec sheet where no maker's datasheet exists.

---

## Decisions

| Topic         | Choice                                                                                                                                                                                                                                                                                                  |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Display       | 2.4" ST7789V, **10-pin welded type** (1.0 mm pitch FPC tail soldered onto PCB pads)                                                                                                                                                                                                               |
| Accelerometer | **MMA8452 module (GY-45)**, I2C. Sold locally (tronic.lk MD0693); the LIS3DH is not. Same part as the desk cube on `main`, whose driver can be reused                                                                                                                                           |
| Power         | USB-C on the SuperMini and a **32700 LiFePO4** cell (3.2 V, 6000 mAh). A **3.3 V buck-boost** module gives a steady 3.3 V from the cell; a **TP5000** module charges the cell from USB, also while in use                                                                             |
| Status lights | 3–4 plain **3 mm LEDs**, each on its own GPIO through a resistor, hung on brass wires on the top rail above the display                                                                                                                                                                          |
| Assembly      | Hand-soldered. Carrier passives in 1206 (C11 in 0805), Q1 in SOT-23; modules, switch and LEDs through-hole on brass                                                                                                                                                                                     |
| Wiring        | The carrier PCB holds the display pads, SuperMini, small capacitors and dividers (joined by traces). Everything off the carrier (cell, TP5000, protection board, on/off switch, buck-boost, SHT30, MMA8452, C9, LEDs) is joined with **0.7 mm brass wire**. The 2 mm brass frame is **GND** |
| Dropped       | microSD socket and the 32.768 kHz crystal: the SuperMini doesn't bring out the pins they need                                                                                                                                                                                                           |

---

## Bill of materials

### Shopping summary

Everything to buy, counted from the tables below.

| Item                                                          | Qty                           | Notes                                                      | Status |
| ------------------------------------------------------------- | ----------------------------- | ---------------------------------------------------------- | ------ |
| ESP32-S3 SuperMini                                            | 1                             | U1                                                         | have   |
| 2.4" ST7789V TFT, 10-pin welded FPC                           | 1                             | DS1                                                        | have   |
| MMA8452 GY-45 module                                          | 1                             | U5 (tronic.lk MD0693)                                      | have   |
| SHT30 module (GY-SHT3x)                                       | 1                             | U6 (tronic.lk MD0738)                                      | cart   |
| 32700 LiFePO4 cell with nickel tabs                           | 1                             | BT1                                                        | cart   |
| TP5000 charger module                                         | 1                             | U3, set to 3.6 V                                           | NA     |
| 1S LiFePO4 protection board, 3 A or more                      | 1                             | U7                                                         | c      |
| 3.3 V buck-boost module, 1.8–5 V in, 500 mA or more          | 1                             | U4                                                         | n      |
| SPDT slide switch, right-angle, through-hole, 1 A or more     | 1                             | SW3                                                        | cart   |
| AO3400A N-MOSFET, SOT-23                                      | 1                             | Q1                                                         | cart   |
| Resistor 4.7 Ω, 1206                                         | 1                             | R1 (have 3.9–6.8 Ω on hand to tune)                      | nx     |
| Resistor 10 kΩ, 1206                                         | 2                             | R2, R4                                                     | n      |
| Resistor 100 kΩ, 1206                                        | 4                             | R10–R13                                                   | n      |
| Resistor 470 Ω or 100 Ω, 1206                               | 4                             | R21–R24 (by LED colour)                                   | n      |
| Capacitor 100 nF, 1206                                        | 1                             | C16                                                        | n      |
| Capacitor 100 nF, 0805                                        | 1                             | C11                                                        | n      |
| Capacitor 1 µF, 1206                                         | 1                             | C13                                                        | n      |
| Capacitor 10 µF 10 V, 1206                                   | 1                             | C10                                                        | n      |
| Capacitor 470 µF 6.3 V or more, radial electrolytic          | 1                             | C9                                                         | n      |
| 3 mm LEDs, diffused                                           | 4                             | LED1–LED4 (3 if GPIO 4 is wanted)                         |        |
| Brass rod 2 mm                                                | about 1 m                     | Frame                                                      |        |
| Brass rod 1.5 mm                                              | about 0.35 m                  | SHT30 holder bar and the two cell straps                   |        |
| Brass wire 0.7 mm                                             | 1.5 m                         | Wires W1–W34 (1260 mm cut length)                         |        |
| Single-sided copper-clad FR4, 1.6 mm                          | 1 piece, at least 70 × 55 mm | Carrier PCB (60.3 × 44.4 mm)                              |        |
| Heatshrink 1.5 mm, Kapton tape 10 mm                          | small amounts                 | Insulation                                                 |        |
| Glossy paper, ferric chloride, acetone, 0.9 and 1.0 mm drills | —                            | Making the carrier ([`PCB-PLAN.md`](PCB-PLAN.md) Phase 4) |        |

### Main parts

| Ref | Part                            | Value / part number                                     | Package                                                  | Qty | Purpose                                                                                   |
| --- | ------------------------------- | ------------------------------------------------------- | -------------------------------------------------------- | --- | ----------------------------------------------------------------------------------------- |
| U1  | ESP32-S3 SuperMini              | ESP32-S3 board with USB-C, 3.3 V regulator, PCB antenna | Castellated module, about 23 × 18 mm (measure: Phase 0) | 1   | Microcontroller, WiFi, BLE, USB. Soldered flat on the carrier                             |
| DS1 | 2.4" TFT                        | ST7789V, 240 × 320, 10-pin welded                      | FPC tail, 1.0 mm pitch                                   | 1   | Display. Its tail is soldered to the carrier's FPC pads                                   |
| U5  | Accelerometer module            | MMA8452 GY-45 (tronic.lk MD0693, Rs. 380)               | Module, on brass wires (off the carrier)                 | 1   | Which side is down (screen flip), motion, wake on movement                                |
| U6  | Temperature and humidity module | SHT30, GY-SHT3x board (tronic.lk MD0738)                | Module, on brass wires (off the carrier)                 | 1   | Room temperature and humidity. On the back at the port end, open to the air. I2C `0x44` |

### Display backlight

| Ref | Part      | Value                                    | Package | Qty | Purpose                                                                                                  |
| --- | --------- | ---------------------------------------- | ------- | --- | -------------------------------------------------------------------------------------------------------- |
| Q1  | N-MOSFET  | AO3400A                                  | SOT-23  | 1   | Switches the 80 mA backlight (a GPIO can only give 40 mA), PWM dimming from GPIO 13                      |
| R1  | Resistor  | 4.7 Ω (fit 3.9–6.8 Ω after measuring) | 1206    | 1   | Backlight current limit, on the cathode side (FPC K → R1 → Q1 drain); the anode goes straight to 3.3 V |
| R2  | Resistor  | 10 kΩ                                   | 1206    | 1   | Q1 gate pull-down: backlight off while the ESP32 boots                                                   |
| C16 | Capacitor | 100 nF                                   | 1206    | 1   | Display VCC decoupling, at the VCC pad                                                                   |
| R4  | Resistor  | 10 kΩ                                   | 1206    | 1   | Display RST pull-up: power-on reset, no GPIO needed                                                      |
| C13 | Capacitor | 1 µF                                    | 1206    | 1   | Display RST to GND: holds RST low for a few ms at power-on                                               |

### USB-C input

USB-C, its CC resistors and ESD protection are on the ESP32-S3 SuperMini. Nothing extra is needed on the carrier PCB. The SuperMini's **5V pin** carries USB power (when plugged in) to the charger.

### Battery, charging and protection

| Ref | Part               | Value / part number                                                                                            | Package                      | Qty | Purpose                                                                                                                               |
| --- | ------------------ | -------------------------------------------------------------------------------------------------------------- | ---------------------------- | --- | ------------------------------------------------------------------------------------------------------------------------------------- |
| BT1 | LiFePO4 cell       | 32700, 3.2 V, 6000 mAh, **with nickel tabs welded on**                                                   | Ø32 × 70.5 mm, about 141 g | 1   | Battery. Never solder directly onto the cell                                                                                          |
| U3  | LiFePO4 charger    | TP5000 module, **set to 3.6 V**                                                                          | Module                       | 1   | Charges the cell from the SuperMini's 5V pin, about 1 A (6–7 h for a full charge)                                                    |
| U7  | Protection board   | 1S **LiFePO4** protection board (over-charge about 3.65 V, over-discharge 2.5 V or higher), at least 3 A | Module                       | 1   | Disconnects the cell on over-charge, over-discharge or short circuit. Not a Li-ion (DW01A) board: those cut off at the wrong voltages |
| J2  | Battery connection | 0.7 mm brass wires W1, W2, W8 soldered to the cell's nickel tabs                                               | —                           | 1   | Cell − → protection board B− (W1); cell + → switch SW3 (W2) and TP5000 BAT+ (W8). No battery copper on the carrier                |

- **Never connect the cell to the SuperMini's B+ / B− pads.** That built-in charger is for Li-ion and charges to 4.2 V, which overcharges LiFePO4. Leave B+ / B− and the BOOST jumper unconnected.
- **Where they sit:** the TP5000 stands in the gap at the far end, beside the cell. The protection board stands in the bottom half of the gap at the port end (so the cell − wire is short), next to the buck-boost in the top half.
- **TP5000 voltage:** set its solder jumper to the 3.6 V (LiFePO4) setting, then measure the output with no cell connected before first use. It must read about 3.6 V, never 4.2 V.

### 3.3 V supply and power switch

| Ref | Part              | Value / part number                                                     | Package                              | Qty | Purpose                                                                                                                                                                                                                                                                            |
| --- | ----------------- | ----------------------------------------------------------------------- | ------------------------------------ | --- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| SW3 | Slide switch      | SPDT, right-angle, **rated 1 A or more**                          | Through-hole, off the carrier        | 1   | On/off: between the cell + and the buck-boost input. Sits past the carrier's top edge at the port end, slider out beside the USB-C, legs held to the frame by a brass bracket. Charging still works when off                                                                       |
| U4  | Buck-boost module | DC-DC **1.8–5 V in, 3.3 V out**, rated **at least 500 mA** | Module                               | 1   | Steady 3.3 V from the cell's 2.5–3.65 V: boosts below 3.3 V, steps down above                                                                                                                                                                                                     |
| C9  | Capacitor         | 470 µF, 6.3 V or more                                                  | Radial electrolytic, off the carrier | 1   | 3.3 V reserve for WiFi transmit bursts. Too tall for the 5 mm gap: stands on the back of the carrier at the port end, legs straight through holes C9+ / C9− next to the SuperMini's 3V3 pin (extend with brass only if short). It is 2 mm from the cell: Kapton on the cell there |
| C10 | Capacitor         | 10 µF, 10 V                                                            | 1206                                 | 1   | 3.3 V decoupling, next to C9                                                                                                                                                                                                                                                       |

- **SuperMini regulator: keep it.** With USB plugged in, it and U4 both supply about 3.3 V and share the load. See the power path notes below for the one check to do.
- **U4 placement:** in the port-end gap, outboard of the carrier's top edge behind SW3. W33 from SW3, W9 to pad VSW, W10 GND to the frame rail, W11 VOUT to pad 3V3-U. The drawing shows it as 12 × 8 mm until the real module is measured.

### Sensing (battery and USB)

| Ref      | Part      | Value             | Package | Qty | Purpose                                                                                                                                                                                                      |
| -------- | --------- | ----------------- | ------- | --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| R10, R11 | Resistor  | 100 kΩ + 100 kΩ | 1206    | 2   | Battery voltage ÷ 2 → GPIO 1 (ADC). Taken after SW3, so it draws nothing when off. On the carrier by the VSW pad                                                                                           |
| C11      | Capacitor | 100 nF            | 0805    | 1   | Steadies the ADC reading                                                                                                                                                                                     |
| R12, R13 | Resistor  | 100 kΩ + 100 kΩ | 1206    | 2   | USB present: 5V ÷ 2 → GPIO 8 (ADC), taken at the carrier's 5V pad (TP5000 IN+, far end). Read it as an analog value: after the SuperMini's input diode, 5V ÷ 2 can be too low for a reliable digital high |

### Sensor wiring (MMA8452 and SHT30)

No parts on the carrier: R14/R15 (I2C pull-ups) are dropped, because the GY-45 and SHT30 modules carry their own. Check once with power off: SDA and SCL to VCC should read a few kΩ on each module.

- **Wiring:** VCC, SCL and SDA → short brass wires to the SHT30's VIN, SCL and SDA pins, so both sensors share W12–W14 to the carrier (SDA → GPIO 44 (RX), SCL → GPIO 43 (TX)). GND → the nearest back rail. INT1 → long brass wire W32 to carrier pad ACC-INT → GPIO 2. The listing gives no pin names, so read the module's silkscreen before wiring.
- **I2C address:** `0x1C` or `0x1D`, depending on the module's SA0 strap. The `main` driver tries both. No clash with the SHT30 (`0x44`).
- **Mounting:** off the carrier, on brass wires behind the cell, flat against the back of the frame on the far-end side of the SHT30 (about z 10–31, centred across the back, 3–6 mm in from the rails; about 23 mm is free between the cell and the back rails). It moved because it sat where the display tail lands. Fix it rigidly, any way round: the GND wire to the rail is the main anchor, and a mounting hole (if it has one) tied to the rail with brass makes it firmer. The firmware stores the gravity reading for each of the 7 sides, so the axes don't need to line up with the frame.
- **No carrier parts:** C12 (header decoupling) is dropped; the GY-45 has its own.

### Status LEDs

| Ref        | Part     | Value                                                                                       | Package      | Qty  | Purpose                                                          |
| ---------- | -------- | ------------------------------------------------------------------------------------------- | ------------ | ---- | ---------------------------------------------------------------- |
| LED1–LED4 | LED      | 3 mm, diffused, any colour                                                                  | Through-hole | 3–4 | Status lights on the top rail, each on its own GPIO (7, 6, 5, 4) |
| R21–R24   | Resistor | **470 Ω** for red, orange or yellow; **100 Ω** for green, blue, white or pink | 1206         | 3–4 | Current limit, about 3 mA per LED                                |

- **Circuit:** GPIO → resistor → carrier pad L1–L4 → brass wire → LED anode (long leg). LED cathode (flat side, short leg) → brass wire → top rail, which is GND. GPIO high = on. Each LED can be dimmed with PWM (LEDC); with the backlight that uses 5 of the ESP32-S3's 8 LEDC channels.
- **Resistor value:** (3.3 V − LED voltage) ÷ current. About 3 mA is plenty indoors. Red, orange and yellow LEDs drop about 2.0 V, giving 430 Ω: use 470 Ω. Green, blue, white and pink drop 2.8–3.1 V, which leaves only 0.2–0.5 V: 100 Ω gives 2–5 mA, and the brightness varies from LED to LED, so try one before fitting all four. Keep each LED under 10 mA.
- **Where they go:** a row on the top rail of the screen face, 16, 22, 28 and 34 mm from the far end (the outer two over the eyes), lens just behind the screen face. They must not stick out past the brass, because the frame rests on its sides.
- **On the carrier:** R21–R24 and lap pads L1–L4 (2.0 × 1.5 mm, no hole) on the front copper, about 2 mm in from the carrier's top edge, each in line with its LED. They sit in the 5 mm gap behind the display, so solder the LED wires before fitting the display. Use lap pads, not holes: the cell is only 1–1.5 mm behind the carrier there.
- **Safe if an anode wire touches the frame:** the resistor is on the carrier side, so the current stays limited (about 7 mA with 470 Ω, about 30 mA with 100 Ω). Nothing burns, but fix it.
- **Deep sleep:** the GPIOs float, so the LEDs are off and draw nothing.
- **Only 3 LEDs:** leave out LED4, R24 and wires W23 and W27, and space the LEDs at 16, 25 and 34 mm. GPIO 4 is then free.

### Brass wiring and carrier pads

| Ref | Part        | Value            | Qty                                                  | Purpose                                                                              |
| --- | ----------- | ---------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------ |
| —  | Brass rod   | 2 mm             | about 1 m (979 mm with 10 % to trim)                 | Frame, also the GND conductor                                                        |
| —  | Brass rod   | 1.5 mm           | about 0.35 m (34 mm holder bar + 2 × 130 mm straps) | SHT30 holder bar between the back rails; straps that hold the cell to the side rails |
| —  | Brass wire  | **0.7 mm** | **1260 mm** cut length; buy at least 1.5 m     | Wires W1–W34 between the modules, carrier, LEDs and frame                           |
| —  | Heatshrink  | 1.5 mm           | about 20 × 5 mm pieces                              | Over each brass wire at module headers (2.54 mm pin pitch)                           |
| —  | Kapton tape | 10 mm or wider   | small roll                                           | Both cell ends, and the display's back under the SuperMini                           |

Wire list (full table with routes on the *Brass wiring* page of [`Design-v5.drawio`](Design-v5.drawio)). Cut lengths include 4 mm at each end for bending and soldering.

| Wire     | From                           | To                                                                  | Net             | Cut (mm)          |
| -------- | ------------------------------ | ------------------------------------------------------------------- | --------------- | ----------------- |
| W1       | Cell − tab                    | Protection board B−                                                | Cell −         | 50                |
| W2       | Cell + tab                     | Switch SW3 common                                                   | BAT             | 50                |
| W3       | Protection board B+            | Joins W2 at the cell + end (sense only)                             | BAT             | 90                |
| W4       | Protection board P−           | Pad GND-B                                                           | GND             | 10                |
| W5–W7   | TP5000 IN+ / IN− / BAT−      | Pads 5V / GND-F1 / GND-F2                                           | 5V / GND / GND  | 15 each           |
| W8       | TP5000 BAT+                    | Cell + tab                                                          | BAT             | 75                |
| W9       | Buck-boost VIN                 | Pad VSW                                                             | VSW             | 15                |
| W10      | Buck-boost GND                 | Frame rail (side 6, port end)                                       | GND             | 25                |
| W11      | Buck-boost VOUT                | Pad 3V3-U                                                           | 3V3             | 60                |
| W12–W14 | SHT30 VIN / SCL / SDA          | Pads 3V3-S / SCL / SDA                                              | 3V3 / SCL / SDA | 60 / 75 / 80      |
| W15      | SHT30 GND                      | Frame, port-end edge of the back side                               | GND             | 20                |
| W16–W19 | Carrier mounting pads M1–M4   | Screen-face frame rails, top and bottom corners                     | GND             | 40 / 30 / 40 / 35 |
| W20–W23 | LED1–LED4 anode (long leg)    | Pads L1–L4 (front of the carrier, behind the display)              | LED             | 25 each           |
| W24–W27 | LED1–LED4 cathode (flat side) | Top rail of the screen face                                         | GND             | 20 each           |
| W28–W30 | MMA8452 VCC / SCL / SDA        | SHT30 VIN / SCL / SDA pins                                          | 3V3 / SCL / SDA | 30 each           |
| W31      | MMA8452 GND                    | Back rail (side 3, bottom)                                          | GND             | 25                |
| W32      | MMA8452 INT1                   | Carrier pad ACC-INT, over the cell's port end beside W12–W14       | ACC_INT1        | 95                |
| W33      | Switch SW3 "on"                | Buck-boost VIN                                                      | VSW             | 20                |
| W34      | Carrier pad GND-D              | Screen-face frame rail, bottom corner (between display and carrier) | GND             | 50                |
|          |                                |                                                                     | **Total** | **1260**    |

W12–W14 changed with the new pin map: SCL and SDA now land on the top strip, and 3V3-S beside the SuperMini 3V3 pin. W32 crosses under W14 and W13 behind the cell, 2.5 mm apart in height. C9 needs no brass: its own legs go straight through holes C9+ / C9− (extend them with brass only if they are short).

Carrier pads for the brass wires are through-holes with a 1.0 mm drill, except L1–L4 (lap pads on the front copper). The traces between them:

| Pads                  | Trace to                                                                                                                   |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| VSW                   | R10/R11 divider (GPIO 1). The switch and buck-boost are off the carrier; W9 brings VSW here                                |
| 5V                    | R12/R13 divider (GPIO 8) at the pad, and a trace round the far and bottom edges to the SuperMini 5V pin                    |
| 3V3-U, 3V3-S          | SuperMini 3V3 pin, holes C9+ / C9−, C10, display VCC and backlight A, R4 (3V3-S also feeds the MMA8452 through the SHT30) |
| SCL, SDA              | GPIO 43 (TX) / GPIO 44 (RX); top port-end corner                                                                           |
| ACC-INT               | GPIO 2 (MMA8452 INT1, wire W32)                                                                                            |
| IO3                   | GPIO 3, spare (for a brass jumper later)                                                                                   |
| C9+, C9−             | C9's own legs: 3V3 and GND, next to the SuperMini 3V3 pin                                                                  |
| GND-B, GND-F1, GND-F2 | GND copper fill                                                                                                            |
| M1–M4, GND-D         | GND fill and the frame. The fill comes in 5 islands; each has one of these pads, so the frame wires join them              |
| L1, L2, L3, L4        | R21, R22, R23, R24 → GPIO 7, 6, 5, 4                                                                                      |

- **Frame = GND = protection board P−.** W1 (cell −, B−) must never touch the frame or a GND wire: that bypasses the protection board. Before soldering W1, check with a multimeter that only the GND wires touch the frame.
- **Gaps:** keep bare wires of different nets at least 2.5 mm apart and 3 mm from the frame.
- **Resistance:** 0.7 mm brass is about 0.18 Ω/m, so W1, W2 and W8 drop under 15 mV at 1 A charging.
- **LEDs:** cut the LED legs to 3 mm and solder them to the brass (long leg = anode → W20–W23; flat side = cathode → W24–W27). Keep each joint quick: LEDs dislike long heat.
- **Order:** module legs W4–W7, W9 → C9 → carrier into the frame (W16–W19, W34) → switch and buck-boost (W10, W33) → LEDs (W20–W27, before the display goes on) → SHT30 (W12–W15) → MMA8452 (W28–W32) → W11 → cell last (W1, then W3, W8 and W2, switch off).
- **Pad positions follow the first carrier layout** ([`pcb/carrier.kicad_pcb`](pcb/carrier.kicad_pcb)). The module pin positions on the drawing are estimates; measure the real TP5000, protection board and buck-boost, and adjust the wires to suit.

### Not used in v5

These parts belonged to the earlier standalone WROOM-1 board ([`display-module-schematic.drawio`](display-module-schematic.drawio)). The SuperMini has them on board or doesn't bring out the pins they need. **Don't buy them for v5.**

| Ref               | Part                                       | Value                     | Why not in v5                                                                                                      |
| ----------------- | ------------------------------------------ | ------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| U1 (old)          | ESP32-S3-WROOM-1 module                    | N8R2, N8R8 or N16R8       | Replaced by the SuperMini                                                                                          |
| C1, C2            | Capacitor                                  | 22 µF, 100 nF            | Module decoupling: on the SuperMini                                                                                |
| R3, C3            | Resistor, capacitor                        | 10 kΩ, 1 µF             | EN pull-up and reset delay: on the SuperMini                                                                       |
| SW1, SW2          | Tactile switch                             | 6 × 6 mm                 | RESET and BOOT buttons: on the SuperMini                                                                           |
| TP1–TP3 (old)    | Test pads                                  | TX0, RX0, GND             | Serial log: TX/RX now carry I2C, and logging uses native USB. (TP numbers are reused for the carrier's brass pads) |
| Y1, C4, C5        | Crystal and load capacitors                | 32.768 kHz, 12 pF         | GPIO 15/16 not brought out                                                                                         |
| J4, R16–R20, C15 | microSD socket, pull-ups, supply capacitor | Push-push, 10 kΩ, 10 µF | GPIO 39–41 not brought out                                                                                        |
| R14, R15          | I2C pull-ups                               | 4.7 kΩ                   | Both sensor modules have their own                                                                                 |
| C12               | Capacitor                                  | 100 nF                    | GY-45 header decoupling: the GY-45 is off the carrier and has its own                                              |

---

## Pin map (ESP32-S3 SuperMini, v5)

The SuperMini brings out 15 GPIOs: 1–13, TX (43) and RX (44). 14 are used, GPIO 3 is spare. Each pin row serves the side of the carrier it faces (reasons in [`PCB-PLAN.md`](PCB-PLAN.md) issue 5).

| SuperMini pin | Row    | Function                 | Note                                                                                             |
| ------------- | ------ | ------------------------ | ------------------------------------------------------------------------------------------------ |
| TX (43)       | Top    | I2C SCL                  | MMA8452, SHT30. Boot messages toggle it at power-on, but SDA stays high, so no I2C start is seen |
| RX (44)       | Top    | I2C SDA                  | An input at boot                                                                                 |
| 1             | Top    | Battery voltage (÷ 2)   | ADC1 channel 0                                                                                   |
| 2             | Top    | MMA8452 INT1             | Motion wake from deep sleep (RTC pin). On `main` this was GPIO 10: set `PIN_ACCEL_INT` to 2  |
| 3             | Top    | Spare                    | Pad IO3. Strapping pin (JTAG select), only read if an eFuse is set                               |
| 4             | Top    | LED4 → R24 → pad L4    | LEDC PWM. Free when only 3 LEDs are fitted                                                       |
| 5             | Top    | LED3 → R23 → pad L3    | LEDC PWM                                                                                         |
| 6             | Top    | LED2 → R22 → pad L2    | LEDC PWM                                                                                         |
| 7             | Top    | LED1 → R21 → pad L1    | LEDC PWM                                                                                         |
| 8             | Bottom | USB present (5V ÷ 2)    | ADC1 channel 7, read as analog                                                                   |
| 9             | Bottom | Display SCL (SCK)        | Through the GPIO matrix (the display is write-only, about 15 MHz in the datasheet)               |
| 10            | Bottom | Display RS (D/C)         |                                                                                                  |
| 11            | Bottom | Display CS               |                                                                                                  |
| 12            | Bottom | Display SDA (MOSI)       |                                                                                                  |
| 13            | Bottom | Backlight PWM → Q1 gate | R2 keeps the backlight off while the ESP32 boots                                                 |

- **Display RST** has no GPIO: R4 and C13 reset the display at power-on, and the driver sends the software reset command (LovyanGFX / TFT_eSPI: RST pin = −1). If that proves unreliable, join pad IO3 to the RST pad with a brass jumper.
- **Serial:** TX and RX are in use, so use the native USB for logging and programming (Arduino: "USB CDC On Boot: Enabled"). Don't use UART0 (`Serial0`).
- **Dropped from the WROOM-1 plan:** the SuperMini doesn't bring out GPIO 14–18 or 39–41. So there's no 32.768 kHz crystal (was GPIO 15/16), no MMA8452 INT2 (was 17) and no microSD (was 39–41). USB D−/D+ (19/20) and the BOOT button (GPIO 0) are on the SuperMini.
- **ADC2 note:** GPIO 11–13 are ADC2, which doesn't work while WiFi is on, so both sense inputs are on ADC1 (GPIO 1 and 8).
- Display SDO is not connected: the firmware never reads the display.

---

## Power path

```
                     USB-C (on the SuperMini)
                          │ 5 V
                          ▼
                   SuperMini 5V pin ──► U3 TP5000 (3.6 V) ──┐ charges
                          │                                 │
                          └── R12/R13 ÷ 2 ──► GPIO 8        │
                                                            ▼
BT1 32700 LiFePO4 ── B+/B− ── U7 protection board ── P+/P− ─┤  (P− = GND = brass frame)
                                                            │
                                                  SW3 on/off
                                                            │
                                     R10/R11 ÷ 2 ──► GPIO 1 ┤
                                                            ▼
                                  U4 buck-boost (1.8–5 V in, 3.3 V out)
                                                            │ steady 3.3 V
                                                            ▼
                     SuperMini 3V3 pin + C9 470 µF + C10 10 µF
                          │
                          ├──► ESP32-S3 (on the SuperMini)
                          ├──► display VCC and backlight
                          ├──► MMA8452 (GY-45)
                          └──► SHT30
```

- **Frame is GND.** The 2 mm brass frame is joined to the carrier GND by W16–W19 and W34, so it is the protection board's P−. The cell's − terminal (B−) must never touch it.
- **The charger connects before SW3,** at the protection board's P+ / P−. The cell charges from USB whether the switch is on or off.
- **The charger only gets USB power.** U4 feeds the 3V3 pin, never the 5V pin, so the charger can't charge the cell from the cell.
- **With USB plugged in:** the SuperMini's own regulator (5 V → 3.3 V) and U4 both supply the 3.3 V rail and share the load. Neither can sink current, so they don't fight. The board also runs from USB with SW3 off or no cell fitted, which is handy for programming and testing.
- **Without USB:** the cell powers everything through U4.
- **One check after building:** with USB unplugged and SW3 on, measure the SuperMini's 5V pin. About 0 V is fine. If it reads about 2.5–3 V, the SuperMini's regulator leaks backwards. That is harmless (too low for the TP5000 to charge from), but it drains the cell a little; remove the regulator only if the deep-sleep current is too high.
- **Charging while in use:** the cell keeps supplying U4 while it charges, so the TP5000 may finish late. LiFePO4 tolerates being held at 3.6 V.
- **Low battery:** the firmware reads GPIO 1 and goes into deep sleep at about 3.0 V (1.5 V at the pin), well before the protection board cuts off at 2.5 V.
- **Programming:** the same USB-C and the same software settings as an unmodified SuperMini.

---

## Display footprint (10-pin welded type)

From the seller's drawing:

| Item                   | Value                                                            |
| ---------------------- | ---------------------------------------------------------------- |
| Contacts               | 10, pin 1 on the left seen from the front                        |
| Pitch                  | 1.00 ± 0.03 mm                                                  |
| Contact width          | 0.50 ± 0.03 mm                                                  |
| Exposed contact length | 2.00 mm                                                          |
| FPC tail width         | 10.10 ± 0.1 mm                                                  |
| FPC thickness          | 0.12 ± 0.03 mm                                                  |
| Tail position          | Left edge of the tail 16.06 ± 0.3 mm from the panel's left edge |
| Tail length            | Ends 18.05 ± 0.5 mm below the panel's bottom edge               |
| Panel                  | 42.72 × 60.26 × 2.45 mm, active area 36.72 × 48.96 mm         |

- PCB pads: 10 pads, 0.6 × 3.0 mm, at 1.0 mm pitch. Tin the pads, lay the tail flat with flux, and press each contact with the iron.
- The tail bends behind the panel, so the panel can sit on the PCB (or on a spacer) with the tail folded under it.

### Pinout

| Pin | Name | Function                                     | Connects to                                                     |
| --- | ---- | -------------------------------------------- | --------------------------------------------------------------- |
| 1   | GND  | Ground                                       | GND                                                             |
| 2   | RST  | Reset, active low                            | R4 10 kΩ to 3.3 V + C13 1 µF to GND (power-on reset, no GPIO) |
| 3   | SCL  | SPI clock                                    | GPIO 9                                                          |
| 4   | RS   | Register select (D/C): 0 = command, 1 = data | GPIO 10                                                         |
| 5   | CS   | Chip select, active low                      | GPIO 11                                                         |
| 6   | SDA  | SPI data in (MOSI)                           | GPIO 12                                                         |
| 7   | SDO  | SPI data out (MISO)                          | Not connected                                                   |
| 8   | VCC  | Logic and analog supply                      | 3.3 V                                                           |
| 9   | A    | Backlight anode (+)                          | 3.3 V                                                           |
| 10  | K    | Backlight cathode (−)                       | R1 → Q1 drain                                                  |

---

## Part details

### ESP32-S3 SuperMini

**Datasheets:** [ESP32-S3 chip][s3chip] · [Technical reference manual][s3trm] · [Hardware design guidelines][hwguide]

- A small ESP32-S3 board with its own USB-C, 3.3 V regulator, RESET and BOOT buttons and a PCB antenna at the end away from the USB-C. Most are built on the ESP32-S3FH4R2 (4 MB flash, 2 MB PSRAM): check the chip marking, and in PlatformIO use the matching flash and PSRAM settings.
- Sellers list different sizes (23.2 × 18.2, 25 × 18 and 22.5 × 18 mm). Measure yours before etching the carrier (Phase 0 in [`PCB-PLAN.md`](PCB-PLAN.md)): row spacing and the distance from the USB-C end to the first pin set the carrier's pads.
- About 355 mA peak while transmitting WiFi (chip figure): C9 and C10 on the 3.3 V rail cover the bursts.
- Keep copper, the cell and the display's metal frame away from the antenna end. The carrier has no copper under it.
- **Never use its B+ / B− battery pads** with the LiFePO4 cell (see [Battery, charging and protection](#battery-charging-and-protection)).

### 2.4" TFT (ST7789V)

**Datasheet:** [ST7789V controller][st7789v] · Panel: seller's spec sheet

| Item                  | Value                                                                                                                              |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Resolution            | 240 × 320, 262K colours                                                                                                           |
| Interface             | 4-wire SPI                                                                                                                         |
| Controller supply     | VDD 2.4–3.3 V, VDDI 1.65–3.3 V                                                                                                   |
| SPI write clock       | Shortest cycle 66 ns in the datasheet (about 15 MHz). Many panels run at 40 MHz or more: test, and lower it if the image breaks up |
| Backlight             | 4 white LEDs in parallel: Vf 2.8–3.2 V, 20 mA each (80 mA total)                                                                  |
| Operating temperature | −20 to 70 °C                                                                                                                     |

A full frame is 240 × 320 × 2 bytes = 150 KB, which fits in the SuperMini's 2 MB PSRAM. Use a colour driver such as LovyanGFX or TFT_eSPI.

### MMA8452 accelerometer module (GY-45)

**Datasheet:** [MMA8452Q][mma8452] · Seller: [tronic.lk MD0693][md0693]

| Item             | Value                                                                                |
| ---------------- | ------------------------------------------------------------------------------------ |
| Range            | ±2, ±4, ±8 g, 12-bit (8-bit also available)                                       |
| Output data rate | 1.56–800 Hz                                                                         |
| Module supply    | 3–5 V (seller)                                                                      |
| Interface        | I2C, address `0x1C` (SA0 low) or `0x1D` (SA0 high)                               |
| Interrupts       | INT1 and INT2: motion / free-fall, tap (pulse), transient, portrait / landscape      |
| Extras           | Auto-wake / sleep with automatic data-rate change, real-time high-pass filtered data |

- **Firmware:** `main` has a working driver in `esp32/src/orientation.cpp` (no library): ±2 g at 50 Hz, read at 20 Hz, low-pass filtered, nearest-side detection and motion wake on INT1.
- **For the 7-sided frame:** store 7 side directions in place of the cube's 5 (`FACE_DIR_*` in `config.h`). Record each one with `ACCEL_DEBUG 1`, resting the frame on that side. Neighbouring sides are about 51° apart; the cube's 30° tolerance (`FACE_MIN_DOT` 0.85) works because the nearest side wins, but check it on the real frame.

### 32700 LiFePO4 cell

**Spec:** [example 32700 cell][cell32700]

3.2 V nominal, 6000 mAh (about 19 Wh), Ø32 × 70.5 mm, about 141 g. Charge to 3.6–3.65 V; discharge cut-off 2.5 V. The voltage stays at about 3.2–3.35 V for most of the charge. Buy it with nickel tabs welded on.

### TP5000 charger module

**Info:** [TP5000 module][tp5000] · [Review with measurements][tp5000rev]

Switching 1-cell charger with a 4.2 V (Li-ion) and a 3.6 V (LiFePO4) setting, selected on the module. About 1 A charge current. Being a switching charger, it runs cooler than a linear one at 1 A. Not the MCP73831: that charges to 4.2 V and must not be used with LiFePO4.

### 3.3 V buck-boost module

Generic "DC-DC 1.8–5 V to 3.3 V buck-boost" module (sold as "1.8V 3V 3.7V 5V to 3.3V"). Pins: VIN, GND, VOUT (some also have EN). Check the seller's current rating: Espressif asks for a 3.3 V supply of at least 500 mA ([schematic checklist][s3check]). Modules of this type usually use a TI TPS63000-family or similar buck-boost chip ([TPS63001][tps63001]), which is too fine-pitch to build on a toner-transfer PCB, so mount the module itself on three pads.

### SHT30 module (GY-SHT3x)

Sensirion SHT30 on a small board with its own pull-ups and regulator (tronic.lk MD0738). I2C address `0x44` (no clash with the MMA8452 at `0x1C` / `0x1D`). It sits on the back at the port end, open to the air, and reads a little high while the cell charges. Datasheet: Sensirion *SHT3x-DIS*.

### Other parts

| Part             | Datasheet          |
| ---------------- | ------------------ |
| AO3400A N-MOSFET | [AO3400A][ao3400a] |

---

## Hand-soldering notes

| Part                                                 | Difficulty | How                                                                                                                                                |
| ---------------------------------------------------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1206 / 0805 passives, SOT-23                         | Easy       | Iron, fine tip, flux                                                                                                                               |
| Slide switch SW3 (off the carrier)                   | Easy       | Brass wires to its legs, and a brass bracket to the frame                                                                                          |
| Power modules (TP5000, buck-boost, protection board) | Easy       | Short 0.7 mm brass legs (W4–W7, W9) from the module pins down to the carrier pads; the rest go to the cell, the switch and the frame              |
| 0.7 mm brass wire                                    | Easy       | Rub with fine sandpaper, rosin flux, tin before bending. No acid flux. Bend against a 1:1 printout (the *Brass wiring* page prints 1:1 at 126 %) |
| ESP32-S3 SuperMini                                   | Medium     | Lay it flat on the carrier pads, tack two corners, then solder each castellated edge pad with an iron (the pads stick out 1 mm for the tip)        |
| Display FPC tail                                     | Medium     | Tin the pads, flux, press each contact with the iron                                                                                               |
| MMA8452 (GY-45) and SHT30 modules                    | Easy       | Brass wires through their holes, iron                                                                                                              |
| 3 mm LEDs on brass                                   | Easy       | Cut the legs to 3 mm, tin, then a quick joint to the brass. Check polarity first: long leg / round side = anode                                    |

---

## Power budget (rough)

| Load              | Typical                                                                        | Peak                   | Source                  |
| ----------------- | ------------------------------------------------------------------------------ | ---------------------- | ----------------------- |
| ESP32-S3, WiFi on | 80–100 mA (estimate)                                                          | 355 mA (WiFi transmit) | Peak: Espressif figure  |
| Display backlight | 80 mA (full)                                                                   | 80 mA                  | Seller spec             |
| Display logic     | A few mA (estimate)                                                            | —                     | —                      |
| MMA8452           | 0.006–0.165 mA, depending on data rate (plus the module's LED, if it has one) | —                     | Datasheet               |
| Status LEDs (4)   | About 3 mA each when on, 0 when off                                            | 12 mA (all on)         | R21–R24 values         |
| SHT30             | Microamps idle, about 1 mA while measuring                                     | —                     | Datasheet (approximate) |

About 0.2 A typical and 0.45–0.55 A peak on the 3.3 V rail. The buck-boost module must be rated for at least 500 mA; C9 covers the short WiFi peaks. The 32700 holds about 19 Wh; at about 90 % converter efficiency that is roughly 26 hours with the screen and WiFi on (0.2 A × 3.3 V), and much longer with deep sleep between uses.

---

## Links

[s3chip]: https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf
[s3trm]: https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf
[hwguide]: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/index.html
[st7789v]: https://www.newhavendisplay.com/appnotes/datasheets/LCDs/ST7789V.pdf
[mma8452]: https://www.nxp.com/docs/en/data-sheet/MMA8452Q.pdf
[md0693]: https://tronic.lk/product/mma8452-3-axis-accelerometer-module-gy-45
[ao3400a]: https://www.aosmd.com/res/datasheets/AO3400A.pdf
[cell32700]: https://www.batteryspace.com/lifepo4-32700-rechargeable-cell-3-2v-6000-mah-19-2wh---un-38-3-passed.aspx
[tp5000]: https://components101.com/modules/tp5000-battery-charging-module
[tp5000rev]: https://lygte-info.dk/review/Review%20Charger%20TP5000%204.2-3.6V%20module%20UK.html
[s3check]: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html
[tps63001]: https://www.ti.com/product/TPS63001
