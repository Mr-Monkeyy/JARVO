# JARVO: Gesture Controlled Holographic Desk Macropad Control Centre
<img width="1240" height="790" alt="Screenshot" src="https://github.com/user-attachments/assets/c9ba4c85-0ba3-48dc-9550-15b31974cd7c" /> 

**JARVO** is a custom, modular desk macropad control centre, thats made of a 2-layer macropad PCB, external RGB monitor backlight controller, a 4.0" HDMI mini display, a detachable 45° Pepper's Ghost beam-splitter hologram hood, and Xbox 360 Kinect motion sensor integration.

Built for Hack Club Fabricate (Tier 3: Design Review). This repository contains the complete manufacturable hardware info,, (KiCad PCB, Onshape 3D enclosure, basic firmware, and BOM). The physical build, soldering, and software follow after grant approval.

- **3D CAD Source:** (https://cad.onshape.com/documents/82d0a8ed3215c3a4518d84ce/w/85fe4608815acb7ddce95c67/e/d8f34b3d54f6d0c1de52a962?renderMode=0&uiState=6b332dcf017ec0c2a99bf84d)

## What is JARVO, and Why I Made It?

JARVO is pretty much my own desk-sized version, inspired by the GOAT tony stark's iron man JARVIS—and yes, the name is just the Aussie shortened version of Jarvis.

It’s a talking animated holographic AI assistant, that floats inside a custom 3D-printed hood using the Pepper's Ghost illusion. If you haven't heard of it, it's an old stage trick: you lay a bright screen flat pointing straight up, place a sheet of special beam-splitter glass at a 45° angle over it, and the reflection makes whatever's on the screen look like it's floating right in mid-air. IF you take the hood off, and it just turns back into a normal 4.0" mini monitor.

To control it, I designed a custom 2-layer mechanical macropad PCB (9 keys + a volume knob), and wired in a RGB LED strip that changes color depending on what mode JARVO is in.

### What It'll Do Once Built
- **Voice commands & modes:** Switch between *Study Mode*, *Engineering Mode*, *Business*, *Gaming*, etc*,or hit it with *"wake up, daddy's home"* to wake my setup up.
- **Walk-up face scan:** I walk up to my desk and the Kinect sees it's me, scans my face and lets me in.
- **Hand gesture control:** Wave or swipe in the air in front of the desk to interact with and control the hologram. For example, I can display 3d cad files of projects im making.
- **Tactile desk controls:** linear keys and a volume knob right in front of the hologram for muting the mic, toggling the kinect vision, cycling hologram views, and switching monitor lighting.

### Wait, What even is a Xbox 360 Kinect?
If you've never seen one, it's basically like a **Nintendo Wii motion sensor, except without needing a controller**:it tracks your body, hands, and face in 3D. It launched alongside the Xbox 360 S 16 years ago, 2010! here in Australia for motion-tracking games. I've has the console and sensor since I was a kid, and turns out with a cheap USB AC power adapter, you can plug it straight into a PC and read all that camera, depth, and motion-tracking data in Python! (I attached a photo below...)
<img width="996" height="1080" alt="61dC2riHwFL" src="https://github.com/user-attachments/assets/acc4c8d2-ed52-4aa9-ad7f-83413c031507" />

## Photos & Diagrams

### Full 3D CAD
<img width="602" height="764" alt="Screenshot" src="https://github.com/user-attachments/assets/9212a1c3-11d7-4584-8231-51fb579b1286" />
<img width="1240" height="790" alt="Screenshot" src="https://github.com/user-attachments/assets/666bee5e-8aba-4bfe-b9ae-2482c74bea60" />


### Custom PCB (2D & 3D) & Schematic
[PCB Layout]
<img width="968" height="864" alt="Screenshot 2026-12-23 215332" src="https://github.com/user-attachments/assets/060e79bd-b546-4c84-bdb2-e395f9817b97" />
<img width="856" height="588" alt="Screenshot 2026-12-29 140043" src="https://github.com/user-attachments/assets/aa5e5d1b-2356-452c-9fbf-c944689c6723" />

[KiCad Schematic] <img width="1217" height="865" alt="Screenshot 2026-12-29 135959" src="https://github.com/user-attachments/assets/de9a3550-81ca-4632-b953-5bb109670034" />



## Engineering & Design Process

This was my first time designing a custom PCB and, i've made basic cad designs but never a 3D-printable enclosure, so I iterated through several engineering trade-offs to get a clean, reliable, and cost-optimized design:

- **Display Pivot:** Earlier I planned to use a OLED screen, as OLED can reach absolute black colour. However I swapped the screen for a IPS HDMI display, as LCD screens usually(such as this one), can display much brighter than oleds, making the hologram effect more visible in a varying brightness desk environment.
- **Optical Upgrade:** First I tested a 4-sided pyramid design for the hologram, and even made a very rough, crude prototype(attached), however it wasted ~70% of screen area. I then switched to a better hologram reflection design to a `100×100×1.1 mm` 50:50 optical beam splitter glass** at 45°. This improved iteration lets the hologram utuilise 100% of the screen, and whilst the beam spliiter glass is costs more than acrylic, it was the better choice as it makes thre hologram effect much more visible in daylight, and negates the double ghosting effect acrylic gives.
- **PCB Engineering (`98 × 66 mm`, 2-Layer):** Wired a `3×3` matrix for the key switches, to use less ports on the microcontroller, and used  1N4148 diodes, which were anti-ghosting, (important for the macropad cotnrols) (`COL2ROW`) I Passed ERC  and DRC with (0 errors that effect functionaility), and resized Edge.Cuts from asymmetrical size,  to `98×66 mm` to match the `96x85 mm` screen width behind it.
- **Modular Enclosure Iterations:** I first started designed the CAD in FreeCAD, as I already had it installed. However, the FreeCad software experience was mediocre, so I switched Onshape.
- I decided the best way to design the enclosure, was to build a 3-piece modular build. I made sure to make the whole enclosure black, which matches with the projects aestheic, and makes sure the hologram effect is as storng as possible (on the hood)
- **Pre-Production Fit Checks & Fixes:**
  - Verified the AliExpress photos of the 4.0" HDMI screen+ board, EC11 encoder, and WS2812B led (`Red=5V, Green=DATA, White=GND`).
  - Widened the rear HDMI + USB power cutout.
- **Power Safety & Cost Optimization:** Hard-capped WS2812B brightness at `val_limit=90` (~35%) in KMK to make sure I stay safely under the USB current limits.
- I Chose JLCPCB ($5.30 USD) over PCBWay ($10.66). And will ge it 3D printed via Hack Club Printing Legion.
---

## Hardware Architecture

### 1. Front Controls, Custom 2-Layer PCB 
- **Microcontroller:** Seeed Studio XIAO RP2040
- **3×3 Key Matrix:** Gateron Linear Black Pro 3.* switches + transparent blue 1U XDA keycaps + 9× `1N4148`diodes.
- **Rotary Encoder:** Bare 5-pin EC11 + plum knob cap.
- **LED Backlight:** 1m WS2812B RGB LED strip on, capped at ~35% brightness.

### 2. Display & Detachable Hologram Hood (Independent of PCB)
- **Display:** 4.0" 480×800 IPS LCD+ HDMI driver board
- **Optics:** Single `100.0 × 100.0 × 1.1 mm` 50:50 optical beam splitter glass** at 45°. 

### 3. External Sensor (Already Owned)
- **Xbox 360 Kinect (Model 1414)** powered by a 12V 1.08A USB AC adapter

### 4. 3-Piece Modular Enclosure
- Piece1A_Macropad_Tray & Piece1B_Macropad_Bezel 
- Piece2_Display_Dock
- Piece3_Hologram_Hood

---

## Pinout & Keymap (XIAO RP2040)

| Pin | Function |
| :--- | :--- |
| `D0` – `D2` | Key Matrix Rows 0–2 |
| `D3` – `D5` | Key Matrix Columns 0–2 |
| `D6` / `D7` / `D8` | EC11 Encoder|
| `D9` | WS2812B LED Strip `DATA` (`J1` Pin 2) |
| `5V` / `GND` | WS2812B Power (`J1` Pin 1 / Pin 3) + EC11 `C` & `S2` |
| `D10` | Spare |

---

## Bill of Materials

| Part | Type | Qty | Price (USD, incl. ship) | Vendor | Link / Notes |
| :--- | :--- | :---: | :---: | :--- | :--- |
| Xbox 360 Kinect Sensor (Model 1414) | Part | 1 | $0.00 | Owned | Already own (~$20–30 USD used) |
| Xbox 360 Kinect USB AC Power Adapter (AU Plug) | Part | 1 | $8.18 | AliExpress | [Product](https://www.aliexpress.com/item/1005006170291240.html) — AU Plug 12V 1.08A |
| 4.0-inch IPS HDMI Display + Driver Board | Part | 1 | $30.46 | AliExpress | [Product](https://www.aliexpress.com/item/1005007524506331.html) — LCD Drive Board ($22.80 + $7.66 ship) |
| Seeed Studio XIAO RP2040 | Part | 1 | $10.63 | AliExpress | [Product](https://www.aliexpress.com/item/1005008233414789.html) — 1pc ($4.47 + $6.16 ship) |
| Transparent XDA Keycaps (10pcs 1U) | Part | 1 | $2.72 | AliExpress | [Product](https://www.aliexpress.com/item/1005009812193289.html) — 10pcs Blue Choice |
| Gateron Linear Black Pro 3.0 Switches (10pcs) | Part | 1 | $5.56 | AliExpress | [Product](https://www.aliexpress.com/item/1005005550328893.html) — Black Pro 3.0 10pcs |
| EC11 Rotary Encoder 15mm Plum Shaft (5pcs) | Part | 1 | $4.51 | AliExpress | [Product](https://www.aliexpress.com/item/1005008583446552.html) — 15mm Plum Handle |
| Plum Shaft Rotary Knob Caps | Part | 1 | $2.11 | AliExpress | [Product](https://www.aliexpress.com/item/1005008583446552.html) — Black Plum Cap |
| 1N4148 Switching Diodes (100pcs) | Part | 1 | $1.67 | AliExpress | [Product](https://www.aliexpress.com/item/1005007131309837.html) — DO-35 through-hole |
| WS2812B Addressable RGB LED Strip (1m 30 LEDs) | Part | 1 | $2.75 | AliExpress | [Product](https://www.aliexpress.com/item/1005007587121741.html) — 30 LEDs/m DC 5V |
| 50:50 Optical Beam Splitter Glass (100×100×1.1mm) | Part | 1 | $25.01 | AliExpress | [Product](https://www.aliexpress.com/item/1005012446801969.html) — 45° visible-light |
| Custom 2-Layer PCB Fabrication (5pcs) | Part | 1 | $5.30 | JLCPCB | [JLCPCB](https://jlcpcb.com) — 98×66mm Black FR-4 ($2.00 + $3.30 ship) |
| 3D-Printed Enclosure (4 Matte-Black PLA Parts) | Part | 1 | $0.00 | Printing Legion | Requesting via Hack Club Printing Legion |
| Australian GST (10%) | Tax | 1 | $9.89 | AliExpress / JLCPCB | 10% AU GST on $98.90 USD |
| **Total including shipping** | | | **$108.79** | |  |
