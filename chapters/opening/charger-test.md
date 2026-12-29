{#! sources: board:inside (cell, the charger part; one ZT-706S with its board marked V2.7); wiki:Mod-Battery-Charger; wiki:FAQ (CHG: whether the sampled voltage follows the cell while external power is connected is not confirmed); src:include/openosc/power/battery.hpp (lines 11 to 23: an estimate, and a filter of about 8 s; line 34: display steps of 20 mV; lines 48 to 52: a new offset shows at once; lines 55 to 77: when the cable goes, the average starts again, so for about two seconds the figure is still the one sampled while charging; tried with the header on the host; line 62: full is the charger's own status line); src:src/ui/components/battery_indicator.cpp (CHG in Volts and in Percent until the charger says full); web:Micro One (Microne), "ME4086, 24V Input Voltage Switch Mode Battery Charger", version V03, a distributor's copy at onwaytech.com reached through the wiki's link, read 2026-12-10 by senior-b and again 2026-12-29 (page 6: the charge voltage ranges; page 9: the charge ends when the current has fallen to 15 %, and applying the supply again starts a new one; page 12, Table 1: the states of CHRG); web:LG Chem, product specification of the cell INR18650 MJ1, 2016-06-30, a seller's copy at cdn.shopify.com, read 2026-12-29 (item 2.4: 4.2 V, plus or minus 0.05 V); web:EVE Energy, product specification of the cell ICR18650/26V, December 2020, a seller's copy at cdn.shopify.com, read 2026-12-29 (item 3.4: the same); reference/specifications (DC volts, 6.6 V range: 0.05 % of 4.2 V and 3 steps of 0.1 mV are 2.4 mV); ours: the charge in steps, its two stops, its rule for the next time, and the most that a cell sees in it, worked out with the firmware's own battery code and a model of a cell (2.0 Ah to 3.5 Ah, 0.05 to 0.16 ohm) and a charger (4.307 V to 4.393 V, up to 2 A), a scale error of 2 %, a meter of 0.5 %, not measured (worked out again 2026-12-29 with the rule of step 6, two minutes to half an hour: 4.22 V, 4.34 V, 4.26 V at rest, as with a time calculated from the rise) !#}
{#! open: Measure what your charger does: nobody has run the charge in steps or the full charge on our board. Whether the figure that takes the place of CHG is the cell's own voltage under charge is not confirmed (the wiki's FAQ says so). !#}
{% set charger = board.inside.parts | selectattr("id", "equalto", "charger") | first %}{% set line = board.inside.cell.charger_kind_threshold %}
The charger in your instrument may stop at {{ charger.wiki_other_charge_voltage }} or at {{ charger.wiki_charge_voltage }}, and nothing on
the screen says which. This section finds out; {{ ref("opening/cell-choice", "Two ways that need no test") }} may spare you
the work. We have not run the test on ours.

You need a second meter, or a second cell to run this instrument while it measures the first.

### Which cell to test with

- **The cell that came in the instrument**, if it is sound: not swollen, leaking or rusty, and never hot. Every full charge so
  far went to this charger's end, so one more is nothing new to it. Make the full charge, before you buy a new cell. If the cell is worn, only a reading above {{ line }} counts.
- **A cell whose data sheet allows up to 4.393 V.** Either kind stays within its data. Make the full charge.
- **Any other cell**, one made for 4.20 V above all. Do not let an unknown charger finish on it: charge it outside the
  instrument, or in steps, which stop at the first sign.

### Put the cell on the meter

1. Take the cell out as in {{ ref("opening/cell", "Take the cell out") }}, and lay it on a table that is not metal. If this
   instrument is to measure it, fit the second cell and close the case first.
2. Put the black lead in **COM** and the red lead in the jack for volts, **VΩHz** on this instrument. In a jack for amperes
   the red lead shorts the cell, whatever the display says. Lift both leads, set DC volts, and check it on the display.
3. Hold the black lead on the flat end of the cell first, then the red lead on the flat top of the button. Keep both
   tips off the rim around the button: it is the minus side.

A cell that reads less than 2.5 V has been emptied too far: do not charge it ({{ ref("faults/power", "The unit is dead") }}).

### The full charge

1. Take every lead off the circuit ({{ ref("safety/usb-not-isolated#before-cable", "What to do") }}).
2. Plug the cable in, and charge until the indicator no longer shows charging.
3. Take the cable out, switch off, measure the cell within a few minutes, and go to the table.

**Stay with the instrument**, here and in the steps below, and lay a hand on the back of the case every few minutes. If it gets hot,
take the cable out and read {{ ref("opening/cell-hot", "A cell that is hot, smoking or hissing") }}. If the battery figure, read
with the cable out, has not risen for an hour of charging and the indicator still shows charging, the charger holds its
voltage and does not end: go on as in step 3.

### The charge in steps

For a cell made for 4.20 V, take one of the two ways without a test if you can: a charger of the higher kind shows itself only
by pushing the cell past 4.20 V. The steps and their two stops are ours, worked out and not tried. By our sum, such a charger
has the cell at about 4.22 V when you stop. With every error on the bad side it is 4.34 V for some minutes while charge
flows, and 4.26 V at rest; the data sheets of two such cells that we read allow 4.25 V. Nobody has confirmed that the battery
figure follows the cell while the cable is in. If it does not, only the second stop works, and the cell can come near the
charger's own voltage.

Find out first {{ ref("mods/charger", "How much current it can give") }}: if that is more than 2 A, where our sum ends, or more
than the cell's data sheet allows, charge this cell outside. Allow two hours, and more with a weak adapter.

1. Set {{ menu("Settings", "Display", "Status bar", "Battery") }} to **Volts**, and use the instrument without a cable until
   the figure is under 3.9 V. Measure a cell that is too empty to run the instrument first of all: under 2.5 V
   it is not charged. From 2.5 V up it gets ten minutes on the cable, with every lead off the circuit.
2. Measure the cell, fit it, close the case, and switch on without a cable. After a minute, change
   {{ ref("settings/device/power/battery-correction/battery-offset", "Battery offset") }} until the figure reads what the meter read, to
   0.01 V. This is for the test only: write down the old setting. Leave the instrument on the same screen until the end: it then
   draws the same current throughout.
3. Take every lead off the circuit, plug the cable in, and charge for five minutes.
4. Take the cable out and write down two figures. The **first** takes the place of {{ says("CHG") }}: the cell while the
   charger was pushing it. Read it at once, because after about two seconds it starts to fall. The **second** is the figure a minute
   later: the cell at rest.
5. Stop if the first figure is {{ line }} or more, if the second is 4.20 V or more, or if the indicator stopped showing charging
   while the cable was in.
6. If not, go back to step 3 with a new time. Compare what the first figure still lacks to {{ line }} with what the last charge
   added. Go by the figure that rose more; after the first charge, count from the figure in step 2.
   - It lacks four times as much or more, or neither figure rose: charge twice as long, but half an hour at most.
   - It lacks between twice and four times as much: charge as long again.
   - It lacks less than twice as much: charge half as long, but two minutes at least.

   For example, five minutes added 0.04 V, and the first figure reads 4.15 V. It lacks 0.10 V: more than twice 0.04 V, less
   than four times. Charge five minutes again.
7. At the end, switch off, measure the cell, and go to the table. Set **Battery offset** back afterwards.

If {{ says("CHG") }} stays with the cable out, there are no figures to go by: charge this cell outside the instrument.

### What the reading tells you {.checks}

| The charge | The meter reads | What it means, and what to do |
|-----|----|--------------|
| You stopped it at one of the two figures | anything | The charger goes past this cell's limit, or so near it that this test cannot tell: a sound {{ charger.wiki_other_charge_voltage }} one can end here too. Take it for the {{ charger.wiki_charge_voltage }} kind, and do not charge this cell in the instrument again. A full charge of the cell that came in the instrument can still settle it, if that cell is sound. |
| It ended by itself, or did not rise for an hour | above {{ line }} | The {{ charger.wiki_charge_voltage }} kind. Above 4.393 V the charger no longer holds its voltage: charge nothing with it. |
| The same | 4.10 V to {{ line }} | Points to the {{ charger.wiki_other_charge_voltage }} kind. If the charge ended, let the instrument cool and plug the cable in again: a charger at its own end stops again within minutes, at the same figure. With a worn cell the answer stays open. |
| The same | less than 4.10 V | The charge ended early, or the cell is worn or has rested. Let it cool, and charge on in the same way. If it ends there again, the answer stays open. |

The line at {{ line }} is ours, between the ranges of {{ ref("mods/charger", "The two versions of the charger part") }}. A charge
can also end early, on a temperature fault for one.

Every meter has an error. At 4.2 V this instrument's DC volts is good to ±0.003 V
({{ ref("reference/specifications", "Specifications") }}); a meter of ±0.5 % may be out by 0.02 V and its last digits. Count a
reading that close to a line as above it: that mistake costs you a charger, the other one a cell.

**The {{ charger.wiki_other_charge_voltage }} kind** suits the usual cell. Measure a new cell once more after its first full charge: above {{ line }}, take the charger for the higher kind after all.

**The {{ charger.wiki_charge_voltage }} kind, or an open answer.** A cell made for 4.20 V could be charged above its rating every time. That
wears it out quickly, and can make it swell, leak or catch fire. Take one of the
{{ ref("opening/cell-choice", "Two ways that need no test") }}, or change the charger part
({{ ref("mods/charger", "A charger that stops at 4.2 V") }}).
