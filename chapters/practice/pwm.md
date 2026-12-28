{#! sources: circuits/circuits.yml (pwm); tools/circuits.py (rc_facts, pwm facts); book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; this manual: generator/background, generator/waveforms, generator/level-module, scope-first/probe, scope-first/auto-setup, scope-trigger/edge, scope-trigger/modes, scope-trigger/pretrigger, scope-measure/readouts, scope-measure/cursors, scope-measure/math-fft, scope-controls/vertical, scope-controls/horizontal, dmm-first/battery, dmm-functions/dc-voltage, dmm-tools/statistics (three readings a second), bench/safe, reference/specifications; src:src/acquisition/auto_setup.cpp (Auto Setup keeps the trigger's channel); src:include/openosc/instrument/mode_policy.hpp (a held MODE on the generator screen opens the multimeter); src:src/ui/components/footer_pages.cpp (REL: the two readout pages, then a page of scales); release:v0.23.12 !#}
{% set c = circuits["pwm"].facts %}
{% set g = ex("pwm-load") %}
{% set r = ex("tol-10k") %}
{% set e = ex("tol-1u") %}
{% set fw = ex("firmware") %}
A pulsed output does one of two things: it is high, or it is low. Measured slowly, it looks like a
steady voltage between those two levels. The part of each cycle spent high sets where that voltage sits.
A resistor and a capacitor smooth the pulses, so that the steady voltage shows up on the capacitor.

**What it teaches.** That the fraction of a cycle spent high gives a steady level, how long that level
takes to settle, and why the high and low levels must be measured before the steady level can be predicted.

{{ circuit("pwm", "A low-pass network. The generator's square wave goes in at the left. Channel 1 shows the pulses. Channel 2 shows the capacitor, where the steady level builds up.") }}

### What you need

{{ bom("pwm") }}

You also need both probes, and one more {{ c.drain_r }} resistor from the resistor pack. It is not in the drawing: it empties
**C1**, and it comes out again. How the generator joins the circuit is in {{ ref("practice/building#generator", "How to build a circuit") }}.

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}. The generator is the supply of this
circuit. Its signal lead stays off until the last step, and it comes off again before you push a part in or move a wire: see
{{ ref("bench/safe", "Stay safe while you build") }}.

1. Set the switch on both probes to **X1**, and both channels to {{ says("1:1") }}, as in
   {{ ref("scope-first/probe", "Set the probe ratio") }}. One of the things you will look at is small, and at X10 it would be
   ten times smaller still.
2. Push **R1** into the breadboard with one leg in one row, the input row, and the other in a second row, the output row.
   The input row is the point marked GEN.
3. Push **C1** in with its plus leg in the output row and its minus leg in a third row, the ground row.
   **C1** is an electrolytic capacitor, and it must go in this way round. The leg beside the stripe on its
   side is minus. Reversed, it can be damaged, so check the stripe before the signal lead goes on.
4. Clip the channel 1 probe to R1's leg in the input row, and the channel 2 probe to a leg in the output row.
5. Clip **both** ground clips to C1's leg in the ground row, and connect the generator's ground lead to the ground row too.
6. Check every part, wire and clip against the drawing.
7. Last, connect the generator's signal lead to the input row, as in
   {{ ref("practice/building#generator", "How to build a circuit") }}.

### What flows through the output

R1 is the only part between the generator and the rest of the circuit, and the generator is the circuit's only source,
so R1 is enough: no capacitor is needed in series, because no other source can make a steady path to GEN. What flows
is the generator's own load. The largest current is the high level, which you read on channel 1 below, over R1: {{ g.current }} for each
volt of it, when the output goes high into an empty C1. It falls as C1 charges, and it is the current the instrument supplies.

### Look at the pulses

The resistors of the pack are within {{ r.tolerance }} of their value. The electrolytic capacitor can be {{ e.tolerance }}
away from its printed value, and the time it takes to settle moves with it. Treat the figures below as a
guide, and check them against your own parts.

1. Set the generator to a square wave at {{ c.pwm_hz }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}, and its duty to {{ c.duty }}, as in
   {{ ref("generator/waveforms", "Set the duty of a square wave") }}. Switch its output on, and check that it reads
   {{ says("On") }}, as in {{ ref("generator/background", "Tell whether the output is on") }}.
{% if board.id == "zt703s" %}
   On the ZT-703S, keep the square at this frequency.
{% else %}
   On the ZT-706S, the amplitude sets the height of the square; see
   {{ ref("generator/level-module", "The amplitude on the ZT-706S") }}.
{% endif %}
2. Tap {{ key("MODE") }} for the oscilloscope. Turn both channels on, and set both to DC coupling, as in
   {{ ref("scope-controls/vertical", "Open the channel panel") }}. Set an edge trigger on channel 1 in
   {{ says("Auto") }} mode, as in {{ ref("scope-trigger/edge", "Set up an edge trigger") }}.
