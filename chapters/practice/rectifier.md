{#! sources: circuits/circuits.yml (rectifier); tools/circuits.py (rectifier_facts: the ripple from one exact form; the limit that decides C2's plus side, a share of the wave's height, checked there against the largest shift; the seen_* figures are calculated from the generator height seen on one ZT-706S instrument); datasheet:Nichicon, "Application Guidelines for Aluminum Electrolytic Capacitors", no number or date printed, page 1, 1. Circuit Design (4) (polarised; no reverse voltage; a part without polarity where the polarity can turn); src:src/acquisition/measurements.cpp:40 (the average is taken over all that is measured, not over whole waves); book citations are printed by book() from the manual's data, and the writer of this amendment opened neither book; this manual: generator/waveforms, generator/level-dac, generator/level-module, generator/background, scope-controls/vertical, scope-controls/horizontal, scope-measure/readouts, scope-measure/math-fft, scope-first/probe, dmm-functions/dc-voltage, dmm-functions/ac-voltage, practice/building, bench/breadboard, bench/safe, dmm-first/battery, settings/device/power/generator-reference !#}
{% set c = circuits["rectifier"].facts %}
{% set tr = ex("tol-10k") %}
A diode lets through only one half of each cycle, and a capacitor holds the voltage between the peaks. A series
capacitor, C2, first removes the generator's steady part. The small wobble left is called ripple.

**What it teaches.** Half-wave rectification, centring a wave, and ripple.

{{ circuit("rectifier", "A rectifier with a series capacitor. The generator's wave goes through R3, C2 and the diode. C2 is drawn the way it goes when the average of the generator's wave is above zero. Step 5 of Build it finds out whether yours is. Channel 1 shows the wave at the diode's input, and channel 2 shows the output across R1 and C1.") }}

### What you need

{{ bom("rectifier") }}

You also need both probes, the multimeter, and one more {{ c.drain_r }} resistor from the resistor pack. That resistor is not in
the drawing: it empties **C2** before you change the circuit, and it comes out again. The {{ c.ceramic_c2 }} ceramic capacitor is for
one case only, which step 5 of the build finds.

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}. The generator is the supply of this
circuit. Its signal lead comes off before you push a part in, or move a wire or a probe: see
{{ ref("bench/safe", "Stay safe while you build") }}.

::: {.callout .safety}
An electrolytic capacitor connected the wrong way round passes current and is damaged, and with a strong source it can
burst. C2 is one, and it has a plus leg. Here the generator limits the current, to a figure we do not have, and R3 bounds
it at {{ c.gen_bound_per_volt }} for each volt that the generator's wave gets away from zero. Steps 1 to 5 find which way round C2 goes before it is fitted.
:::

1. Push **R3**, {{ c.series_ohms }}, into the breadboard with one leg in one row, the input row, and the other in a second row, the
   middle row. The input row is the point marked GEN. R3 is the resistor in series with the generator.
2. Push a short jumper wire into a third row, the ground row. Clip **both** ground clips and the generator's ground lead to
   it. Clip the channel 1 probe to R3's leg in the input row. It stays there for steps 3 to 5 only.
3. Last, connect the generator's signal lead to the input row, as in {{ ref("practice/building#generator", "How to build a circuit") }}.
   Set a sine wave of {{ c.f_fast }}, as in {{ ref("generator/waveforms", "Waveform and frequency") }}, and switch its output on.
   {% if board.id == "zt703s" %}On the ZT-703S, choose the {{ says("High") }} profile, as in
   {{ ref("generator/level-dac", "Output level") }}.
   {% else %}On the ZT-706S, set the amplitude {% if board.observed is defined and board.observed.generator_sine is defined %}to {{ board.observed.generator_sine.setting }}{% else %}high{% endif %}, as in
   {{ ref("generator/level-module", "Output level") }}.
   {% endif %}
