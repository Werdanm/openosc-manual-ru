{#! sources: circuits/circuits.yml (timer-astable); tools/circuits.py (astable_facts; chip_leads: the chip from above, its leads and their names from course/datasheets.yml ne555, the sheet's page 3); time/timer and time/counting (the spread of the chip's levels, the counter's step); src:include/openosc/acquisition/measurements.hpp and src:src/acquisition/measurements.cpp (CounterCheck: how far the counter and the picture's readout may differ); book citations are printed by book() from the manual's data, and the writer of this amendment opened neither book; this manual: scope-trigger/edge, scope-measure/readouts, scope-measure/counter, scope-measure/xy-reference, scope-controls/roll, scope-first/probe !#}
{% set c = circuits["timer-astable"].facts %}
{% set n = ex("ds-ne555") %}
{% set tc = ex("tol-103") %}
{% set g = ex("gate-count") %}
The 555 is a small chip that makes pulses. Wired like this, it needs no input: it switches its output
on and off by itself for as long as it has power. Two resistors and one capacitor set how fast.

**What it teaches.** Triggering on a signal that is not the generator's, reading frequency and duty
from the screen, and watching two points of one circuit at the same moment.

{{ circuit("timer-astable", "A 555 timer that runs by itself. The numbers beside the chip are its pin numbers. Channel 1 shows the output, and channel 2 shows the capacitor that sets the timing. Below are the battery and the chip as it stands in the breadboard, seen from above.") }}

### What you need

{{ bom("timer-astable") }}

You also need both probes and the multimeter.

### Build it

Count the chip's leads as {{ ref("chips/pins", "How the leads of a chip are counted") }} says. The sheet's pin table is
{{ n.pins }} ({{ n.pins_condition }}, page {{ n.pins_page }}).

1. Turn the 555 so that its notch is at the end away from you. Push it into the breadboard across the gap in the middle,
   so that no two pins share a row. Pin 1 is now to the left of the notch, as on the chip from above in the drawing.
2. Join pin 8 and pin 4 to a free row, the +9 V row. Join pin 1 to another free row, the ground row.
   The ground row takes more legs and wires than one row has holes, so join a second free row to it with a wire.
   Both together are the ground row.
3. Put **R1** between the +9 V row and pin 7, and **R2** between pin 7 and pin 6.
4. Join pin 6 to pin 2 with a wire.
5. Put **C1** between pin 2 and the ground row, and **C2** between pin 5 and the ground row.
6. Put **C3** between the +9 V row and the ground row, as close to the chip as you can. It keeps the
   chip's own switching from disturbing its supply.
7. Clip the channel 1 probe to pin 3 and the channel 2 probe to pin 2. Clip both ground clips to the
   ground row.
8. Check every wire against the drawing, and the chip's notch and its pin numbers against the chip from above. Then connect the battery last: its red wire to the +9 V row, its black wire to the ground row.

### Measure it

1. If the multimeter is showing, press {{ key("MODE") }} for the oscilloscope. Turn both channels on. Set the switch of
   the channel 2 probe to X10: at X1 the probe loads C1 more, and that changes the timing. Set both channels to match the
   switch on their probes, as in
   {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}. Set both channels to DC coupling, as in
   {{ ref("scope-controls/vertical", "Open the channel panel") }}, so that the steady voltages and the thresholds show.
   Then let Auto Setup find the picture.
2. Trigger on channel 1, as in {{ ref("scope-trigger/edge", "The edge trigger") }}. The picture should stand still.
3. Read the frequency and the duty of channel 1, as in
   {{ ref("scope-measure/readouts", "Automatic measurements") }}.
4. Look at channel 2. The capacitor's voltage climbs while the output is high and falls while it is low.

| What | Worked out from the parts |
|-----|-----|
| Frequency | {{ c.frequency }} |
| One cycle | {{ c.period }} |
| Output high for | {{ c.high }}, which is {{ c.duty }} of the cycle |
| Output low for | {{ c.low }} |
| Capacitor swings between | about {{ c.third }} and {{ c.two_thirds }} |

The mark on C1 gives its value, and a letter M after it says that the part can be {{ tc.tolerance }} away, which is {{ tc.low }} to {{ tc.high }}. A
difference of that size is common for this kind of capacitor. Expect your frequency to differ from the table by about that, in the opposite direction: a capacitor that
is a little above its mark gives a lower frequency. The resistors add little to that. The chip's own two levels vary as well, as
{{ ref("time/timer", "The 555 timer") }} says.

The chip switches its output low when the capacitor reaches the threshold level, {{ n.thres_share }}, and high again
when it has fallen to the trigger level, {{ n.trig_share }} (page {{ n.thres_share_page }}). With both channels on the screen you can see that happen: each turn of
channel 2 lines up with an edge of channel 1.

{{ figure("timer-astable-wave", "Expected: the capacitor on channel 2 between its two levels, and the output on channel 1 beneath it, high while the capacitor charges and low while it empties. Drawn from the kit's values and the sheet's equations, not measured.") }}

### Count it as well

1. Show the frequency counter for channel 1, as in {{ ref("scope-measure/counter", "The frequency counter") }}.
2. Compare its reading with the frequency you read from the picture, and with {{ c.frequency }} above. The two readings are
   made in different ways. The readout times the cycles in the captured picture. The counter counts the edges of the signal
   for a set time, so its reading moves in steps of one edge: {{ g.step }} for a {{ g.frequency }} signal, as
   {{ ref("time/counting", "Counting edges in a gate") }} works out. Neither is exact, and the two should agree to
   within a few such steps.

### See how steady it is

1. Switch on persistence, as in
   {{ ref("scope-measure/xy-reference", "XY mode, reference traces and persistence") }}. Each new trace is then drawn
   over the old ones instead of replacing them.
2. Look at the edges of channel 1 that are far from the trigger point. They should grow a little thicker.
3. Switch persistence off again, so that old traces no longer stay on the screen.

### Before you change anything

Do this each time you move a part, a wire or a probe of this circuit.

1. Disconnect the battery.
2. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With both leads lifted, select DC volts and check
   the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}.
