{#! sources: docs/DMM_QC_CHECK.md; src:include/openosc/measurement/dmm/qc_check.hpp; src:src/application/instruments/meter_qc.cpp; src:src/ui/editors/meter_qc_properties.cpp; src:src/application/instruments/meter_keys.cpp; src:src/application/data_actions.cpp; src:src/application/data_display.cpp; src:src/input/gestures.cpp; src:src/application/qc_settings.cpp; src:include/openosc/measurement/dmm/terminals.hpp; src:src/ui/screens/meter_screen.cpp; src:locales/en.json; screenshots dmm-qc-pass, dmm-qc-panel !#}
{#! open: We have not tried the QC check on an instrument. The keys, the messages, when a part counts and the beep are from the firmware's source; the pictures are drawn by its screen test. !#}
**QC check** (QC is short for "quality control") lets the multimeter judge parts for you. You give it two limits.
It shows {{ says("PASS") }} for a reading inside them and {{ says("FAIL") }} for one outside, counts the parts and
saves what it counted in a file. We have not tried it on an instrument: this section comes from the
firmware's source.

Use it to repeat one measurement many times, such as sorting resistors. It works for voltage, current,
resistance, capacitance and temperature, but not for continuity, the diode test or the 4-20 mA loop. With a
{{ ref("dmm-functions/clamp", "current clamp") }} set, a check of a voltage function has its limits in amperes.

**You need:** the {{ board.label }}, the two test leads, two clip leads (wires with a clip at each end), the parts, and
a **reference**: a part or a source whose value you trust.

::: {.callout .safety}
Test a part only out of any circuit, with nothing powering it: see
{{ ref("dmm-first/resistor#supply", "Measure a resistor") }}. Discharge every capacitor before the probes touch it:
{{ ref("dmm-functions/capacitance", "Discharge a capacitor") }}. A check of a voltage or a current is still that
measurement, with all its rules and limits: {{ ref("safety/limits", "What the inputs can take") }}.
:::

### A batch: 10 kΩ resistors, sorted to 1 %

A resistor sold as 10 kΩ with 5 % tolerance may be anywhere from 9.5 to 10.5 kΩ. You want those within 1 %, from
9.9 to 10.1 kΩ. The limits are set around what the reference **reads**, not around what is printed on it: if it is
off, both limits move with it. A resistor marked 1 % may itself read 10.1 kΩ, and the check would then sort from 10.0
to 10.2 kΩ. So take one marked 0.1 %: it is at most 10 Ω off, and the meter reads it and the parts with nearly the same
error. Without one, pick from the bag the part that reads nearest to 10.00 kΩ. The check then rests on this meter alone,
which can be 23 Ω off there: a part that passes may be anywhere from about 9.87 to 10.13 kΩ.

1. If the screen shows a grid with waveforms, press {{ key("MODE") }} once. Plug the black lead into **COM** and the
   red lead into the jack marked **VΩHz** (the screen calls it **V**).
2. Press {{ key("F2") }} until the top left shows the zigzag of a resistor. The hint beside it reads
   {{ says("COM+V") }}, and with the probes apart the screen shows {{ says("OL") }}.
3. Touch the probes to the reference and check that it reads close to 10 kΩ. Take the probes off.
4. Hold {{ key("F2") }} until a notice appears, about one second. It says {{ says("QC on: Resistance") }}, and a list
   titled {{ says("QC check: Resistance") }} opens.
5. Check that the {{ says("Method") }} row reads {{ says("Nominal ± tolerance") }}, as a new check does.
6. Press {{ key("↓") }} to {{ says("Nominal") }} and press {{ key("MENU") }}. The row now shows the live reading, or
   {{ says("--") }} without one, and a line says {{ says("Live reading. Press MENU to save it.") }}
7. Join the probes to the reference with the clip leads, to have a hand free. Wait until the number stops moving, and
   press {{ key("MENU") }}. A notice says {{ says("Saved:") }} and the value. Take the probes off the reference, or it
   will be counted as the first part.
8. Press {{ key("↓") }} to {{ says("Tolerance") }}, press {{ key("MENU") }}, choose 1.0 % with {{ key("↑") }} and
   {{ key("↓") }}, and press {{ key("MENU") }}.
9. Press {{ key("F4") }} to close the list: nothing is checked while it is open. Under the reading, a band now shows
   the two limits with {{ says("PASS") }} 0 and {{ says("FAIL") }} 0. The dial and the trend chart show only the colour
   and a small QC tag beside {{ says("LIVE") }}.
10. Touch both ends of a resistor at the same time and hold still until a count goes up: about a second for a pass,
    nearly two for a fail. Read {{ says("PASS") }} or {{ says("FAIL") }} now: the word goes when you lift the probes.
11. No count after about five seconds? Lift the probes, touch their tips together once, and try that resistor again.
    Still no count: it may be open or far too low. Put it with those that failed, whatever the screen says.
12. Lift both probes, put the resistor on its pile and take the next one.
13. When the bag is empty, tap one of {{ key("F1") }} to {{ key("F4") }}. The check ends, and the notice says
    {{ says("QC off. Log saved:") }} and the name of the file.

::: {.shots}
{{ shot("dmm-qc-panel", "The list of a check, here for 1 kΩ parts at 5 %.") }}

{{ shot("dmm-qc-pass", "A part inside the limits: the digits and the band are green. The firmware's test drew it without the k: the reading is 1.012 kΩ.") }}
:::

### The other rows

- **{{ says("Method") }}: {{ says("Min and Max") }}** replaces nominal and tolerance by two rows, {{ says("Min") }} and
  {{ says("Max") }}. Take each from a reference of its own, as in steps 6 and 7, in either order. A reading equal to a
  limit passes. You cannot type a limit: each one is read through the probes.
- **{{ says("Tolerance") }}** offers {{ choices("panel/meter/qc/qc-tolerance") }}. A new check has 5.0 %.
- **{{ says("Display") }}** replaces {{ says("PASS") }} and {{ says("FAIL") }} by {{ says("Low") }}, {{ says("OK") }} and
  {{ says("High") }}.
- **{{ says("Cpk on DMM") }}** adds a figure beside the counts:
  {{ ref("dmm-tools/qc-statistics", "The statistics of a check, and its files") }}, which also covers
  {{ says("Statistics") }} and {{ says("Log files") }}.
- **{{ says("Reset settings") }}** puts this function's method, tolerance, limits{% if board.id == "zt703s" %}, beep{% endif %} and display back as
  they were at first.
{% if board.id == "zt703s" %}
- **{{ says("Beep") }}**, on at first, sounds when a part counts: one short high tone for a pass, two longer low tones
  for a fail. It needs the Wireless Module, on and wired to the instrument's own buzzer by a fifth wire, a further
  change to the circuit: {{ ref("mods/wireless-wires", "The four connections, and what you need") }}. With no module, or with
  the module off, the row reads {{ says("Beep: No module") }}, and the switch still keeps your choice. Without the
  fifth wire you hear nothing, and the row does not say so.
{% endif %}

The limits and settings are kept for each function, and saved about a second after a change. With the check off you can
change them under {{ menu("Measurement", "QC check") }}. The check itself is off after a restart.

### When a part counts

The band and the colour of the digits follow the reading at once. The **counts** wait until the part has settled:
three readings in a row for a pass, five for a fail, within about 50 Ω of each other in this batch. Only a part that
raises a count is saved.

A counted part is not counted again while the probes stay on it. The meter is ready for the next one when it sees
the probes lifted: {{ says("OL") }}, no reading, or a value below one fifth of the limit nearer to zero (here, below
about 2 kΩ). After a fail, a steady pass at another value counts even without lifting, so a part held badly at first
can count twice.

The check compares the reading itself, even when {{ key("REL") }} shows a difference. {{ key("HOLD") }} and open lists
pause it; the {{ says("Statistics") }} page does not. A temperature tolerance is a percentage of the value in °C, even
when the screen shows °F.

A check also ends if you hold its key again with no list open, leave the multimeter or change the function.

### What a check does not see {.checks}

- **An open part, a shorted one, or one of a far lower value.** An open resistor reads {{ says("OL") }}, like lifted
  probes. A reading below one fifth of the limit nearer to zero is taken for lifted probes too, though the screen shows
  {{ says("FAIL") }}. Neither is counted.
- **Limits with zero at one end or between them.** Only {{ says("OL") }} or no reading then makes the meter ready for
  the next part. With the probes off, a voltage or a current shows a small number instead. It can count as a pass
  itself, and then nothing more counts until you end the check and start it again.
- **Close to a limit, the meter's own error decides**: up to 23 Ω either way at 10 kΩ
  ({{ ref("reference/specifications", "Specifications") }}). A part that reads that close is undecided: give it a pile of
  its own.
- **Your fingers.** Keep them off the legs of the part: a path of 1 MΩ through your hands turns 10 kΩ into
  9.90 kΩ.
- **One quantity only.** A pass says nothing about what else may be wrong with a part.

Messages you may meet:

| Message | What to do |
|:--|:--|
| {{ says("No limits set") }} | Take the values: steps 6 and 7, from {{ menu("Measurement", "QC check") }}. |
| {{ says("Needs a valid reading") }} | Wait for a number. To save a limit, keep the probes on the reference. |
| {{ says("Hold the key of the mode in use") }} | Hold the key of the function on the screen: F1 voltage, F2 resistance or capacitance, F3 amperes, F4 milliamps, millivolts or temperature. |
| {{ says("QC is not available in this mode") }} | Choose another function. |
| {{ says("QC off") }} | The check ended with nothing counted. |
| {{ says("QC settings reset") }} | Take your limits again. |
| {{ says("Limits are for Resistance") }}, or another function | It shows for a moment as the function changes, and the check ends. |
| {{ says("Could not save the results") }} | The drive cannot be written, and counting stops: {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}. |
| {{ says("Storage error: settings may not save") }} | The same cause: your change may be lost. |
