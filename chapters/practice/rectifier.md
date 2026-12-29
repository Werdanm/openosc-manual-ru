{#! sources: circuits/circuits.yml (rectifier); tools/circuits.py (rectifier_facts: the ripple from one exact form; the peaks and the small shift from the circuit stepped through time, `rectified`, calculated from the generator height seen on one ZT-706S instrument); physics: a capacitor passes no steady current, so the average current through the diode comes back through R2; book citations are printed by book() from the manual's data, and the writer of this amendment opened neither book; this manual: generator/waveforms, generator/level-dac, generator/level-module, generator/background, scope-controls/vertical, scope-controls/horizontal, scope-measure/readouts, scope-measure/math-fft, scope-first/probe, dmm-functions/dc-voltage, dmm-functions/ac-voltage, practice/building, bench/breadboard, bench/safe, dmm-first/battery, settings/device/power/generator-reference !#}
{% set c = circuits["rectifier"].facts %}
{% set tr = ex("tol-10k") %}
A diode lets through only one half of each cycle, and a capacitor, C1, holds the voltage between the peaks. The small
wobble left is called ripple. Before the diode, a second capacitor, C2, takes away the steady part of the generator's wave.

**What it teaches.** Half-wave rectification, centring a wave, and ripple.

{{ circuit("rectifier", "A rectifier with a series capacitor. The generator's wave goes through R3, C2 and the diode. Channel 1 shows the wave at the diode's input, and channel 2 shows the output across R1 and C1.") }}

### What you need

{{ bom("rectifier") }}

You also need both probes, the multimeter, and one more {{ c.drain_r }} resistor from the resistor pack. That resistor is not in
the drawing: it empties **C2** before you change the circuit, and it comes out again.

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}. The generator is the supply of this
circuit. Its signal lead comes off before you push a part in, or move a wire or a probe: see
{{ ref("bench/safe", "Stay safe while you build") }}.

1. Push **R3**, {{ c.series_ohms }}, into the breadboard with one leg in one row, the input row, and the other in a second row, the
   middle row. The input row is the point marked GEN.
2. Push **C2**, {{ c.c2 }}, in with one leg in the middle row and the other in a third row, the anode row. Its mark is {{ c.c2_mark }}. It is a ceramic
   capacitor, so either leg can go in either row. An electrolytic one, which has a plus side, does not belong here:
   which of the two rows is the more positive depends on where the generator's wave sits.
3. Push a short jumper wire into a fourth row, the ground row. Push **R2** from the anode row to the ground row.
4. Push **D1** in with its anode in the anode row, and its stripe end, the cathode, in a fifth row, the output row.
5. Push **R1** from the output row to the ground row. Leave **C1** out for now: the first measurement is without it.
6. Clip the channel 1 probe to the anode row. Set the switch on the channel 2 probe to X10, and clip it to the output row. Clip
   **both** ground clips and the generator's ground lead to the jumper wire in the ground row.
7. Check every part, wire and clip against the drawing. Only C1 is missing.
8. Last, connect the generator's signal lead to the input row, as in {{ ref("practice/building#generator", "How to build a circuit") }}.

R3 is in series with the generator's output, and it bounds every current through it, the one that charges C2 as well: {{ c.gen_bound_per_volt }} for
each volt that the generator's wave gets away from zero.

### See what the diode lets through

1. Set the generator to a sine wave of {{ c.f_fast }}, as in {{ ref("generator/waveforms", "Waveform and frequency") }}, and switch its output on.
   {% if board.id == "zt703s" %}On the ZT-703S, choose the {{ says("High") }} profile, as in
   {{ ref("generator/level-dac", "Output level") }}.
   {% else %}On the ZT-706S, set the amplitude {% if board.observed is defined and board.observed.generator_sine is defined %}to {{ board.observed.generator_sine.setting }}{% else %}high{% endif %}, as in
   {{ ref("generator/level-module", "Output level") }}.
   {% endif %}