4. Tap {{ key("MODE") }} for the oscilloscope. Set channel 1 to DC coupling, as in
   {{ ref("scope-controls/vertical", "Open the channel panel") }}, and make the whole wave fit the grid. Set the time per division to
   {{ c.period_fast }}, as in {{ ref("scope-controls/horizontal", "Change the time per division") }}: each division then holds one whole
   wave, and a part of a wave would falsify the average. Read two of channel 1's readouts, as in
   {{ ref("scope-measure/readouts", "Choose the readouts") }}: {{ says("Vpp") }}, the height of the wave, and {{ says("Avg") }}, its
   average, which the list calls {{ says("Mean") }}.
5. Divide the height by {{ c.turn_parts }}. The result is the limit for this step: {% if board.observed is defined and board.observed.generator_sine is defined %}{{ c.turn_seen }} for a height of {{ c.seen_pp }}{% else %}{{ c.turn_example }} for a height of {{ c.turn_example_height }}{% endif %}, for example.
   Now look at the average, at its sign and at its number. If it is in mV, divide it by a thousand first: that gives volts.
    - **No minus sign, and the number is larger than the limit.** The average is above zero. C2's plus leg goes in the middle row, beside
      R3, as the drawing shows.
    - **A minus sign, and the number is larger than the limit.** The average is below zero. C2's plus leg goes on the other side, in the
      anode row of step 7.
    - **The number is smaller than the limit, with a minus sign or without one.** The average is too close to zero for an electrolytic
      capacitor, whichever way round it goes in. Use the {{ c.ceramic_c2 }} ceramic capacitor, marked {{ c.ceramic_mark }}, as C2. It has no plus side.

{% if board.id == "zt703s" %}
   On the ZT-703S nobody on this project has measured where the wave sits. The firmware drives that output from a
   converter's pin and a timer's pin, which cannot go below zero, but what the board does after the pin we do not know. So your own
   reading decides.
{% elif board.observed is defined and board.observed.generator_sine is defined %}
   In our one reading of a ZT-706S the wave stands on the zero line, from {{ board.observed.generator_sine.lowest }} up to
   {{ c.seen_pp }}. Its average is then half its height, {{ c.seen_average }}, and the plus leg goes in the middle row. That is one
   instrument: your own reading decides.
{% endif %}
6. Unclip the generator's signal lead from the input row. Switching the output off is not enough: while the oscilloscope
   is in use, the instrument can still put a 1 kHz square on the signal terminal, unless
   {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. No capacitor is in the circuit
   yet, so there is nothing to empty. Take the channel 1 probe off the input row.
7. Push **C2** in with one leg in the middle row and the other in a fourth row, the anode row. An electrolytic one has its plus leg where
   step 5 said; the ceramic one goes in either way round.
8. Push **R2** from the anode row to the ground row.
9. Push **D1** in with its anode in the anode row, and its stripe end, the cathode, in a fifth row, the output row.
10. Push **R1** from the output row to the ground row. Leave **C1** out for now: the first measurement is without it.
11. Clip the channel 1 probe to the anode row. Set the switch on the channel 2 probe to X10, and clip it to the output row. Both ground
    clips and the generator's ground lead stay on the ground row.
12. Check every part, wire and clip against the drawing. Only C1 is missing. Check the plus leg of an electrolytic C2 once more: it is where
    step 5 said.
13. Last, connect the generator's signal lead to the input row again. Leave the output switched on while the lead is on the circuit: with it off,
    the 1 kHz reference reaches C2, and that wave has an average of its own.

::: {.callout .why}
**Why this limit?** C2 lets no steady current through. It charges until it holds the difference between the averages on its two sides.
On the generator's side that is the average you read. On the diode's side it is a little below zero, by {{ c.shift_ratio }} times the average of the
output: the diode takes current only from the upper half of the wave, and that current comes back through R2. Worked out for these
parts, this small shift is always less than the limit, with C1 in or out and with either diode. So an average beyond the limit settles
C2's plus side for every step below. Closer to zero, the plus side can change from one step to the next, and an electrolytic capacitor
must not get any reverse voltage: the maker's guide we read says so.
:::

### See what the diode lets through

1. Set both channels to DC coupling, as in {{ ref("scope-controls/vertical", "Open the channel panel") }}. Set the channel 2 probe
   ratio to {{ says("10:1") }}, to match the switch on the probe, as in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}:
   an X1 probe would load R1; X10 loads it far less.
