{#! sources: board:inside (measured.holes_v_on, holes_v_off, gauge_v_for_cell; cell.rest_v_seen; cell.plus_cap, minus_end_look and size for the drawing of the tips; the rim of a button-top cell is the minus side: general, makers' data sheets, as opening/cell-choice says); wiki:Mod-ESP32-C3-Wireless-Module (the supply rules; the C3 range of 3.0 V to 3.6 V; the series diode of about 0.6 V; B+ as a pad for a single cell; the report it cites, GitHub issue 326, and a comment on it; "normally cuts power to its VDD pad"); issue:674 (3.8 V on a ZT-706S); issue:540 (4.1 V on, 0 V off, a ZT-706S); the README of the project's main branch on 2026-12-28 (the supply stays connected when the instrument is off: said for a module that is in no release, quoted for that one statement); src:src/esp32/README.md (the wiring table: "about 3.0 V"; "Switching off the instrument cuts power to the SuperMini"); src:include/openosc/power/battery.hpp ("an estimate, not a calibrated reading"; the trim's bound through constant()) !#}
{#! open: What the supply hole carries: not measured on our board when this was written. The project gives no supply range for an ESP32-S3 SuperMini's B+ pad or for either board's 5V input, and does not name the maker of the module. The arithmetic assumes that the hole follows the cell, which two owners' readings fit and we have not shown. The firmware's low-battery and full levels and the trim's bound print through constant() from battery.hpp. !#}
{% set m = board.inside.measured %}
The module takes its power from one hole, the one the board prints **VIN**. Whatever that hole carries goes to the module, so its voltage decides how you wire the supply. This section sets out what the sources say, what your own readings mean and how to check them.

### What the sources say

They disagree. Two owners read it on a ZT-706S, and both found the voltage of a cell:

| Source | Figure |
|:---------------------------|:---------------------------|
| The README of the module's firmware (its column is headed ZT703S / ZT706S) | VDD "about 3.0 V" |
| A ZT-706S owner (issue 674) | "roughly 3.8 V" at VIN |
| Another ZT-706S owner (issue 540) | 4.1 V at VIN on the cell, 0 V with the instrument off |
| A ZT-703S owner, cited by the wiki | 3.874 V at VDD |
| The same owner, at the output of their SuperMini's own regulator | 3.298 V |
| A comment on that report, for a ZT-703S | about 3.8 V with no charger, 4.2 V with a USB charger in |
| Another comment there, which names no model | "almost 4.7V while charging" |

The README's figure does not fit the owners' readings. Take theirs as what to expect, and your own as what counts. The reading of 3.298 V was taken after a regulator, at another point.

{% if m.holes_v_on is none and m.holes_v_off is none %}
We have not measured ours.
{% else %}
Our readings are in {{ ref("mods/wireless-holes", "The four holes for the module") }}, with the hole they belong to.
{% endif +%}

### What your two readings say

You read the hole you take for VIN in {{ ref("mods/wireless-holes", "Which hole is which") }}, once with the instrument on and once with it off and the cell still in. If you did not, do those seven steps now, before anything is soldered.

**With the instrument on**, the reading is the voltage that the module will get while the instrument runs on its cell. The check below tells you whether it is the cell's. With the charger in it can be higher, and {{ ref("mods/wireless-route", "The range of B+: find yours") }} deals with that.

**With it off**, the reading tells you whether the hole is live while the instrument is off. The sources differ on that. One ZT-706S owner read 0 V, and calls the hole "the battery rail after the power switch" (issue 540). The wiki says that switching off "normally" cuts the module's power. The project's newest notes, written for another module, say that the supply stays connected when the instrument is off. So yours decides.

{% if m.holes_v_off is none %}
We have not measured whether the supply hole is live with the instrument off.
{% else %}
Our reading with the instrument off and the cell in is in {{ ref("mods/wireless-holes", "The four holes for the module") }}.
{% endif %}
If the supply hole is live with the instrument off, the module is powered from the moment the cell goes in, before you switch on and before the check for heat in {{ ref("mods/wireless-switch-on", "Switch on with the module fitted") }}, and it draws from the cell while the instrument is off. The red key does not take its supply away. In that case, leave the back off for a minute after the cell goes in and check for heat before you switch on, and take the cell out when the instrument is not in use.

### Check the reading a second way {.checks}

If the hole follows the cell, it reads what the cell reads. You can take the cell's voltage in two other ways:

1. Read the cell itself with the same meter, out of the instrument, by the steps of {{ ref("opening/charger-test", "Put the cell on the meter") }}: lay it on a dry surface that is not metal, check that the red lead is in the jack for volts and that the meter shows DC volts, put the black tip on the flat minus end first and then the red tip on the flat top of the plus button, and keep both tips off the rim around the button. The rim is the minus side, and a tip on button and rim together shorts the cell. We read {{ board.inside.cell.rest_v_seen }} on ours that way, and we do not know how full the cell was.
2. Read the instrument's own figure: choose volts under {{ menu("Settings", "Display", "Status bar", "Battery") }} and read the top bar at the time you read the hole.{% if m.gauge_v_for_cell is not none %} On ours it read {{ m.gauge_v_for_cell }}, with the cell that read {{ board.inside.cell.rest_v_seen }}.{% else %} We have not compared it with a reading of the hole on ours.{% endif +%}

{{ wireless("tips", "Step 1: where the meter's two tips go on the loose cell, and where neither goes. Drawn from the cell's entry in the board file and from makers' data sheets of button-top cells in general; not to scale.") }}

The firmware calls its figure an estimate, and lets you trim it by up to {{ constant("battery.trim_offset_mv") }} mV ({{ ref("settings/device/power/battery-correction/battery-offset", "Battery offset") }}). So take the meter's reading of the cell as the standard. If the hole reads within your meter's own accuracy of it, the hole follows the cell. A hole lower by a few tenths of a volt can mean a diode between the cell and the hole: a part that lets current pass one way and costs some voltage. It can also be the cell itself, which reads a little lower while the instrument draws current from it than it does lying on the table, or a part between them that switches the supply. This reading alone does not tell you which. A hole that stays steady as the cell runs down says a regulator, a circuit that holds its output at a fixed voltage.

What follows from a reading, and which way to wire the supply, is in {{ ref("mods/wireless-route", "Which way to wire the supply") }}.
