{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (the S3's table; its photograph of an ESP32-S3 on a ZT-706S, read again on 2026-12-28; the rule to measure first; "Switch off the instrument before making the connections"; "Never plug a USB cable into the SuperMini while it is connected to the instrument"; "Use B+ as the module's only power input"; "short insulated wires, clean solder joints and covered component leads"); src:src/esp32/README.md (wiring); issue:674 (3V3; the bridge from TMS to GND at two small pads; the poor ground joint; the author's check of each line against GND, 3.3 V and the other); issue:326 (the display's ribbon cable under the board of a ZT-706S); board:inside (case, cell, measured.ground_hole); web:Nologo, ESP32-S3 SuperMini, www.nologo.tech (its pin picture of both sides: the order of the pads and the antenna's end), read on 2026-12-29; general: workshop practice for soldering a wire and holding parts !#}
{#! open: Solder the four wires to the board: not done on any instrument of ours. Where the module's pads lie is read off one photograph. The four wires, the tape, the order of the joints and the readings before and after are ours. The wiki gives the wiring, the measure-first rule, the USB rule, one photograph and the advice on short insulated wires, and nothing on mounting, insulation or whether the back closes. We do not know whether the back closes over a module. !#}
This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.

Here the soldering begins, and we have not done it. The connections are the project's; the order, the tape and the checks are ours. The steps are for an ESP32-S3. With an ESP32-C3, read GPIO3 for the pad 12, GPIO4 for 13, and the supply pad you chose for B+. The places in the drawing are not a C3's.

Before you start, the module has passed its test, you have named the four holes, and you know that your module's B+ bears what the hole can carry ({{ ref("mods/wireless-route", "Which way to wire the supply") }}). The three readings of the closed instrument are written down ({{ ref("mods/wireless-first", "Before you open the case: three readings") }}). If they are not, close the back once more for them.

### Before the iron is hot

Take every lead off the circuit, switch the instrument off, take out the USB cable, and then take the leads and probes out of the instrument ({{ ref("opening/before#rule", "the rule every procedure starts with") }}). Open the back ({{ ref("opening/back", "Open the back, and close it again") }}) and **take the cell out** ({{ ref("opening/cell", "Take the cell out") }}). The holes lie beside the cell holder, and a hot tip, a drop of solder or a slipped wire on its contacts would short the cell. A shorted cell heats up. It goes in last, after the checks. No USB cable goes into the module from here on.

### Which way round the module lies

Lay your module beside this drawing, the printed numbers and the pads B+ and B− up.

{{ wireless("lay", "An ESP32-S3 SuperMini on the board of a ZT-706S, as we read it from the photograph in the project's wiki. It is turned so that the oscilloscope sockets are at the top, as in our photographs of the holes, and it is not to scale. We have not fitted one.") }}

The chip and the USB socket face the board. The module lies right when the words ESP32-S3 and Super Mini stand upside down, and when the row over the holes ends with 5V, just past the lowest hole. With its other side up, that row would run the other way, and the pads would meet the wrong holes. If the names on your module stand in another order, go by the names and not by the places in the drawing.

On this board **the 3V3 pad lies right over the hole that carries the cell's voltage**. A blob of solder there, or a pin through both, puts that voltage on the module's 3.3 V supply. The module in the photograph sits straight on three of the holes. We would take four short insulated wires instead, with tape between the module and the holes: each joint can then be seen and measured.

Now try the place, with nothing soldered. Lay the module there on a strip of polyimide tape, and the back half over it without its screws. We do not know whether the back closes over a module. If it does not seat all round without force, move the module by a few millimetres and try again. Keep it off the cell holder, whose contacts a wire could short. Keep it away from the end with the four jacks and the fuses, which carries whatever the multimeter is connected to. The antenna is at the end away from the USB socket, and metal close by weakens the radio: where you have a choice, keep that end off the soldered shield. If the back closes in no such place, stop here: this module does not go into this case, and nothing has been soldered yet. If it closes, note where the module lay and take it away again.

### Take the first readings

The cell is out, but the board can hold a charge for a while. Check first that none is left between VIN and GND ({{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}). Then read each pair in ohms and with the continuity beep, the red tip on the first name, and wait until the figure settles. Write them down: you compare with them afterwards.

- On the board, six pairs: VIN to GND, TMS to GND, TCK to GND, TMS to TCK, TCK to VIN, TMS to VIN. We expect no lasting beep from any of them.
- On the bare module: B+ to GND, 3V3 to GND, B+ to 3V3, 12 to GND, 13 to GND, 12 to 13, 13 to 3V3.

### Make the joints

::: {.callout .jargon}
A **joint** is a soldered connection. A **bridge** is a blob of solder that joins two neighbours that should not touch. To **tin** a wire is to melt a little solder into its bare end first.
:::

For every joint, touch the tip of the iron to both parts together, feed the solder to the joint and not to the tip, take the solder away, then the iron, and hold still until it sets. A grainy or ball-shaped joint, or one where the solder has not flowed onto both parts, is poor: heat it again. Solder without lead sets with a dull surface, and that alone is no fault. Hold the parts with tape or a clamp, so that your hands have only the iron and the solder.

1. Cut four wires, each just long enough to go from its hole round the edge of the module to its pad. The one from VIN is the longest: it goes across the module to B+. Bare about 2 mm at each end and tin it.
2. At the end that goes into the board, cut the bared part back to 1.5 mm. Circuit boards are mostly 1.6 mm thick, so the end then stays inside the hole. A longer one comes out on the display side, where a ribbon cable runs (a ZT-706S owner's warning, issue 326).
3. Solder a wire into the hole GND, then TMS, then TCK, then VIN. Push each wire in only until its insulation meets the board. Use little solder: the holes are close together, and small parts with bare pads stand beside them. GND may take longer to heat, because wide copper draws the heat away.
4. Look at the holes **and at the small pads beside them** with the magnifying glass. On one ZT-706S a bridge across two of those pads joined TMS to GND, and the module never answered (issue 674).
5. Read the six pairs on the board again. They must be as before. Clear a bridge now, with braid or a pump, while the module is not in the way.
6. With the continuity beep, touch the free end of each wire and the joint in its hole: each beeps. Touch the free end of the ground wire and the spring of the cell holder: that beeps too. Pull gently at each wire: a loose ground wire was the fault on a second ZT-706S (issue 674).

The four wires are proved, and this is a good place to pause: leave the cell out. The next step covers these joints: {{ ref("mods/wireless-check", "Fix the module, join it, and check it") }}.