2. Look at channel 1. It is on the anode row now, after C2. The steady part is gone: the wave is centred on the zero line, or a little below it,
   because the diode takes current only from its upper half.
3. Set the time per division so that a few cycles fill the screen, as in {{ ref("scope-controls/horizontal", "Change the time per division") }}.
   Channel 2 shows only the upper halves.
4. Give both channels the same volts per division and the same zero line, as in
   {{ ref("scope-controls/vertical", "Change the volts per division") }} and
   {{ ref("scope-controls/vertical", "Move the wave up or down") }}. Compare the peaks. The peak on channel 2 is lower
   than the peak on channel 1 by about the diode's drop, {{ c.diode_drop }}.

### Empty C2 before a change

C1 empties through R1 by itself. C2 does not: once the signal lead is off, its leg in the middle row leads nowhere. Neither of its
legs is on the ground row, so the meter has to be alone on the circuit when it reads across C2. Do these steps each time
before you put a part in or take one out:

1. If the multimeter is showing, lift both its leads. Unclip the generator's signal lead from the input row, as in step 6 of the build.
2. Take both probes, both ground clips and the generator's ground lead off the circuit.
3. Push the extra {{ c.drain_r }} resistor in across C2, one leg in the middle row and the other in the anode row. Leave it for at least
   {{ c.drain_wait }}, then take it out.
4. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter. With both leads in the air, select DC volts, as in
   {{ ref("dmm-functions/dc-voltage", "How to measure") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}.
5. Touch the black lead to the row of C2's minus leg first, then the red lead to the row of its plus leg. With the ceramic one, take its
   two rows in either order. It should read close to 0 V. If it does not, lift both leads and repeat step 3.
6. If C1 is in, touch the black lead to the ground row first, then the red lead to the output row. It should read close to 0 V too. Lift both leads.
7. Now make the change.
8. Put both ground clips and the generator's ground lead back on the ground row, the channel 1 probe on the anode row and the channel 2
   probe on the output row. Check that the extra resistor is out, and check the circuit against the drawing. Connect the generator's
   signal lead to the input row last. Press {{ key("MODE") }} for the oscilloscope.

### Add the smoothing capacitor

1. Follow {{ ref("practice/rectifier", "Empty C2 before a change") }}. The change is **C1**: push it in from the output row to the ground row. C1 is
   ceramic: it has no plus side.
2. Look at channel 2: it is now a steady level with a wobble. Measure the wobble with the readouts, as in
   {{ ref("scope-measure/readouts", "Choose the readouts") }}: read channel 2's {{ says("Vpp") }} and its
   {{ says("Top") }}, and divide the first by the second. At {{ c.f_fast }} it should be about {{ c.ripple_fast }}.
   The figures let C1 drain for a whole cycle. The diode refills it during part of each cycle, so expect a little less.
   {% if board.observed is defined and board.observed.generator_sine is defined %}Calculated for the
   {{ c.seen_pp }} peak to peak seen on one instrument, the peaks are about {{ c.seen_input_peak }} on channel 1 and
   {{ c.seen_output_peak }} on channel 2, and the middle of channel 1's wave is about {{ c.seen_shift }} below the zero line.
   {% endif %}
3. Set the generator to a sine wave of {{ c.f_slow }}, and the time per division so that a few cycles fill the screen. One cycle now lasts
   {{ c.period_slow }}, and the output falls a long way between its peaks. The wobble should be about
   {{ c.ripple_slow }}. Expect a little less. With the ceramic capacitor as C2, both channels are also a little lower at this frequency.
4. Set the generator back to {{ c.f_fast }} and show channel 2's spectrum, as in
   {{ ref("scope-measure/math-fft", "MATH and FFT") }}: the wobble is a line at {{ c.f_fast }}. Then set {{ says("View") }} back to
   {{ says("Y-T") }}, as that section says.
5. Press {{ key("MODE") }} for the multimeter. Select DC volts, as in
   {{ ref("dmm-functions/dc-voltage", "How to measure") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Touch the black lead to the ground row first, then the red lead to the
   output row. It should read close to the level of channel 2. Then lift both leads, select AC volts, as in
   {{ ref("dmm-functions/ac-voltage", "How to measure") }}, and check that the top left reads {{ says("AC") }}, the unit beside the number is
   {{ says("V") }}, and the hint reads {{ says("COM+V") }}. Touch the black lead to the ground row first, then the red lead to the
   anode row: that is the RMS of the wave there, well below its peak. Lift both leads again after the reading, and press {{ key("MODE") }} to get the
   oscilloscope back.
   The meter and the probes are on one circuit here, with one common: the ground row. The probes' ground clips are joined inside the instrument, and to the generator's ground. {% if board.observed is defined and board.observed.com_to_scope_ground is defined %}On one {{ board.label }}, a continuity test between COM and a probe's ground clip found {{ board.observed.com_to_scope_ground.probe_ground_clip }}, and between COM and the generator's ground terminal, {{ board.observed.com_to_scope_ground.generator_ground_terminal }}; which function was selected, and whether the instrument was on, was not recorded. One reading does not establish a joint either way{% else %}No source says whether the meter's black lead is joined to them too{% endif %}, so while a probe or the generator is on the circuit, connect every return to the ground row and to nothing else: see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.

{{ figure("rectifier-trace", "The shape, expected: the wave after R3 and C2, centred a little below zero, and the output, which follows each top less the diode's drop and then falls slowly until the next top: the ripple. No heights are drawn, because the generator's level differs from board to board.") }}

### What the wobble is

While the diode is off, the load drains C1: in one time constant the output falls to {{ c.decay_tau }} of its peak.

::: {.callout .try}
See why not every diode will do. Follow {{ ref("practice/rectifier", "Empty C2 before a change") }}. The change is D1: take the 1N4148 out, and fit
a 1N5817 Schottky from the diodes pack in its place, its stripe in the output row.
Its peaks rise about {{ c.schottky_rise }}. Compare the wobble and the lowest level of channel 2 with the 1N4148's at both
frequencies, and write down what changes. To put the 1N4148 back, follow the same steps again, with its stripe in the output row.
:::

### When it goes wrong

Before you touch a part or a clip, follow {{ ref("practice/rectifier", "Empty C2 before a change") }}.

- **Channel 2 goes below zero.** D1 is the wrong way round. Turn it so that its stripe is in the output row.
- **Channel 1 shows a square wave where you expect your sine.** The generator's output is off. The instrument then sends a
  1 kHz reference square to the signal terminal while the oscilloscope is in use, unless
  {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. That is not a fault. Switch the output on, as in {{ ref("generator/background", "Keeping the output on") }}.
- **Channel 2 stays near zero.** If channel 1 is flat too, nothing reaches the circuit: the signal lead is off, a leg of R3 or C2 is not in its
  row, or the output is off and the {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. If channel 1 shows the
  wave, look at its peaks. Lower than the diode's drop, about {{ c.diode_drop }}, they do not get through, and the wave needs a higher level. The average can move with the level, and C2's plus side goes by the
  average. So take C2 out, and go through the build again from step 2 at the higher level, with the other parts left where they are. If the
  peaks are higher than the drop, a leg of D1 or the channel 2 probe is not in its row, or the output row is joined to the ground row.
- **The DC reading is close to zero.** Check the three things: the top left reads {{ says("DC") }}, the unit beside the number
  is {{ says("V") }}, and the hint reads {{ says("COM+V") }}. Use DC volts to read the mean of the output. If it stays close to zero, look at
  channel 2, and go by the rows above.
- **The output falls a long way between its peaks at {{ c.f_slow }}.** That is the wobble at a low frequency,
  not a fault. See step 3 of {{ ref("practice/rectifier", "Add the smoothing capacitor") }}.

The kit's resistors are {{ tr.tolerance }} (its shopping list says so). For a ceramic capacitor like C1, a value a fifth away from its marking is common, and it moves the wobble. {% if board.id == "zt703s" %}The volts the ZT-703S shows for its level are an estimate, and we have not measured it, so the peak of
channel 1 is the only measure of the level you have.
{% else %}The ZT-706S amplitude is nominal, so the peak of channel 1 is the only measure of the level you have.
{% endif %}

**Read more.** {{ book("rectifier") }}.
