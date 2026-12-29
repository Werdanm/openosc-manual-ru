{#! sources: board:inside (parts[charger].wiki_charge_voltage, wiki_other_charge_voltage); issue:674 (the author's words on 3V3; 3.8 V); issue:540 (4.1 V); issue:326 (4.2 V with a charger in, a ZT-703S; almost 4.7 V while charging, no model named; a C3 that dropped out at an indicated 3.47 V, in an instrument its owner calls a relabelled ZT-703S); src:src/esp32/README.md (the wiring table); wiki:Mod-ESP32-C3-Wireless-Module (the S3's table and photograph; B+ as a pad for a single cell, and the range to confirm for it); web:Nologo, ESP32-S3 SuperMini, www.nologo.tech (3.3 V to 6 V at B+; the circuit dated 10/08/2024: B+ to the BAT leg of a TP4054 and through a BAT60B diode to VBUS, the line of the pad 5V and of the input of the ME6217C33 regulator), read on 2026-12-28; web:TP4054 data sheet, a distributor's copy (-0.3 V to 7 V on the BAT leg; five legs, SOT-23-5, as the regulator), read on 2026-12-28; web:Infineon, BAT60B data sheet (0.2 V to 0.3 V at 10 mA, 15 µA back at 5 V: what the two readings of the diode test rest on), read on 2026-12-29; src:include/openosc/power/battery.hpp (low_mv, full_mv through constant()) !#}
{#! open: Which way to wire the supply: the arithmetic assumes that the supply hole follows the cell, which two owners' readings fit and we have not shown. The route to B+ for an S3 is the wiki's; what the hole carries on a ZT-706S with a charger in is not known, and 4.7 V is one owner's word for a model not named. One maker, Nologo, gives a range for B+ of its own board; the project does not say whose board is in its photograph. The two checks on a module (the diode test, the charger's print) are ours, from Nologo's circuit, and we have not done them: we had no module. The third row of the table gathers the boards whose circuit we do not know, a transistor in the path among them. The firmware's low-battery and full levels print through constant() from battery.hpp. !#}
{% set charger = board.inside.parts | selectattr("id", "equalto", "charger") | first %}
{% set low = constant("battery.low_mv") / 1000 %}
{% set full = constant("battery.full_mv") / 1000 %}
{% set top = 4.4 %}{#! 4.393 V, the most at which the 4.35 V charger part may stop (opening/cell-choice), rounded up !#}
This follows {{ ref("mods/wireless-supply", "What the supply hole carries") }}: you have read the supply hole, and you choose how the module takes its power. If you have not read it, do that first. The route below is for an ESP32-S3. An ESP32-C3 has its own section, {{ ref("mods/wireless-route-c3", "The supply of an ESP32-C3") }}.

### An ESP32-S3 SuperMini: from VIN to B+

For an ESP32-S3 SuperMini in a ZT-706S take this route: **one wire from the hole VIN to the pad B+. Nothing goes to 3V3, and nothing to 5V.** The wiki's table gives it for this module, and its photograph shows it on a ZT-706S. We have not tried it. Three things must be true before you solder that wire:

1. Your module has a pad printed **B+**. A board without that pad is not the one the wiki shows, and this book has no supply route for it: take one that has it.
2. The hole reads what the cell reads, or a few tenths of a volt less, with the instrument on. A hole that stays near 3 V whatever the cell reads may be TMS: go back to {{ ref("mods/wireless-holes", "Which hole is which") }}.
3. The B+ of **your** module may be given everything the hole can carry, from {{ low }} V to at least 4.7 V. The wiki too says to confirm that the hole's voltage lies within the battery input range given for your board. The next heading says how you find out.

A module that fails the first or the third is exchanged for another: nothing is soldered yet.

**Never to 3V3.** That pad is the chip's own supply of 3.3 V, behind the module's regulator. The project's author wrote to a ZT-706S owner: "Do not connect the 3.8 V you measured directly to 3V3" (issue 674). The README's table still gives 3V3, for a supply of "about 3.0 V", which is not what the owners read.

### The range of B+: find yours

For this you need only the module, unplugged and on the table. Do it before you open the case.

**Why 4.7 V, when no cell gives that much.** With the charger in, the hole may carry more than the cell. One ZT-703S owner read 4.2 V there. Another owner, who names no model, wrote "almost 4.7V while charging" (issue 326). We know of no such reading from a ZT-706S, and you cannot take it by our method, because no cable goes in while the case is open. So the range has to cover it. The upper end matters most: too much can destroy the module. With too little it only drops out until you charge, as one owner's C3 did at a battery reading of 3.47 V (issue 326).

**First, look for a published range**, where the module was sold and on its maker's page: a line on the battery input, or on B+, with two voltages. Nologo, one maker of an ESP32-S3 SuperMini, gives 3.3 V to 6 V for a supply at B+ (www.nologo.tech, read on 28 December 2026), and that is enough. "For a 3.7 V lithium cell" is not, because it promises no more than the 4.2 V such a cell is charged to. Then ask the seller two things: who makes the board, and what is the highest voltage that B+ may be given? If nobody tells you, two checks on the board itself can take the place of the figure: {{ ref("mods/wireless-route", "When nobody gives a range: look at what hangs on B+") }}.

### What the hole can carry

The firmware calls the cell low below {{ low }} V and full at {{ full }} V. Those are marks of its gauge, not limits of the hole. At the low end the two nearly agree, because the instrument switches itself off soon after the cell reads low ({{ ref("faults/power", "Power, start and charging") }}). At the high end the charger decides. The wiki lists two versions of the charger part, one that stops at {{ charger.wiki_other_charge_voltage }} and one at {{ charger.wiki_charge_voltage }}, and by its data sheet the second may stop as high as 4.393 V ({{ ref("opening/cell-choice", "Choose a cell, and check the charger") }} says how to find which yours is). A cell fresh from the charger stays near that figure for a while. So if the hole follows the cell, count with {{ low }} V to {{ top }} V while the instrument runs on its cell, and with more while a charger is in.

With an ESP32-C3, go on with {{ ref("mods/wireless-route-c3", "The supply of an ESP32-C3") }}. With an ESP32-S3, go on with {{ ref("mods/wireless-fit", "Lay the module down, and solder the four wires") }}.

### When nobody gives a range: look at what hangs on B+ {.checks}

Several factories make boards of this name. In the circuit that Nologo publishes, B+ leads to two parts that matter here: a diode, a part that lets current pass one way, and a charger chip. Check both, with the module unplugged. The checks are ours, read from that circuit. We had no module, so they are untried.

**The diode.** In that circuit it leads to the pad **5V** and to the regulator, which makes the module's 3.3 V. Put the second meter's red lead in its jack for volts, set it to its diode test, touch the two tips together and note the figure. Then touch the red tip to B+ and the black tip to 5V, and wait until the figure settles. Swap the tips and read again.

| Red on B+, black on 5V | Tips swapped | What it says |
|:-----------------|:---------------|:------------------------------|
| up to about 0.4 V, but more than with the tips together | much higher, or no figure | a diode from B+ to 5V, as in Nologo's circuit |
| the same as with the tips together | the same again | B+ and 5V are joined by plain metal |
| anything else: more than 0.4 V, no figure either way, or two figures alike | | another circuit: this check does not help you |

In the first two cases B+ feeds the line that takes the 5 V of the USB cable each time you load the module. So that line, with the regulator on it, already gets more from the cable than the hole would give it, whatever limit the regulator's data sheet names.

**The charger chip.** It is one of two small parts with five legs on the chip side. Read in ohms: the part with a leg that reads nearly nothing to B+ is the charger, and the one with a leg that reads nearly nothing to 3V3 is the regulator. Read the charger's print with the magnifying glass, and search the web for it together with "SOT-23-5 charger", the name of this five-legged shape. In the data sheet, the table of absolute maximum ratings has a line for the leg BAT, the one on B+. It must allow more than 4.7 V. For the TP4054, the chip in Nologo's circuit, one data sheet allows up to 7 V.

If both are good, we would use the board. That is our reasoning, and a maker's own figure is worth more. If one of them does not help you, take a module that is sold with its maker's name and a range for B+.
