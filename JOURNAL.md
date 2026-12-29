---
title: "JARVO"
github: "https://github.com/Mr-Monkeyy/JARVO"
description: "JARVO is my custom hologram macropad inspired by JARVIS from Iron Man. The idea started when I found my old Xbox 360 Kinect, and wanted to build a real physical control hub around it instead of just another AI app.\n\nThe hardware is an all-in-one, 3D-printed desk console combining a custom 9-key mechanical macropad, a rotary encoder knob, and a detachable Pepper's Ghost hologram display.\nIt will have a custom PCB to handle the keys, knob, and an external LED strip behind my monitor that changes colour based on JARVO's status. Built into the back of the case is a mini HDMI screen with a slide-on 3D-printed hood holding a 45-degree clear acrylic panel to project JARVO's floating avatar. Connected alongside the Kinect (via a 12V USB adapter) for gesture and object vision, it ties custom electronics, 3D printing, and software into one desk setup."
created_at: "2026-12-09"
total_time: "26h"
---

# December 9, 2026: Set up JARVO's development environment + Started ai setup
<!-- fabricate:entry 5597 -->

Started building JARVO from the ground up. Set up the GitHub repository and connected it to my local PC using Git. Installed and configured Python, Visual Studio Code and other development tools. Set up the project folder structure and created the initial Python program (main.py), getting JARVO's first basic terminal interaction working. Set up Hackatime for development time tracking and documented the project's architecture, goals and technical decisions. Researched and planned JARVO's hybrid AI architecture. Installed Ollama, downloaded Qwen 3.5 4B and successfully tested my first local AI model. Established the foundation for future development, with the next step being connecting the AI model to JARVO's Python application.

