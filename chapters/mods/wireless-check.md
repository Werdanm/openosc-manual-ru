{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (the S3's table; its photograph of an ESP32-S3 on a ZT-706S; "Use B+ as the module's only power input"; "short insulated wires, clean solder joints and covered component leads"); src:src/esp32/README.md (wiring); issue:674 (3V3; the bridge from TMS to GND; the author's check of each line against GND, 3.3 V and the other); board:inside (cell, measured.ground_hole); general: workshop practice for soldering a wire and holding parts; the beeper of a meter sounds below a resistance that its maker chose !#}
{#! open: Fix the module, join it, and check it: not done on any instrument of ours. The tape, the order of the joints and the checks are ours. !#}
This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.

This follows {{ ref("mods/wireless-fit", "Lay the module down, and solder the four wires") }}: the four wires are soldered into the board and proved, and the cell is still out. We have not done it.

### Fix it and join it

1. Cover the module's pads **3V3** and **5V** with polyimide tape, on both sides and round the edge, and leave the pad GND between them bare. **Nothing is soldered to them**, and nothing to B−. On an ESP32-C3 that you feed at 5V, only 3V3 gets the tape.
2. Cover the four joints in the holes with polyimide tape, and all of the board that the module will lie on. From here on these joints are out of reach.
3. Lay the module on the tape, numbers up, as in the drawing under {{ ref("mods/wireless-fit", "Which way round the module lies") }}. Fix it with a strip of tape across its middle, clear of the pads 12, 13, GND and B+.
4. Solder the wire from GND to the pad **GND**, from TMS to **12**, from TCK to **13**, and last the wire from VIN to **B+**. The joints are made as before.
5. Leave these four joints bare: you measure on them now.

### Check before the cell goes in

Do all of these with the cell out. One that fails must be cured before the cell goes in.

1. **Each wire arrives.** With the continuity beep: the pad GND to the spring of the cell holder. It beeps. The other three joints in the holes are under the tape now, and you proved each wire before you covered it. Look at each joint on its pad with the magnifying glass, and pull gently at each wire once more.
2. **Nothing is bridged on the board.** Read the six pairs again in ohms, this time on the module's pads, which the wires now join to the holes: B+ for VIN, 12 for TMS, 13 for TCK, and GND. A figure that is somewhat lower is expected, because the module's parts now lie across the same points. One that has fallen to nearly nothing, about what the two tips show when they touch each other, is a bridge. TCK and VIN are neighbours: a bridge there puts the cell's voltage on a lead of the instrument's processor.
3. **3V3 is clear.** Lift the tape on top of the pad 3V3 and read B+ to 3V3, 3V3 to GND and 13 to 3V3 in ohms. Compare with the bare module. If B+ to 3V3 has fallen to nearly nothing, the cell's voltage would go straight to the chip: find the solder or the bare wire that joins them. Then put the tape back.
4. **Nothing is loose.** Turn the board to the light: no solder balls, no cut wire ends, no bare wire over a part, and nothing on the contacts of the cell holder.
5. When all four are good, cover the joint at **B+** with tape.

**A pair that beeps, and did not before,** stops the work, but it does not prove a bridge. The beeper sounds below a resistance that the meter's maker chose, often some tens of ohms, and the board and the module side by side can come below it together. Read the pair in ohms. Nearly nothing is a bridge: look for it with the magnifying glass before you heat anything. For a figure between that and your first ones, take the wire of that pair off the module's pad and read both sides by themselves. The side that still reads low has the fault. If both read as they did at first, it was only the two together.

Then go on with {{ ref("mods/wireless-switch-on", "Switch on with the module fitted") }}.
