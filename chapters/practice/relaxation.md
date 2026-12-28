{#! sources: circuits/circuits.yml (relaxation); tools/circuits.py (relaxation_facts, draw_relaxation; chip_leads: the chip from above, its leads and their names from course/datasheets.yml lm358, the sheet's page 3); the output's low end: the same sheet, page 23, Figure 5-47 (the current through R3 and R4 is 0.05 mA to 0.08 mA while the output is low); book citations are printed by book() from the manual's data, and the writer of this amendment opened neither book; this manual: practice/building, practice/timer-oneshot, scope-first/probe, scope-first/auto-setup, scope-trigger/edge, scope-measure/counter, scope-measure/cursors, scope-measure/xy-reference !#}
{% set c = circuits["relaxation"].facts %}
{% set l = ex("ds-lm358") %}
{% set tc = ex("tol-103") %}
An op-amp with four resistors and one capacitor makes a wave on its own. Three of the resistors set two switching levels.
The output charges the capacitor through the fourth. When the capacitor's voltage reaches one of the levels, the output changes direction, and the capacitor
starts to charge the other way. The result is a wave that goes on as long as the circuit has power.

**What it teaches.** How feedback sets two switching levels, how an RC network sets the rate, and why a real op-amp's
wave is slower than the textbook figure for a full swing.

{{ circuit("relaxation", "An oscillator from one op-amp. Three resistors set two switching levels at the plus input. A resistor from the output charges a capacitor at the minus input. Channel 1 shows the output, and channel 2 the capacitor. Below are the battery, with a capacitor across it, and the chip as it stands in the breadboard, seen from above, with the wiring of its second op-amp.") }}

### What you need

{{ bom("relaxation") }}

The LM358 holds two op-amps, and this circuit uses one. The other one is wired in the build below, so that it does not
float. You also need both probes with their ground clips, and the multimeter, as in {{ ref("practice/building", "How to build a circuit") }}.

### Build it

Count the chip's leads as {{ ref("chips/pins", "How the leads of a chip are counted") }} says. The sheet's pin table is
{{ l.pins }} ({{ l.pins_condition }}, page {{ l.pins_page }}): pins 1, 2 and 3 belong to the first op-amp, and pins 5, 6 and 7 to the second.

1. Turn the LM358 so that its notch is at the end away from you. Push it into the breadboard across the centre gap, so that
   no two pins share a row. Pin 1 is now to the left of the notch, as on the chip from above in the drawing.
2. Join pin 8 to the +9 V rail. Join pin 4 to a free row, the ground row.
   The ground row takes more legs and wires than one row has holes, so join a second free row to it with a wire.
   Both together are the ground row.
3. Put **R1** between the +9 V rail and pin 3. Put **R2** between pin 3 and the ground row. Put **R3** between pin 3
   and pin 1, the output.
4. Put **R4** between pin 1 and pin 2.
5. Put **C1** between pin 2 and the ground row.
6. Unused op-amp: join pin 7 to pin 6, and join pin 5 to pin 3, as the chip from above shows. Its two inputs must
   not float, or the chip can oscillate on its own or pick up noise.
7. Put **C2** across the battery: between the +9 V rail and the ground row, close to the chip.
8. Clip the channel 1 probe to pin 1 and the channel 2 probe to the junction of R4 and C1, at pin 2. Clip both ground
   clips to the ground row.
9. Check every wire against the drawing, and the chip's notch and its pin numbers against the chip from above. Then connect the battery last: its red wire to the +9 V rail, its black wire to the ground row.

### Measure it

1. If the multimeter is showing, press {{ key("MODE") }} for the oscilloscope. Turn both channels on. Set the channel 2 probe to X10 before you measure, and each channel to match the switch on its probe, as in
   {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}. An X1 probe adds its own load to the capacitor's
   node and changes the rate, so the frequency you read would be wrong. Set both channels to DC coupling, as in
   {{ ref("scope-controls/vertical", "Open the channel panel") }}: on AC the levels of step 3 are lost. Then press {{ key("MODE") }} for the meter. With both leads lifted, select DC volts and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }} before the leads touch the chip. Put the black lead on the ground row, and touch the red lead to pin 8 and then to pin 4: pin 8 reads close to
   the battery's voltage, and pin 4 close to 0 V. Lift the meter leads and press {{ key("MODE") }} to go back to the scope. Then let Auto Setup find the picture:
   {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.
2. Trigger on channel 1's rising edge, as in {{ ref("scope-trigger/edge", "The edge trigger") }}. Channel 1, the output,
   rises to about {{ c.top }} and falls to {{ l.vout_sink }}, not quite to the ground row. An LM358 does not pull its output all the
   way down while a current flows into it, and here R3 and R4 send it one ({{ l.vout_sink_condition }},
   page {{ l.vout_sink_page }}). The output is a square-like wave, and its edges slope
   a little: the LM358's slew rate is {{ l.sr }} ({{ l.sr_condition }}, page {{ l.sr_page }}). The slope is not a fault.
3. Channel 2, the capacitor, ramps between about {{ c.lower }} and about {{ c.upper }}. The lower level can read a little
   higher, because the output stops above the ground row. Put two cursors on the peaks of
   that ramp, as in {{ ref("scope-measure/cursors", "Cursors") }}, and read the two levels.
4. Read the frequency of channel 1 with the counter: {{ ref("scope-measure/counter", "The frequency counter") }}. The reading should be
   close to {{ c.frequency }}. The mark on C1 gives its value, and a letter M after it says that the part can be {{ tc.tolerance }} away, which is {{ tc.low }} to {{ tc.high }}. A
   difference of that size is common for this kind of capacitor, so your reading can differ by about that much.
5. Compare the two levels with the output's top. The output reaches about {{ c.top }}, which is below the supply, so the
   wave's rate is lower than the rate for a full swing. That rate, {{ c.ideal }}, is a calculation for an output that reaches
   the full supply. The capacitor's tolerance can hide the difference in a measured frequency, so judge it from the upper
   level you read in step 3, which should be about {{ c.upper }}.
6. Put the scope in XY mode, with channel 1 across and channel 2 up, as in
   {{ ref("scope-measure/xy-reference", "XY mode, reference traces and persistence") }}. The trace is a loop between the
   two levels. When you have seen it, set {{ says("View") }} back to {{ says("Y-T") }}: XY mode has no time axis, and the cursors do not work in it.

{{ figure("relaxation-trace", "Expected: the capacitor on channel 2 rising and falling between its two levels, and the output on channel 1 beneath it, high while the capacitor rises and low while it falls. Drawn from the kit's values, not measured.") }}

### When it goes wrong

Before you change a part or a wire for any of these, disconnect the battery. If the oscilloscope is showing, press
{{ key("MODE") }} for the meter. With both leads lifted, select DC volts, and put the black lead on the ground row. Touch the red
lead to pin 2's row, where C1's other leg is, and then to the +9 V rail, where C2 is. Both must read close to 0 V, as in
{{ ref("bench/safe", "Stay safe while you build") }}. Lift both leads, and make the change. Then check the circuit against the
drawing, connect the battery last, and press {{ key("MODE") }} to go back to the scope.

- **The output sits at the top or the bottom and does not change.** The plus and minus inputs may be swapped, pins 3 and 2,
  or R4 may not reach pin 2.
- **The wave is not square, and it looks noisy.** The unused op-amp may float. Check the connections of build step 6 against the
  chip from above in the drawing.
- **The frequency is far from {{ c.frequency }}.** If it is far too high, C1 may not reach pin 2 or the ground row. Otherwise C1 may be the
  wrong capacitor: read its mark against the parts list. A capacitor ten times larger makes the wave about ten times slower.
  Check the resistors too, with the battery off and the capacitors empty.
  Take each resistor out of the circuit in turn and push it into two free rows. Select resistance with both leads lifted, check its symbol, unit and hint, touch the tips together first, then clip the black lead on the row of one leg and the red lead on the row of the other, as {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} says, read it, and lift both clips. Put it back with the battery still disconnected.
  When every part is back, connect the battery as above, and measure the frequency again.
- **The trace changes when you touch the probe.** The channel 2 probe is on X1. Use X10, as in step 1.
- **The chip gets warm.** A chip taking far more current than it should can get hot enough to burn. At once, disconnect the battery, and touch the chip only after it has cooled. Then check for 0 V
  as above. With the battery still off, compare the chip with the chip from above in the drawing: the notch, and pin 1 to the
  left of it. Check that pin 8 is joined to the +9 V rail and pin 4 to the ground row, and check the battery's wires. Only then
  connect the battery again, and check pins 8 and 4 against ground. If the chip warms again, disconnect the battery at once, and stop.

::: {.callout .try}
With the scope back in the {{ says("Y-T") }} view, read the frequency twice: with the counter, and with two cursors across one full cycle of channel 1. Say which reading
is more exact, and why.
:::

**Read more.** {{ book("relaxation") }}.