2. Tap {{ key("MODE") }} for the oscilloscope. Set both channels to DC coupling, as in {{ ref("scope-controls/vertical", "Open the channel panel") }}. Set the channel 2 probe
   ratio to {{ says("10:1") }}, to match the switch on the probe, as in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}:
   an X1 probe would load R1; X10 loads it far less.
3. Set the time per division so that a few cycles fill the screen, as in {{ ref("scope-controls/horizontal", "Change the time per division") }}.
   Look at channel 1, on the anode row. C2 has taken the steady part of the generator's wave away: the wave is centred on the zero
   line, or a little below it, because the diode takes current only from its upper half.
4. Look at channel 2, on the output row. It shows only the upper halves.
5. Give both channels the same volts per division and the same zero line, as in
   {{ ref("scope-controls/vertical", "Change the volts per division") }} and
   {{ ref("scope-controls/vertical", "Move the wave up or down") }}. Compare the peaks. The peak on channel 2 is lower
   than the peak on channel 1 by about the diode's drop, {{ c.diode_drop }}.

### Empty C2 before a change

C1 empties through R1 by itself. C2 does not: once the signal lead is off, its leg in the middle row leads nowhere. You do not
need these steps yet. The text sends you here each time before you put a part in or take one out:

1. If the multimeter is showing, lift both its leads. Unclip the generator's signal lead from the input row. Switching the output off is
   not enough: the {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}, a square wave, can still be on the
   signal terminal.
2. Push the extra {{ c.drain_r }} resistor in from the input row to the ground row, and leave it there for at least {{ c.drain_wait }}. C2 empties
   through it, R3 and R2.
3. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter. With both leads in the air, select DC volts, as in
   {{ ref("dmm-functions/dc-voltage", "How to measure") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}.
4. The black lead stays on the ground row here, so the probes and the clips can stay on the circuit too. Touch it there first and hold it.
   Touch the red lead to the middle row, then to the anode row: both should read close to 0 V, and then C2 is empty. Touch it to the output row: close to 0 V as well, and then C1 is empty if it is in. If a
   reading stays up, lift both leads, check that every leg of the extra resistor, R3, R2 and R1 is in its row, and repeat from step 2.
5. Lift both leads, take the extra resistor out, and make the change.
6. Check that the extra resistor is out, and check the circuit against the drawing. Connect the generator's signal lead to the input row
   last. Press {{ key("MODE") }} for the oscilloscope.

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
   {{ c.ripple_slow }}. Expect a little less. The peaks of both channels are lower too{% if board.observed is defined and board.observed.generator_sine is defined %}, about {{ c.seen_slow_input_peak }} and
   {{ c.seen_slow_output_peak }} for the same wave from the generator{% endif %}: at a frequency this low, C2 keeps a larger part of the wave for itself.
4. Set the generator back to {{ c.f_fast }} and show channel 2's spectrum, as in
   {{ ref("scope-measure/math-fft", "MATH and FFT") }}: the wobble is the line at {{ c.f_fast }}, with smaller ones at two, three and more times that,
   because it is not a sine. Then set {{ says("View") }} back to
   {{ says("Y-T") }}, as that section says.
5. Press {{ key("MODE") }} for the multimeter. With both leads lifted, select DC volts, as in
   {{ ref("dmm-functions/dc-voltage", "How to measure") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Touch the black lead to the ground row first and hold it there, and touch the
   red lead to three rows in turn:
    - **The output row.** It should read close to the level of channel 2.
    - **The input row.** This is the steady part of the generator's wave.{% if board.observed is defined and board.observed.generator_sine is defined %} The wave we saw on one instrument stands on the zero line,
      from {{ board.observed.generator_sine.lowest }} up to {{ c.seen_pp }}, and the steady part of such a wave is half its height, {{ c.seen_average }}.{% elif board.id == "zt703s" %} On the ZT-703S nobody on this project
      has measured where the wave sits, so your reading is the answer.{% endif +%}
    - **The anode row.** C2 keeps that steady part back. A small reading with a minus sign is left, about {{ c.shift_ratio }} times the reading of the
      output row: the current that the diode passes comes back from the ground row through R2.
6. Lift both leads, and select AC volts, as in
   {{ ref("dmm-functions/ac-voltage", "How to measure") }}. Check that the top left reads {{ says("AC") }}, the unit beside the number is
   {{ says("V") }}, and the hint reads {{ says("COM+V") }}. Touch the black lead to the ground row first, then the red lead to the
   anode row: that is the RMS of the wave there, well below its peak. Lift both leads again after the reading, and press {{ key("MODE") }} to get the
   oscilloscope back.
   The meter and the probes are on one circuit here, with one common: the ground row. The probes' ground clips are joined inside the instrument, and to the generator's ground. {% if board.observed is defined and board.observed.com_to_scope_ground is defined %}On one {{ board.label }}, a continuity test between COM and a probe's ground clip found {{ board.observed.com_to_scope_ground.probe_ground_clip }}, and between COM and the generator's ground terminal, {{ board.observed.com_to_scope_ground.generator_ground_terminal }}; which function was selected, and whether the instrument was on, was not recorded. One reading does not establish a joint either way{% else %}No source says whether the meter's black lead is joined to them too{% endif %}, so while a probe or the generator is on the circuit, connect every return to the ground row and to nothing else: see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.

{{ figure("rectifier-trace", "The shape, expected: the wave after R3 and C2, centred a little below zero, and the output, which follows each top less the diode's drop and then falls slowly until the next top: the ripple. No heights are drawn, because the generator's level differs from board to board.") }}

### What the wobble is

While the diode is off, the load drains C1: in one time constant, {{ c.tau }}, the output falls to {{ c.decay_tau }} of its peak.

::: {.callout .try}
See why not every diode will do. Follow {{ ref("practice/rectifier", "Empty C2 before a change") }}. The change is D1: take the 1N4148 out, and fit
a 1N5817 Schottky from the diodes pack in its place, its stripe in the output row.
Its peaks rise about {{ c.schottky_rise }}. Compare the wobble and the lowest level of channel 2 with the 1N4148's at both
frequencies, and write down what changes. To put the 1N4148 back, follow the same steps again, with its stripe in the output row.
:::

### When it goes wrong

Before you touch a part or a clip, follow {{ ref("practice/rectifier", "Empty C2 before a change") }}.

- **Channel 2 goes below zero.** D1 is the wrong way round. Turn it so that its stripe is in the output row.
- **Channel 1 shows a square wave where you expect your sine.** That is the 1 kHz reference: the generator's output is off. It is
  not a fault. Switch the output on, as in {{ ref("generator/background", "Keeping the output on") }}.
- **Channel 1's wave stands well away from the zero line.** The middle row and the anode row are joined, so the steady part goes
  past C2. If the wave stands well below the line and channel 2 stays low, a leg of R2 is not in its row, or the output row is joined to
  the ground row.
- **Channel 2 stays near zero.** If channel 1 is flat too, the wave does not reach the anode row: the signal lead is off, a leg of R3 or
  C2 is not in its row, the anode row is joined to the ground row, or the output is off and the
  {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. If channel 1's wave is centred on the
  zero line, look at its peaks. Lower than the diode's drop, about {{ c.diode_drop }}, they do not get through: raise the generator's level.
  Higher than the drop, a leg of D1 or the channel 2 probe is not in its row.
- **The DC reading of the output row is close to zero.** Check the three things: the top left reads {{ says("DC") }}, the unit beside the number
  is {{ says("V") }}, and the hint reads {{ says("COM+V") }}. If they are right, lift both leads, press {{ key("MODE") }}, look at
  channel 2, and go by the rows above.

The kit's resistors are {{ tr.tolerance }} (its shopping list says so). For a ceramic capacitor, a value a fifth away from its marking is common. That of C1 moves the wobble, and that of C2 the peaks at {{ c.f_slow }}. {% if board.id == "zt703s" %}The volts the ZT-703S shows for its level are an estimate, and we have not measured it, so the peak of
channel 1 is the only measure of the level you have.
{% else %}The ZT-706S amplitude is nominal, so the peak of channel 1 is the only measure of the level you have.
{% endif %}

**Read more.** {{ book("rectifier") }}.
