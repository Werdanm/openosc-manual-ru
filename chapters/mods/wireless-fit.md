{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (the S3's table; its photograph of an ESP32-S3 on a ZT-706S, read again on 2026-12-28; the rule to measure first; "Switch off the instrument before making the connections"; "Never plug a USB cable into the SuperMini while it is connected to the instrument"; "Use B+ as the module's only power input"; "short insulated wires, clean solder joints and covered component leads"); src:src/esp32/README.md (wiring); issue:674 (3V3; the bridge from TMS to GND at two small pads; the poor ground joint; the author's check of each line against GND, 3.3 V and the other); issue:326 (the display's ribbon cable under the board of a ZT-706S); board:inside (case, cell, measured.ground_hole); board:observed.probe_reference; general: workshop practice for soldering a wire and holding parts !#}
{#! open: Solder the module in: not done on any instrument of ours. The four wires, the tape, the order of the joints and the readings before and after are ours. The wiki gives the wiring, the measure-first rule, the USB rule, one photograph and the advice on short insulated wires, and nothing on mounting, insulation or whether the back closes. We do not know whether the back closes over a module. !#}
This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.

This is the soldering itself, and we have not done it. The connections are the project's. The order, the tape and the checks are ours. Before you start, the module has passed {{ ref("mods/wireless-first", "Test the module on its own") }}, you have named the four holes ({{ ref("mods/wireless-holes", "The four holes for the module") }}), and you have chosen the supply ({{ ref("mods/wireless-route", "Which way to wire the supply") }}).

### Before you open the case: one reading

Take a reading with the instrument closed and no module fitted. Take it three times, a minute apart, and write all three down: how far they differ among themselves is the spread that you compare with at the end. Put a probe on the instrument's own test signal ({{ ref("scope-first/first-signal", "Put a signal on the screen") }}) and read its frequency and its peak-to-peak height. One ZT-706S gave {{ board.observed.probe_reference.readout_frequency }} and {{ board.observed.probe_reference.readout_peak_to_peak }}, with the probe switch at {{ board.observed.probe_reference.probe_switch }} and the channel set to match. Yours is the standard for the check at the end. If the back is off already, close it for this reading.

### Before the iron is hot

Switch the instrument off, take out the USB cable, take off the leads and probes, open the back ({{ ref("opening/back", "Open the back, and close it again") }}) and **take the cell out** ({{ ref("opening/cell", "Take the cell out") }}). The holes lie beside the cell holder. A hot tip, a drop of solder or a slipped wire on the holder's contacts shorts a lithium cell, and a shorted cell heats up. The cell goes in last, after the checks. No USB cable goes into the module from here on.

### Which way round the module lies

The wiki's photograph shows an ESP32-S3 SuperMini on a ZT-706S. This is how we read it. The side with the printed numbers and the pads B+ and B− faces you, and the side with the chip and the USB socket faces the board. The pads 12, 13, 3V3 and GND lie over the holes TMS, TCK, VIN and GND. The pads 12, 13 and GND are soldered, 3V3 has no solder, and a red wire runs from VIN to B+. Laid with its other side up, the same row of pads would run the other way, and the pads would meet the wrong holes.

So on this board **the 3V3 pad lies right over the hole that carries the cell's voltage**. A blob of solder there, or a pin through both, puts that voltage on the module's 3.3 V supply. For that reason we would not solder the module straight onto the holes. Take four short insulated wires, with tape between the module and the holes: each joint can then be seen and measured.

Lay the module in its place with nothing soldered, on a strip of polyimide tape, and lay the back half over it without its screws. We do not know whether the back closes over a module. If it does not, look for another place on the board, away from the cell holder, before you solder. Keep the module and its wires away from the four jacks and the fuses as well: that end of the board carries whatever the multimeter is connected to.

### Take the first readings

Read each pair in ohms and with the continuity beep, the red tip on the first name, and wait until the figure settles. Write them down: you compare with them afterwards.

- On the board, with the cell out, six pairs: VIN to GND, TMS to GND, TCK to GND, TMS to TCK, TCK to VIN, TMS to VIN. We expect no lasting beep from any of them.
- On the bare module: B+ to GND, 3V3 to GND, B+ to 3V3, 12 to GND, 13 to GND, 12 to 13, 13 to 3V3.

### Make the joints

::: {.callout .jargon}
A **joint** is a soldered connection. A **bridge** is a blob of solder that joins two neighbours that should not touch. To **tin** a wire is to melt a little solder into its bare end first.
:::

For every joint, touch the tip of the iron to both parts together, feed the solder to the joint and not to the tip, take the solder away, then the iron, and hold still until it sets. A grainy or ball-shaped joint, or one where the solder has not flowed onto both parts, is poor: heat it again. Solder without lead sets with a dull surface, and that alone is no fault. Hold the parts with tape or a clamp, so that your hands have only the iron and the solder.

1. Cover the module's pads **3V3** and **5V** with polyimide tape, on both sides, and leave the pad GND between them bare. **Nothing is soldered to them**, and nothing to B−.
2. Cut four wires, each just long enough to go from its hole round the edge of the module to its pad. Bare about 2 mm at each end, no more, and tin it. A longer end would come out of the hole on the display side, where a ribbon cable runs (a ZT-706S owner's warning, issue 326).
3. Solder a wire into the hole GND, then TMS, then TCK, then VIN. Push each wire in only until its insulation meets the board. Use little solder. GND may take longer to heat, because wide copper draws the heat away. The holes are only a few millimetres apart, VIN lies between TCK and GND, and small parts with bare pads stand close by.
4. Look at the holes **and at the small pads beside them** with the magnifying glass. On one ZT-706S a bridge across two of those pads joined TMS to GND, and the module never answered (issue 674).
5. Read the six pairs on the board again. They must be as before. Clear a bridge now, with braid or a pump, while the module is not in the way.
6. With the continuity beep, touch the free end of each wire and the joint in its hole: each beeps. Pull gently at each wire: a loose ground wire was the fault on a second ZT-706S (issue 674). After the next step these four joints are out of reach.
7. Cover the four joints with polyimide tape, and all of the board that the module will lie on.
8. Lay the module on the tape, numbers up, and fix it with a strip of tape.
9. Solder the wire from GND to the pad **GND**, from TMS to **12**, from TCK to **13**, and last the wire from VIN to **B+**.
10. Cover the joint at B+ with tape once the checks below are done.

### Check before the cell goes in {.checks}

Do all of these with the cell out. One that fails must be cured before the cell goes in.

1. **Each wire arrives.** With the continuity beep: the pad GND to the spring of the cell holder. It beeps. The other three joints in the holes are under the tape now, and you proved each wire before you covered it. Look at each joint on its pad with the magnifying glass, and pull gently at each wire once more.
2. **Nothing is bridged on the board.** Read the six pairs again, this time on the module's pads, which the wires now join to the holes: B+ for VIN, 12 for TMS, 13 for TCK, and GND. A figure that is somewhat lower is expected, because the module's parts now lie across the same points. One that has fallen to nearly zero ohms, or a new beep, is a bridge. TCK and VIN are neighbours: a bridge there puts the cell's voltage on a lead of the instrument's processor.
3. **3V3 is clear.** Lift the tape on top of the pad 3V3 and read B+ to 3V3, 3V3 to GND and 13 to 3V3 in ohms. Compare with the bare module. If B+ to 3V3 has fallen to nearly zero, or beeps where it did not, the cell's voltage would go straight to the chip: **do not put the cell in.** Find the solder or the bare wire that joins them. Then put the tape back.
4. **Nothing is loose.** Turn the board to the light: no solder balls, no cut wire ends, no bare wire over a part, and nothing on the contacts of the cell holder.

Then go on with {{ ref("mods/wireless-switch-on", "Switch on with the module fitted") }}.

**With an ESP32-C3** the steps above do not fit as they stand: they are for the ESP32-S3. The C3's pads are GPIO3 for TMS and GPIO4 for TCK, the project's table has no B+ for it, and the supply goes to the one pad you chose.
