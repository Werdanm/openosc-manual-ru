{#! sources: board:inside (board.revision; measured.ground_hole, holes_v_on, holes_v_off, spring_to_usb_shell, spring_to_shield, spring_to_com_tab; cell.negative_end; pads); our photograph 4167 (the manual prints the two cuts wireless-holes-place and wireless-holes); board:inside.pins (PA13 lead 72, PA14 lead 76); issue:674 (the author's check from the module to the processor's leads; two modules that work); wiki:Mod-ESP32-C3-Wireless-Module (the names of the four connections; the photograph); src:src/esp32/README.md (the wiring table); src:src/application/companion/uart.cpp (the state the two leads are left in when the link closes, lines 175 to 178) !#}
{#! open: The four holes: the ground hole and the continuity readings from the cell holder's spring are in the board file and print from it. The voltages on the holes with the instrument on and off (holes_v_on, holes_v_off) are not measured and print "not measured" until they are. Which hole is TMS, TCK and VIN is still the print's order: no hole was traced to the processor on any photograph. !#}
{% set m = board.inside.measured %}
This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.

The module's four wires go to four holes on the board. This section finds them on yours. What we say of them rests on {{ board.inside.seen }}, board marked {{ board.inside.board.revision }}; another unit may print or place them otherwise.

Take every lead off the circuit, switch the instrument off, take out the USB cable, and then take the test leads, the probes and the generator's leads out of the instrument ({{ ref("opening/before#rule", "the rule every procedure starts with") }}). Open the back ({{ ref("opening/back", "Open the back, and close it again") }}) and take the cell out ({{ ref("opening/cell", "Take the cell out") }}).

### Where they are

Look at the battery side of the board, with the oscilloscope sockets at the top. At the right edge, beside the print **{{ board.inside.board.revision }}**, are two white outlined boxes, one above the other. The upper box has four lines of print: **TMS**, **TCK**, **VIN**, **GND**. The lower box holds four round holes in a column, level with the top end of the cell holder.

{{ photo("wireless-holes-place", "The right edge of the battery side of one ZT-706S, board marked " ~ board.inside.board.revision ~ ". Mark 1 is to the left of the column of four holes.") }}

{{ photo("wireless-holes", "The same place, closer. Marks 1 to 4 are level with the four holes, from the top. The names are in the box above them." ~ (" On ours, the hole at mark " ~ m.ground_hole ~ " beeped to the cell's minus: ground." if m.ground_hole is not none else "")) }}

::: {.callout .jargon}
A **plated hole** is a hole through the board with a thin metal lining, joined to a **track**: a strip of copper on the board that works as a wire. A wire put through the hole and soldered is joined to the track.
:::

The names and the holes are in two boxes, and nothing on the board pairs them. By the order of the print, from the top, the holes would be TMS, TCK, VIN and GND. That is a presumption from the print, and the wiki's photograph of an ESP32-S3 on a ZT-706S agrees with it: the module's pads 12, 13 and GND are soldered over the first, second and fourth place. We traced none of the holes to the processor. {{ ref("mods/wireless-holes", "The check to the processor") }} is the way to settle it.

### Which hole is ground

**Ground** is the point that voltages on a board are measured from. On a board that runs from one cell it is usually the cell's minus.

{% if m.ground_hole is not none %}
On ours, hole {{ m.ground_hole }} from the top is joined to it{% if m.ground_hole == 4 %}, the hole that the order of the print gives to GND{% else %}, which is not the hole that the order of the print gives to GND{% endif %}.
{% else %}
We have no reading of which of ours is ground, so the names above stand as print and not as checked.
{% endif +%}

To find it on yours, keep the cell out. The board can hold a charge for a while without it, so check first that none is left between the spring of the cell holder and each hole ({{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}). Then set the second meter to continuity ({{ ref("dmm-first/continuity", "Find a broken wire") }}) and touch its two tips together: it must beep. Put one tip on the spring, which touches the cell's minus end when the cell is in, and the other on each hole in turn. A beep means a path of low resistance to the cell's minus. One hole should beep.

{% if m.spring_to_usb_shell is none and m.spring_to_shield is none and m.spring_to_com_tab is none %}
We have no reading on ours of whether the spring is joined to the soldered shield, to the metal shell of the USB socket or to the tab of the COM jack. Take the spring as the cell's minus and no more.
{% else %}
{% if m.spring_to_usb_shell is not none %}
On ours the spring {{ "beeped" if m.spring_to_usb_shell else "did not beep" }} to the metal shell of the USB socket.
{% endif %}
{% if m.spring_to_shield is not none %}
It {{ "beeped" if m.spring_to_shield else "did not beep" }} to the soldered shield on this side.
{% endif %}
{% if m.spring_to_com_tab is not none %}
It {{ "beeped" if m.spring_to_com_tab else "did not beep" }} to the tab of the COM jack.
{% endif %}
{% endif +%}

### Which hole is which

The print gives names, not a measurement. Two sets of readings tell the three holes that are not ground apart, and give you the voltage of the supply hole for the next section. Take them by the method of {{ ref("opening/live", "Measure on the open board while it runs") }}: nothing in the jacks or the sockets, no USB cable, the cell in last.

1. With the cell still out, put the second meter's black lead in its COM jack and the red lead in its jack for volts. Then set it to DC volts, on a range that reaches 5 V.
2. Clip the black lead on a metal that is joined to the cell's minus, as {{ ref("opening/live-ground", "Where the black lead goes") }} says, and leave it there. Put sleeving on the red tip.
3. Put the cell in and switch the instrument on.
4. Open {{ menu("Settings", "Wireless Module") }} and choose {{ says("Power") }}, the row of the panel and not the red key, with no module fitted. The link gets no answer and gives up with {{ says("No reply") }}. As it closes, it gives the processor's lead PA13 a pull-up and PA14 a pull-down (the firmware's source).
5. Touch the red tip to each of the three holes in turn, and write the figures down. Use this one tip only: two hand-held tips on neighbouring holes could meet across the supply.
6. Switch the instrument off, leave the cell in, and read the three holes again.
7. Take the cell out. Only then take the clip off.

::: {.callout .jargon}
A **pull-up** is a weak connection from a lead to the supply, and a **pull-down** one to ground. Each holds a lead at a known level, high or low, while nothing else drives it.
:::

We expect this:

| Hole | Instrument on | Instrument off, cell in |
|:------|:----------------------|:--------------------------------|
| TMS | high: the processor's own supply, near 3 V | near 0 V |
| TCK | near 0 V | near 0 V |
| VIN | the cell's voltage (two owners read about 3.8 V and 4.1 V) | the cell's voltage if the hole is wired straight to the cell, near 0 V if it is switched with the instrument |

If VIN is near 0 V with the instrument off, you tell it from TMS by its figure with the instrument on: VIN follows the cell, and TMS stays at the processor's supply. If the two figures are too close to tell apart, do not guess: {{ ref("mods/wireless-holes", "The check to the processor") }} settles it with the cell out.

{% if m.holes_v_on is none and m.holes_v_off is none %}
We have not measured ours, so we do not know that the print's order holds. What your two figures for VIN mean is in {{ ref("mods/wireless-supply", "What the supply hole carries") }}.
{% else %}
{% if m.holes_v_on is not none %}
On ours, with the instrument on and {{ says("No reply") }} shown, the three holes that are not ground read {% if m.holes_v_on is string %}{{ m.holes_v_on }}{% elif m.holes_v_on is mapping %}{% for k, x in m.holes_v_on.items() %}hole {{ k }}: {{ x }}{{ "; " if not loop.last }}{% endfor %}{% else %}{{ m.holes_v_on | join("; ") }}{% endif %}.
{% endif %}
{% if m.holes_v_off is not none %}
With it off and the cell in, they read {% if m.holes_v_off is string %}{{ m.holes_v_off }}{% elif m.holes_v_off is mapping %}{% for k, x in m.holes_v_off.items() %}hole {{ k }}: {{ x }}{{ "; " if not loop.last }}{% endfor %}{% else %}{{ m.holes_v_off | join("; ") }}{% endif %}.
{% endif %}
{% endif +%}

### The check to the processor {.checks}

OpenOSC's author gave this check to a ZT-706S owner whose module did not answer (issue 674). It ties each signal to the lead of the processor that it must reach, with a second meter on continuity and the cell out:

| Hole, by the print | Pad of an ESP32-S3 | Lead of the processor |
|:-----------|:-----------|:-----------|
| TMS | GPIO12 | PA13, lead 72 |
| TCK | GPIO13 | PA14, lead 76 |

The two lead numbers agree with our own table of the leads, which has them from ST's data sheet ({{ ref("inside/leads", "The processor's leads") }}).

The processor sits on the display side, so this check needs the board out of the case ({{ ref("opening/board", "Take the board out") }}). That is a bigger job than the rest of this chapter. Do it when your readings above do not fit the print or do not tell the holes apart, or when a fitted module does not answer and its joints are good. Otherwise leave the board in.

Find lead 1 and the direction of the count first ({{ ref("inside/lead1", "Find lead 1 of the processor") }}). Lead 76 is the first lead of the fourth row. Lead 72 is the fourth from the end of the third row, which ends with lead 75. Put one tip in the hole and rest the other, a fine one, on the lead, without pressing the lead sideways. TMS beeps to 72 and TCK to 76. If a neighbour beeps as well, the tip touches two leads: try again. Neither hole may beep to GND, to VIN or to the other.

The display side of the board prints a second set of four pads, **TCK**, **TMS**, **GND** and **3V**. We have not found out whether they join the four holes. If they do, they are the same wires, and a programmer on them would meet the module's wires all the same.