3. Each capacitor has one leg in the ground row. Put the black lead on the ground row. Touch the red lead to pin 2's row,
   where C1's other leg is, then to pin 5's row for C2, then to the +9 V row for C3. Each must read close to 0 V. If one does
   not, go on as {{ ref("bench/safe", "Stay safe while you build") }} says.
4. Lift both leads. Only now make the change.
5. Check the wiring against the drawing. Connect the battery last, and press {{ key("MODE") }} to go back to the scope.

### Slow it down until you can see it

A larger C1 makes the timer so slow that an LED can show it. The drawing gives the circuit after the change.

{{ circuit("timer-astable-slow", "The same timer made slow. C1 is now the larger capacitor, its plus side at pins 2 and 6, and R3 and the LED D1 are new at pin 3. Everything else stays as it was.") }}

1. Disconnect the battery and check the capacitors, as in "Before you change anything" above.
2. Take C1 out, and put the larger electrolytic capacitor from the variations in the parts list in its place. This kind
   has a plus side and a minus side: the leg beside the stripe is minus and goes to the ground row, and the other leg goes to
   pin 2's row.
3. Put the {{ circuits["timer-astable-slow"].facts.r3 }} resistor from the variations, **R3**, between pin 3 and a free row. Put the LED, **D1**, between that row and the
   ground row, with its longer leg towards R3 and its shorter leg in the ground row.
4. Check C1's stripe, R3 and the LED's legs against the drawing above, then connect the battery last. The LED should now
   blink: one cycle takes about {{ c.blink_period }}.
5. Press {{ key("MODE") }} to go back to the scope. A signal this slow suits Roll mode, where the trace moves across the screen like a paper chart:
   see {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}.
6. To go back to the first circuit, follow "Before you change anything" again: take out R3 and the LED, and put the
   ceramic C1 back in place of the larger one. Then let Auto Setup find the picture again.

### When it goes wrong

- **Nothing on channel 1.** Check that the battery is on. If the oscilloscope is showing, press {{ key("MODE") }} for the
  meter. With both leads lifted, select DC volts and check the three things in
  {{ ref("dmm-first/battery#check", "Measure a battery") }}. Put the black lead on the ground row, and touch the red lead to
  pin 8, to pin 4 and to pin 1. Pins 8 and 4 should read the battery's voltage, and pin 1 close to 0 V. Then compare the
  chip's notch with the chip from above in the drawing: pin 1 is to the left of it. Lift both leads and press
  {{ key("MODE") }} to go back to the scope.
- **The output stays high or stays low.** The wire between pin 6 and pin 2 is missing, or R1 or R2 does not reach its rows.
- **The frequency is far off.** If it is far too high, C1 may not reach its two rows. Otherwise C1 or a resistor may have the
  wrong value. Follow "Before you change anything" above. Read the mark on C1 against the parts list, and
  take R1 and R2 out of the circuit. Push
  each into two free rows and measure it with resistance: with both leads lifted, select resistance, check its symbol, unit and hint, touch
  the tips together to see a reading near zero, then clip the black lead on the row of one leg and the red lead on the row of the other, as {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} says, and read it. Lift both clips.
  Then put both resistors back with the battery still disconnected, check the wiring against the drawing, connect the battery
  last, press {{ key("MODE") }} to go back to the scope, and measure the frequency again.
- **The picture will not stand still.** The trigger's level is outside the signal of the channel it is set to. Set the
  trigger to channel 1, and move the level to about the middle between the output's low and its high.
- **The chip gets warm.** A chip taking far more current than it should can get hot enough to burn. At once, disconnect the battery, and touch the chip only after it has cooled. Then check for 0 V
  as in "Before you change anything" above. With the battery still off, compare the chip with the chip from above in the
  drawing: the notch, and pin 1 to the left of it. Check that pins 8 and 4 are joined to the +9 V row and pin 1 to the ground
  row, and check the battery's wires. Only then connect the battery again, and check pins 8 and 4
  against ground. If the chip warms again, disconnect the battery at once, and stop.

::: {.callout .try}
Start from the first circuit, with the ceramic C1 in its place. Follow "Before you change anything" to swap R2 for the
{{ c.try_r }} resistor from the variations, about twice its value. Before you measure, say whether the high
time gets longer or shorter, and why. Then measure it and compare it with the high time in the table. The parts give
{{ c.try_high }}. Put the original R2 back in the same way.
:::

**Read more.** {{ book("timer-astable") }}.
