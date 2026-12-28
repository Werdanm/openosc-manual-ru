{#! sources: datasheet:Texas Instruments, LM2596 SIMPLE SWITCHER Power Converter 150-kHz 3-A Step-Down Voltage Regulator, SNVS124G, Rev. G, March 2023 (ds-lm2596: the output as written, page 1; the supply range, page 5; the feedback test's conditions, 0.2 A to 3 A out, page 6; the minimum load, page 21); course/examples.yml (ohm-loop, ohm-loop-10k); this manual: power/step-down (the module and its rows, set and read before any circuit), power/rails, dmm-first/battery, bench/safe !#}
{% set d = ex("ds-lm2596") %}
{% set oh = ex("ohm-loop") %}
{% set lo = ex("ohm-loop-10k") %}
**This section is NOT RUN.** We hold no module, so every reading here is an expectation from the chip's data sheet, not a measurement. It stays NOT RUN until someone measures a module.

This section starts from the module set to 5 V and read with no load, as {{ ref("power/step-down", "A step-down module: set it, then read it") }} says. It loads the module with the kit's two resistors, one at a time, and compares each loaded reading with that unloaded one.

You need the module, wired and set as that section says, the kit's 9 V battery, the test leads, two clip leads, and the kit's resistors of {{ oh.ohms }} and {{ lo.ohms }}.

### Measure it: the two loads

1. Start with the battery off and nothing on the module's output: no resistor, no probe and no ground clip. The jumper wire between the plus row and the input row is in place. Put the {{ oh.ohms }} resistor from the output row to the ground row.
2. With both leads lifted, select DC volts and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Clip the black lead on the ground row, then the red lead on the output row. Connect the battery last, as {{ ref("bench/safe", "Stay safe while you build") }} says. Read the output with this load, and write it down.
3. Disconnect the battery, and wait until the meter reads close to 0 V. Take the {{ oh.ohms }} resistor out, and put the {{ lo.ohms }} resistor in its place. Connect the battery last, read the output again, and write it down. Then disconnect the battery.

**Check.** The chip's sheet gives its output as {{ d.output_range }} (page {{ d.output_range_page }}, {{ d.output_range_condition }}). That band is stated for {{ d.supply_adj }} (page {{ d.supply_adj_page }}), and the kit's two loads draw far less than its least, so it does not apply here: compare each loaded reading only with the unloaded reading from the section above. A reading far from it: check the wiring, the trimmer's setting and the battery's voltage before you blame the module's parts.

The {{ lo.ohms }} load is the light one. {{ d.least_load_condition | capitalize }} (page {{ d.least_load_page }}). Note whether the reading at this load holds steady, and write that down: the sheet gives no figure for it.

What only the module's own parts decide, such as the ripple and the trimmer's range, is listed in {{ ref("power/step-down", "What only the module decides") }}. This section adds nothing to that list.

A short across the output is not part of this section.
