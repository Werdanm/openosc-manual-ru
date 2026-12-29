{#! sources: circuits/circuits.yml (bounce); circuits/parts.yml (sw-push, r-10k, c-100n); tools/circuits.py (bounce_facts, draw_bounce); datasheet:Omron, Tactile Switch B3F, Cat. No. A070-E1-08, p3 (the bounce time of one maker's buttons of this kind; ds-omron-b3f) and p4 (which pins are joined; ds-omron-b3f); physics: a capacitor joined to a closed contact empties at once, and climbs through a resistor along a curve; book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; src:src/ui/scope/control_properties.cpp (the choices of Persistence); docs/SCOPE_TRIGGERS.md (the rise-time trigger's point is the crossing of the second level); this manual: practice/building, parts/switch, bench/breadboard, bench/safe, dmm-first/continuity, dmm-first/battery, scope-first/probe, scope-first/run-stop, scope-trigger/edge, scope-trigger/modes, scope-trigger/advanced, scope-trigger/pretrigger, scope-controls/vertical, scope-controls/horizontal, scope-controls/zoom-pan, scope-measure/cursors, scope-measure/xy-reference !#}
{% set c = circuits["bounce"].facts %}
{% set b = ex("ds-omron-b3f") %}
{% set bt = ex("ohm-loop") %}
A push button is a pair of springy contacts. When it is pressed, the contacts touch, spring apart and touch again
several times before they settle. A circuit that counts presses sees each of those contacts as a press. This circuit
shows the bounce, and then what a capacitor across the button makes of it.

**What it teaches.** What switch bounce looks like on the scope, how a resistor and a capacitor keep the bounces small,
and how a rise-time trigger finds the slow edge.

{{ circuit("bounce", "A push button and its bounce. The battery feeds R1, and the button goes from the node to ground. Channel 1 looks at the node. The dashed capacitor is added in the second part.") }}

### What you need

{{ bom("bounce") }}

You also need the channel 1 probe with its ground clip, the multimeter and its two test leads, and two clip leads from
{{ ref("bench/kit", "What to buy") }}. The capacitor is added in the second part, after the first part is built and
measured.

### Build it: the first part

1. Push the push button across the centre gap, two pins on each side of it. Inside the button its four pins are joined
   in two pairs. In Omron's buttons of this kind a pair is {{ b.pairs }}, and so across the gap (its B3F sheet, page
   {{ b.pairs_page }}). The kit's button names no maker: {{ ref("parts/switch", "Measure it") }} finds the pairs of yours.
   In a button made that way, two pins at opposite corners are never a pair, whichever way it is turned, so the steps
   use two of these. The row of the first is the **node row**. The row of the second, across the gap, is joined to the
   ground row in step 4. Put nothing into the rows of the two pins that are left: inside the button, each of them is
   joined to a pin you use.
2. Test the button before anything else goes in. If the oscilloscope is showing, press {{ key("MODE") }} for the meter.
   With both leads lifted, select continuity, as in {{ ref("dmm-first/continuity", "Find a broken wire") }}: the black
   lead in COM, the red lead in VΩHz, and the hint reads {{ says("COM+V") }}. Hold the tips with the two clip leads, as
   {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} explains, so that a hand is free for
   the button: the black lead on the row of the second pin first, then the red lead on the node row. It should stay silent
   with the button released, and beep while you press it. A beep means the resistance between the tips is below the
   meter's threshold. Then take both leads off the two rows.
3. Put **R1** between the plus rail and the node row.
4. Join the row of the second pin to the ground row with a jumper wire.
5. Set the switch on the channel 1 probe to X10. Clip its hook to the node row, and its ground clip to the ground row.
6. With both meter leads lifted, select DC volts and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Then clip the black lead on the ground row, and after it the
   red lead on the node row, with neither clip touching the other.
7. Check every wire against the drawing. The meter's two leads are not in it. Then connect the battery last: its red wire
   to the plus rail, its black wire to the ground row.

### Measure it: the first part

1. Read the node on the meter. With the button released, it reads close to the battery's voltage. Write this figure down:
   the second part uses it. With the button pressed, the node reads close to zero, and {{ c.pressed_current }} flows
   through R1 and the button.
2. Disconnect the battery. The meter now reads close to 0 V. Unclip the red lead, then the black one, and connect the
   battery again.