![](https://fabricate.hackclub-assets.com/35df8bb56fa46ab7b50566c34aad2b7f2967f761bd538a468cfdea07b7da126d/image-png/Screenshot%202026-12-09%20223738.png)
![](https://fabricate.hackclub-assets.com/359a669521b5b0a34dad84d7982054ffa4604670e9cf87519f66b054ccd4b906/image-png/Screenshot%202026-12-09%20223802.png)

**Total time spent: 2h**

# December 13, 2026: I set up Bill Of Materials, and found Kinect power adapter.
<!-- fabricate:entry 6112 -->

I first researched what Bill Of Materials even was!😂.
Then I set up/formatted my BOM, and added inserted formulas into the google sheet, to calculate tax and total costs.

I then researched what compatible adapter I needed to reliably link the Xbox 360 Kinect sensor to my pc. I found a good one on Ali express, checked compatibility with the model.

The Listing I found was luckily compatible with the AUS wall plug and electricity.

My next task is to research parts for the macro pad.
(Attached images are: the ali-express page, current Bom, and a image of the same sensor i have)

![](https://fabricate.hackclub-assets.com/7c68e1071361f79541f294bbbf97cb584b2140d9bf9c55f2df876a76e904d443/image-png/Screenshot%202026-12-13%20131738.png)
![](https://fabricate.hackclub-assets.com/5d7603ea41a019f3b3b9ac00c2e6def11150b308cfe2786bcb076cc698938803/image-png/Screenshot%202026-12-13%20131747.png)
![](https://fabricate.hackclub-assets.com/8fef8e5101660170d0bea73b8bd4ccc6a275345a96bc5aa79a516e6c0e7adf36/image-png/Screenshot%202026-12-13%20131855.png)

**Total time spent: 30m**

# December 13, 2026 (entry 2): Planned hardware & sketched combined macropad-hologram
<!-- fabricate:entry 6128 -->

Spent the last two hours figuring out a design, (making sure its not too bulky.)

I researched how Pepper's Ghost holograms work and realized I only need a flat mini HDMI screen and four clear acrylic panels angled at 45 degrees inside a shaded 3D-printed hood to block room glare. 

To keep costs low and make the build realistic for my first custom PCB, I settled on an all-in-one L-shaped design with a 3x3 key grid, a rotary encoder knob. I drew very rough 3d view sketch, to visualise the design(its attached). So I have a clear blueprint before finalizing my BOM.
(**Pls forgive my super bad sketch, I suck at drawing!)**

Next I need to research exactly each part I need and add it to BOM.

![](https://fabricate.hackclub-assets.com/c7ddcbc213c549a695851201e3f61fc0ff1df6281b036720191bef9861f7ce31/image-jpeg/20261213_171722.jpg)
![](https://fabricate.hackclub-assets.com/62bd2fea54210ef9897dfd8e4452afed099301b437a71652810e11f2206f2551/image-png/Screenshot%202026-12-13%20172257.png)

**Total time spent: 2h**

# December 14, 2026: Very rough prototyped Pepper's Ghost hologram pyramid
<!-- fabricate:entry 6247 -->

Before buying a screen and acrylic for my console, I wanted to make sure the Pepper's Ghost hologram effect actually looked good in person. I cut four small trapezoids out of some clear plastic I found lying around home and taped them into an upside-down pyramid on top of my phone screen. Even though my cuts were pretty wonky and the plastic had tape smudges, playing a 4-sided hologram video at full brightness produced a clear floating image, especially when I cupped my hands around it to block out room light. This confirmed that a 3.5-inch or 4-inch screen inside a shaded 3D-printed hood will work great for my final build.

Note: The hologram is barely visible in the image

![](https://fabricate.hackclub-assets.com/8b774dc381635fcdaae7307e3e831c4b3ca4855f2f30bf70715ac766e1d4d7d8/image-png/Screenshot%202026-12-14%20195944.png)

**Total time spent: 30m**

# December 14, 2026 (entry 2): Researched, decided to use detachable+ 45° hologram design
<!-- fabricate:entry 6248 -->

After testing my rough pyramid prototype, and making another prototype for a single sheet angled at 45°, I realized a 4-sided pyramid wastes most of the screen area, since I will always be sitting directly in front of my desk console, I decided to switch to a single clear acrylic sheet angled at 45 degrees inside a detachable 3D-printed hood. Using a simple 3D-printed slide-in slot keeps the build simpler with fewer extra parts.

-Attached is example of diagonal hologram,(not my prototype, found image online)

![](https://fabricate.hackclub-assets.com/e5d882ae6039bc1e33d732925e44f7fb25e832a0cccb6dbc73db8192a10c2d4c/image-png/Projection%20Pyramid%20Visual_v2.png)

**Total time spent: 18m**

# December 15, 2026: Researched hologram optics and selected 4.0-inch IPS display
<!-- fabricate:entry 6355 -->

Spent today finding different screen options for the pepper's ghost hologram. I compared AMOLED and IPS LCD panels and decided that while AMOLED offers true blacks, a 4.0-inch IPS screen is much more affordable, and added the display to my Google Sheets BOM. Next session I will find and add the microcontroller, switches, rotary encoder, LED strip, and acrylic sheet.

![](https://fabricate.hackclub-assets.com/219dc143d674c9e7b3ddf44c902e401388926080f16f23b89964f74c156bd261/image-png/Screenshot%202026-12-15%20155613.png)

**Total time spent: 1h**

# December 19, 2026: Selected microcontroller, switches, LEDs, and beam splitter.
<!-- fabricate:entry 6865 -->

I finally finished picking out the rest of the hardware for the hologram macropad and added them to my BOM. 

**To be honest, finding all this stuff was way harder than I thought. It genuinely took so much time browsing AliExpress. 
**
- I chose the Seeed Studio XIAO RP2040 as it's affordable, cheap and compact.
- - I also chose 60g Gateron Black Pro linear switches and clear keycaps so the keys match my black case.
- All other parts were found, not much to say as they are jsut required hardware.

![](https://fabricate.hackclub-assets.com/d7fd558d61df4c08db4f966d697a720d972487e15347eb8f08094276c2b2db2f/image-png/Screenshot%202026-12-19%20123412.png)

**Total time spent: 2h**

# December 20, 2026: Downloaded kicad, did bit of schematic.
<!-- fabricate:entry 7051 -->

**Want to make it clear, I have never used kicad, never made a pcb, this is all new to me!**

Today I:
- Downloaded kicad
- realised i need to do wire matrix design because I have more than 3 keys. I already included the diodes is the part list.
- finished the 3x3 matrix part of schematic, still need to do the microcontroller stuff.

_Also made a delicious iced coffee😊_

![](https://fabricate.hackclub-assets.com/ea814c0d4527498af10a933f79294bccb6c3fa2f5457adb7c6ebc338e94c1a02/image-png/Screenshot%202026-12-20%20173421.png)

**Total time spent: 1h 12m**

# December 21, 2026: Schematic finished (took longer than expected)+started pcb
<!-- fabricate:entry 7163 -->

Finished the schematic today. It took longer than I thought, but I learned a lot about how KiCad works.

Took me a solid 20 minutes trying to find 1 footprint for the microcontroller!
Turns out i didnt enable the .pretty file.

![](https://fabricate.hackclub-assets.com/af15039a837eb90a3623830c7b261fafd3aa1982c34663d8411998ac4ec240b2/image-png/Screenshot%202026-12-21%20140448.png)

**Total time spent: 2h 30m**

# December 22, 2026: Completed whole pcb placement(haven't routed yet), in 1hr!
<!-- fabricate:entry 7361 -->

I Genuinely have never designed/done component placement on pcb.

I did some googling+youtube tutorials for 20 mins, (didn't include that in journal time).

In 1 hour flat I somehow managed to do it!

- I learned a bunch of kicad shortcuts.
- Me being a genius, realised I didn't grid the components properly halfway😂
- Saw a rly cool 3d view of the pcb.
**Overall, lots of eye squinting and fun.**

Attached, is the normal view, and cool 3d view.

![](https://fabricate.hackclub-assets.com/fa5f7cbf22c6d7fc1e184dc8d966c618219c48a788f9ff95c7fd392181b48819/image-png/Screenshot%202026-12-22%20210324.png)
![](https://fabricate.hackclub-assets.com/9d93464573125b990b0f3f0062e54fb38d015b988c2249e6fd5e4225ceb4c970/image-png/Screenshot%202026-12-22%20210332.png)
![](https://fabricate.hackclub-assets.com/adde8b70517518bbab2a1a66e5f18501186b4222870c8ee3cc481608baf97c75/image-png/Screenshot%202026-12-22%20210338.png)

**Total time spent: 1h**

# December 27, 2026: PCB Routed, DRC passed, JLCPCB Quote (Dec 23)
<!-- fabricate:entry 7994 -->

Never routed a pcb before, and this took **WAY** longer than I thought...
However, I did learn a lot of stuff:
- Turns out F.Cu (red) and B.Cu (blue) are just the front and back of the board, and KiCad uses a top-down view😅. At first I got super stuck figuring out how to cross wires over each other on the top layer. Realized you can just drop a "via", which makes a small hole to jump down to the back layer, and run it underneath.
- Fixed the lopsided Edge.Cuts pcb shape, resized it from 110×70 mm down to 98×66 mm so it actually fits the 96.85 mm screen
- Ran a DRC (Design Rule Check) to make sure I didn't make any errors routing. Luckily got 0 real errors (I got jumpscared because it reported lots of errors, turns out it was just harmless silkscreen stuff), I then exported the .step and Gerber .zip files.
- Also got finished 3d render

![](https://fabricate.hackclub-assets.com/86aef0d93bb2f4fe26b1d917cc10d3e92363e76ace1b6e10ed86f65ac83979b7/image-png/Screenshot%202026-12-22%20210147.png)
![](https://fabricate.hackclub-assets.com/5092d794173548373c5e212600549bbd5f3c0609c7a9acdbf14078291ce9a055/image-png/Screenshot%202026-12-23%20215250.png)
![](https://fabricate.hackclub-assets.com/bda0d0a0e1bc137682289b806a88a5e20e53b6b9f1c1fd7a4155dc7979ad4151/image-png/Screenshot%202026-12-23%20215332.png)
![](https://fabricate.hackclub-assets.com/06f4ba25456f763d98ff5192c7a21efb45cc9fa1baa8ef6cde26567002aac026/image-png/Screenshot%202026-12-23%20215355.png)

**Total time spent: 2h**

# December 27, 2026 (entry 2): 3D CAD designed, and grab cad imports... (Dec 24-26)
<!-- fabricate:entry 7998 -->

_sorry for the super long journal, i did this stuff over multiple days and i forgot to journal/fell asleep..._
Spent a really **REALLY **long time modeling the case today and watched a **ton** (LOTS!) of YouTube tutorials to get through it. Even though I've done 3D modeling in school before, this project was pretty difficult.
- Ditching FreeCAD: Tried using FreeCAD first since I already had it installed. FreeCAD is a free, open-source 3D CAD program, which sounds great, but turns out it was super annoying to use and felt really outdated. I gave up after about 10 minutes before ever making a full model. Researched+Compared Fusion 360 vs Onshape and went with Onshape, because it runs in the browser and let me get started way faster.
- Was bit stuck on how I should design the parts, I locked in and developed a 3-piece modular design (Macropad Tray + Bezel, Display Dock, and Hologram Hood). 
- At first I had no idea how to connect/lock the parts together, so I did some research and found out a nice method of doing it: sliding dovetails. Turns out, dovetails are a interlocking joint, used a lot in wood working. I've done a bit of woodworking in school, so I got the inspiration from that. 
- Multiple Iterations: I Went through several design iterations, going from couple boxy designs, to a much cleaner rounded final design, which minimised wasted space, to make it as compact as possible.
- Also, I wanted to see what the final product would look like. Turns out you can import cad part models from a website called grab cad. I thought it would take max 10 mins. It took a solid 45 minutes! Turns out I wasn't uploading the correct files, and once I did upload them I had to learn how to put everything together... Managed to make to work though, however the keycaps turned out to be off entered to the bottom left😅😂.

![](https://fabricate.hackclub-assets.com/ba76e15a5c9c64c168cb72f6de743d7c0af6861fb7b211786db12e8697997e25/image-png/Screenshot%202026-12-26%20212509%20-%20Copy.png)
![](https://fabricate.hackclub-assets.com/7fc5ab4852b4e9a0e32dea4d1b38d9d4711aac9d5c63bff788dd22e525220d88/image-png/Screenshot%202026-12-24%20132553%20-%20Copy.png)
![](https://fabricate.hackclub-assets.com/db2e5af2276ab83c29d138d13f507bb5a14d6cec836dc5962b865bdbdc9f97f2/image-png/Screenshot%202026-12-26%20204643%20-%20Copy.png)
![](https://fabricate.hackclub-assets.com/db13b322b0574cc6ebffef186a3fc46837d5d2a35629bf5d357f9feb0a364587/image-png/Screenshot%202026-12-27%20105011.png)

**Total time spent: 9h**

# December 29, 2026: Rebuilt onshape assembly +basic firmware
<!-- fabricate:entry 8373 -->

• I Rebuilt the onshape assembly. I realised i should probabley redo the assembly, because everything was misaligned, and some cad files were just weird and broken. I Put the full 3D model back together properly with the circuit board, switches, keycaps, microcontroller, and rotary knob in place.
• I Rexported the cad .step and .stl files.
- I wrote the basic firmware script for design review. (luckily i remembered to limit led brightness 5< or it would fry my microcontroller😅.)
**Attached is finished cad and code**

![](https://fabricate.hackclub-assets.com/d941933f33416f1e27b214b2f40926266f2390cf5ad26d6044c9c9e480d859a7/image-png/Screenshot%202026-12-29%20125633.png)
![](https://fabricate.hackclub-assets.com/9114404e22f16f2cc51c7732ec2ab8b3aaa9bf97cd97ed67194fd4fda0899a5e/image-png/Screenshot%202026-12-29%20125708.png)
![](https://fabricate.hackclub-assets.com/547dfb37daf89b9e4a7e14d03a42ad8a1e4f0a95dacf76bbacdab4e9f5e1c40c/image-png/Screenshot%202026-12-29%20125735.png)
![](https://fabricate.hackclub-assets.com/9975727d595c72f9020e4f7a46eb2daafe0f50b4b8c049d7da494fa6ea3db823/image-png/Screenshot%202026-12-29%20125749.png)

**Total time spent: 2h**