3. Let Auto Setup find the picture, as in {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}. Channel 1 shows
   the pulses. Channel 2 shows a line that looks straight: the steady level.
4. Read the low and the high level on channel 1. The bottom of the square is
   the low level, and the top is the high level. Do not assume the low level is zero volts. Set channel 1's first two readouts to
   {{ says("Bottom (robust low)") }} and {{ says("Top (robust high)") }}, as in
   {{ ref("scope-measure/readouts", "Choose the readouts") }}.
   {% if board.id == "zt703s" %}Check: the high level is above the low one, and the same in every period.{% else %}Check: the gap between
   the two levels is near the amplitude the generator is set to. That amplitude is nominal ({{ ref("generator/level-module", "Output level") }}): one instrument, set to a sine of {{ board.observed.generator_sine.setting }}, read {{ board.observed.generator_sine.peak_to_peak }} peak to peak. Use the levels you read.{% endif +%}
5. Read channel 1's {{ says("Duty") }} readout as well: {{ key("REL") }} turns to the page that has it. It should be close to
   {{ c.duty }}. Write down the two levels and the duty: you need them for the sum at the end.

### See the wobble

C1 takes a little charge while a pulse is high and gives it back while it is low. So the steady level has a small wobble.

1. Set channel 2 to AC coupling. The steady level goes, and the trace moves to channel 2's zero.
2. Turn down channel 2's volts per division, as in {{ ref("scope-controls/vertical", "Change the volts per division") }}, until
   the wobble is a few divisions tall. Set the time per division to {{ c.wobble_division }}, as in
   {{ ref("scope-controls/horizontal", "Change the time per division") }}. The trigger stays on channel 1, whose pulses have the
   same period, so the picture stands still. The wobble comes once every {{ c.period_pwm }}.
3. Press {{ key("REL") }} until channel 2's {{ says("Vpp") }} is back above the grid, and read it. At half duty the wobble is about {{ c.ripple }} of the difference between the
   high and low levels. The readout counts the fuzz of the trace too, so it may read a little more.
4. Take the spectrum of channel 2, as in {{ ref("scope-measure/math-fft", "MATH and FFT") }}. The peak sits at {{ c.pwm_hz }},
   the frequency of the wobble. If it is squeezed against the left edge, choose a slower time per division: the spectrum then
   covers fewer frequencies.
5. Now put the picture back: set {{ says("View") }} to {{ says("Y-T") }} and channel 2 to DC coupling, and run Auto Setup again.

{{ figure("pwm-wobble", "Expected: channel 1, the square, and below it channel 2 on its own scale: the small wobble about the steady level, one period marked. On AC coupling the steady level lies on channel 2's zero. Drawn from the circuit's numbers, not measured.") }}

### Catch the climb

An empty C1 climbs to the steady level in about {{ c.five_tau }}, too fast to follow by eye. A single capture keeps the climb,
and you start it by connecting the generator's signal lead.

1. Set the trigger to channel 2 and a rising edge, with the level about halfway between channel 2's zero and its steady
   level, as in {{ ref("scope-trigger/edge", "Set up an edge trigger") }}.
2. Set the time per division to {{ c.climb_division }} and the pretrigger to {{ c.climb_pretrigger }}, as in
   {{ ref("scope-trigger/pretrigger", "Move the trigger point") }}. The whole climb then fits on the screen.
3. Take the generator's signal lead off the input row. Push the extra {{ c.drain_r }} resistor into the output row and the
   ground row, the two rows that C1's legs are in, and leave it there for at least {{ c.drain_wait }}. Its legs hold it, so no
   hand is needed.
4. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With both leads lifted, select DC volts and check
   the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Touch the black lead to C1's minus leg, in the ground row, then the
   red lead to its plus leg, in the output row: the meter must read close to 0 V.
5. Lift both leads, and take the extra resistor out again.
6. Press {{ key("MODE") }} for the oscilloscope: unless a program has turned on
   {{ ref("computer/remote#parallel", "parallel mode") }}, it captures nothing while the meter is on the screen. Press
   {{ key("F3") }} until the {{ says("Trigger") }} card shows {{ says("SNGL") }}, as in
   {{ ref("scope-trigger/modes", "Change the mode") }}. Read the top line. If it reads {{ says("SGL WAIT") }}, the scope is
   armed. If it reads {{ says("SINGLE") }} or {{ says("STOP") }}, press {{ key("HOLD") }} to arm it, and read the top line again.