3. Press {{ key("MODE") }} to go to the scope: unless a program has turned on
   {{ ref("computer/remote#parallel", "parallel mode") }}, the oscilloscope captures nothing while the meter is on the
   screen. Set channel 1 to 10:1, to match the probe's switch, as in
   {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}. The probe goes from the node to ground, across the
   button. While the button is open, R1 and the probe share the battery's voltage between them. At X10 the probe has its
   larger resistance, so it pulls the node down least. Then set the volts per division so that the battery's {{ bt.volts }}
   fits the grid, as in {{ ref("scope-controls/vertical", "Volts per division") }}.
4. Trigger on channel 1, on the falling edge, as in {{ ref("scope-trigger/edge", "The edge trigger") }}. Set the level to
   {{ c.half }}, halfway between the node's two levels.
5. Set the time per division to {{ c.press_division }}, as in
   {{ ref("scope-controls/horizontal", "Time per division") }}, and the pretrigger to {{ c.press_pretrigger }}, as in
   {{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}. One maker, Omron, gives its buttons of this kind a
   bounce of {{ b.bounce }} (its B3F sheet, page {{ b.bounce_page }}), and that much fits on the screen after the trigger
   point. Yours may bounce for longer.
6. Set the mode to {{ says("Single") }}, as in {{ ref("scope-trigger/modes", "Auto, Normal and Single") }}. Read the top line
   before you press the button. If it reads {{ says("SGL WAIT") }}, the scope is armed: press the button once, and the picture
   catches the press. If it reads {{ says("SINGLE") }} or {{ says("STOP") }}, press {{ key("HOLD") }} to arm it, and press the
   button only when the top line reads {{ says("SGL WAIT") }}. The capture stays still on the screen. Make the time per
   division faster until the bounces separate, or zoom in on the edge, as in
   {{ ref("scope-controls/zoom-pan", "Zoom and pan") }}. Skip the first step of that section, because {{ key("HOLD") }} would
   run the scope again and release the capture at once. The time per division does not arm the scope, so before the next
   press read the top line again, and arm it as above, as in {{ ref("scope-first/run-stop", "Freeze and look") }}.
7. Measure the time from the first bounce to the last with two cursors, as in {{ ref("scope-measure/cursors", "Cursors") }}.
8. Use persistence to see many presses at once. Set the time per division back to {{ c.press_division }}. In the trigger
   panel, set the mode to {{ says("Normal") }}: the scope then runs at once, and waits for each press without being armed.
   Then set persistence to {{ says("Infinite") }}, as described in
   {{ ref("scope-measure/xy-reference", "XY mode, reference traces and persistence") }}, and press several times. Each press
   bounces a little differently, and the overlaid picture shows where the bounces fall. Check: the trace of a press starts
   at the high level and ends at the low level that you read in step 1. A trace that ends at the high level is the button
   being let go: the contacts can bounce then too, and each touch is a fall that can fire the trigger. A press can bounce
   for a shorter or a longer time than the one you measured in step 7, so some bounces can fall outside the two cursors. The longest one you see is what a
   circuit that counts presses has to wait out. The expected picture of one press is in the figure below.

{{ figure("bounce-press", "Expected: one press of the button, the node falling from the high level to the low level through several bounces. Drawn from the circuit's numbers, with the bounce times an illustration, not measured.") }}

### Build it: the second part

1. Disconnect the battery. Press {{ key("MODE") }} for the meter. With both leads lifted, select DC volts and check the
   three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Touch the black lead to the ground row first,
   then the red lead to the node row, and check that the node reads close to 0 V. Lift both leads.
2. Put **C1** across the button, with one leg in the node row and the other in the ground row. It is a ceramic capacitor, so
   either leg can go to either row. Check its mark against the parts list: the three digits give the value.
3. Check the wiring against the drawing. C1 is in now, and the probe and its ground clip are where they were. Connect the
   battery last, and press {{ key("MODE") }} to go back to the scope.

### Measure it: the second part

1. Clear away the presses of the first part. On the page where you set persistence, set {{ says("Persistence") }} to
   {{ says("0 ms") }}, which is off, and choose {{ says("Clear history and reference") }}. Leave the mode at
   {{ says("Normal") }}.
2. The levels in the next step are a tenth and nine tenths of a new battery's voltage. If the node read lower in step 1 of
   the first part, a used battery is the cause: set the low level to a tenth and the high level to nine tenths of what it
   read.
3. Set the trigger to the rise-time type, as in {{ ref("scope-trigger/advanced", "Pulse width, runt, rise time and video") }}:
   Type {{ says("Rise/fall time") }}, Source set to channel 1, {{ says("Slope") }} {{ says("Rise") }}, {{ says("Low level") }}
   {{ c.low_level }}, {{ says("High level") }} {{ c.high_level }}, and, on the panel's {{ says("Timing") }} page, {{ says("Time") }} {{ says("More than") }} with a
   {{ says("Lower limit") }} of {{ c.rise_limit }}. This trigger waits for a slow rise, and a sharp edge does not fire it.
4. Set the time per division to {{ c.smooth_division }}, as in {{ ref("scope-controls/horizontal", "Time per division") }}, and
   the pretrigger to {{ c.smooth_pretrigger }}, as in {{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}. The
   trigger point is the moment when the node passes the high level, at the end of the rise. The rise itself therefore
   lies before that point, and the whole of it must fit there.
5. Press the button and hold it. The node drops at once, because the button empties C1 directly, with no resistor between.
   A fall does not fire this trigger, so the top line goes on reading {{ says("WAIT") }}. Now let the button go. The picture
   shows the node rise in one slow curve, from {{ c.low_level }} to {{ c.high_level }} in about {{ c.rise }}. Put the two
   cursors where the curve passes those two levels, and read the time between them.
6. Look at the picture just before the slow rise. The capacitor does not stop the contacts from bouncing. When they touch
   again while the button is let go, each touch empties C1 at once, and the node starts again from the bottom. Between
   two touches it has little time to climb: it needs about {{ c.half_gap }} to get halfway. So a bounce leaves only a
   short climb and a sharp drop, and the last climb is the long one, as the figure below shows. Yours may show none, or
   more of them. A circuit that switches at half the battery's voltage does not see a bounce that stays below
   it.

{{ figure("bounce-smooth", "Expected: the node after the button is let go. The two short climbs are contacts that touch again, and each touch empties the capacitor. Then comes the slow rise between the two levels. The climbs are drawn from the circuit's numbers, the times of the touches are an illustration, and nothing is measured.") }}

### When it goes wrong

- **The node never changes.** Disconnect the battery, and check with DC volts that the node, and C1 if it is in, reads
  close to 0 V, as in {{ ref("bench/safe", "Stay safe while you build") }}. If the node was always high, the button does not
  join it to ground: check that one pin is in the node row, and that the jumper wire goes from the row of the pin at the
  opposite corner to the ground row. If it was always low, the battery is open or flat, or R1 does not reach the plus rail
  or the node row, or the button joins the node to ground all the time: its two pins are a joined pair, its four pins are all on one side of the
  gap, or its contacts are stuck. The test in step 2 of "Build it: the first part" tells you about the button: take R1
  and C1 out for it. Then connect the battery last.
- **No bounce shows.** Some buttons bounce very little. Press several times, reading the top line and arming the scope before
  each press, as in step 6 of "Measure it: the first part", and make the time per division faster. Or change the
  button: disconnect the battery first, check with DC volts that the node reads close to 0 V, as in
  {{ ref("bench/safe", "Stay safe while you build") }}, change it, check the wiring against the drawing, and
  connect the battery last.
- **The rise is still sharp when you let go.** C1 is not across the button. Disconnect the battery first, and check with DC
  volts that C1 reads close to 0 V, as in {{ ref("bench/safe", "Stay safe while you build") }}. Then move it so that
  it joins the node row to the ground row, and connect the battery last.
- **The rise takes more or less time than {{ c.rise }}.** C1 may not be the value in the parts list: check its mark. A
  part of the right value is often a fifth above or below it, and the rise is then that much slower or faster. A used battery gives less than a new one, so set the
  two levels from what the node read, as step 2 of "Measure it: the second part" says.
- **The rise-time trigger never fires.** Check the levels and the limit: the low level is {{ c.low_level }} and the high
  level {{ c.high_level }}, or a tenth and nine tenths of the upper level your battery gives (step 2 of
  "Measure it: the second part"), and the lower limit is {{ c.rise_limit }}. Check too that the pretrigger leaves room for
  the whole rise before the trigger point, as in step 4.

::: {.callout .try}
This needs the circuit of the first part again. Disconnect the battery, check with DC volts that C1 reads close to 0 V, as
in {{ ref("bench/safe", "Stay safe while you build") }}, and take C1 out. Connect the battery last, and go back to the
scope. Set the trigger's type back to {{ says("Edge") }}, and then the trigger, the time per division, the pretrigger and the mode as in steps 4 to 6 of "Measure it: the first part". Press
the button slowly and look at the bounces, then arm the scope again and press quickly, with the same time per division.
Compare the two presses. Does a quicker press bounce more or less, and why might that be?
:::

**Read more.** {{ book("bounce") }}.