7. Only when it reads {{ says("SGL WAIT") }}, connect the generator's signal lead to the input row again. The capacitor climbs,
   the armed trigger catches the climb, and the top line changes to {{ says("SINGLE") }}.
8. Measure the climb with the time cursors, as in {{ ref("scope-measure/cursors", "Measure with time cursors") }}: one line where
   channel 2 leaves its zero, the other where it looks level. The time between them should be about {{ c.five_tau }}. Switch the
   cursors off, as in {{ ref("scope-measure/cursors", "Turn them off") }}.
9. In the trigger panel, set {{ says("Source") }} back to {{ says("CH1") }} and {{ says("Mode") }} to {{ says("Auto") }}. That
   lets the captured climb go, so do it only when you have seen enough of it.

{{ figure("pwm-climb", "Expected: channel 2 climbing from 0 V, an empty capacitor, to the steady level over about five time constants of the circuit, with the trigger level marked. Drawn from the circuit's numbers for a low level of 0 V, not measured.") }}

### Read the steady level

1. Press {{ key("MODE") }} for the meter. With both leads lifted, select DC volts, as in
   {{ ref("dmm-functions/dc-voltage", "DC voltage") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}: the top left reads {{ says("DC") }}, the unit
   is {{ says("V") }}, and the hint reads {{ says("COM+V") }}.
2. Touch the black lead to C1's minus leg, in the ground row, then the red lead to its plus leg, in the output row. Hold both
   there until the number stands still, and read it. Then lift both leads. The meter shows the steady part, so the wobble is
   not in the reading.
3. {{ place("average") }}Compare the reading with the sum. The steady level is the low level plus the duty times the difference
   between high and low:

   $$V_{\mathrm{low}} + D\,(V_{\mathrm{high}} - V_{\mathrm{low}})$$

   Here $V_{\mathrm{low}}$ and $V_{\mathrm{high}}$ are the low and high levels, and $D$ is the duty, written as a fraction: a duty of one half is 0.5.
   Take the levels and the duty that you wrote down.

The two should come out close together, not equal: the oscilloscope reads its levels less exactly than the meter reads a
voltage, as {{ ref("reference/specifications", "Specifications") }} shows. Only if they are far apart, look for a fault.

### When it goes wrong

Before you move a wire, a clip or a part, take the supply away and empty C1, as {{ ref("bench/safe", "Stay safe while you build") }}
asks: steps 3 to 5 of "Catch the climb" do it. Then make the change, check the circuit against the drawing, connect the
generator's signal lead last, and press {{ key("MODE") }} for the oscilloscope.

- **Channel 2 is zero.** Look at its coupling first: on AC coupling the steady level is taken away. If it is on DC coupling and
  channel 1 shows the pulses, the output row is joined to the ground row, or R1 or the channel 2 probe is not in its row.
- **Channel 2 shows the same pulses as channel 1.** C1 does not reach from the output row to the ground row, so nothing smooths
  the pulses, or both legs of R1 are in one row.
- **The meter's reading keeps moving.** The circuit settles within {{ c.five_tau }}, sooner than the meter takes its next
  reading. If the number still moves after a few seconds, one of the tips may not touch its leg well.
- **Nothing changes when you change the duty.** The output is off. Switch the output on, and check that it reads
  {{ says("On") }}. A square with the output off is the instrument's {{ fw.reference_hz }} reference, not your
  wave, as {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} explains.
- **The steady level is not the battery's voltage times the duty.** This circuit is not run from the battery. The level
  comes from the pulses, whose two levels you read on channel 1.
- **C1 is warm, or smells.** At once, take the generator's signal lead off the input row, and any other supply too: switching the
  output off is not enough. Do not touch C1 until it has cooled. Then empty it as above, take it out, and do not use it again: its outside does not
  show what the heat did inside. Before a new one goes in, find the cause. C1 may have been the wrong way round: its stripe
  belongs at the ground row. Both legs of R1 may be in one row, so that R1 no longer limits the current. Or a second supply is on
  the circuit. With R1 in its place and the generator alone, too little current flows to warm C1.

::: {.callout .try}
See how the steady level follows the duty. The meter is showing, and both leads are lifted. Hold {{ key("MODE") }} for the
generator, and set the duty near one end of its range, but not at the very end. Hold {{ key("MODE") }} again: from the
generator's screen, that opens the meter. Touch the leads to C1's legs as before, read the steady level, and lift the leads. Do
the same with the duty near the other end. The two levels you wrote down still hold, so work the sum with each duty: the steady
level should follow the duty in proportion, between the low and the high level. When you have finished, take the generator's
signal lead off first.
:::

**Read more.** {{ book("pwm") }}.
