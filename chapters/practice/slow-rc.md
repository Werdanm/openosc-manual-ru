{#! sources: circuits/circuits.yml (slow-rc); tools/circuits.py (slow_rc_facts); course/examples.yml (ohm-loop: the battery's voltage); boards/zt706s.yml probe (input_resistance, the X1 input); book: The Art of Electronics (book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; nothing is copied); physics, as the project lead ruled 2026-12-09 (an electrolytic connected the wrong way round passes current and is damaged, and with a strong source it can burst); datasheet:Omron, "Tactile Switch B3F", Cat. No. A070-E1-08, page 4, and datasheet:E-Switch, "Series TL1105 Switches", 28 February 2018, page 25 (which pins of a 6 mm button with four pins are joined inside); datasheet:Nichicon, "Application Guidelines for Aluminum Electrolytic Capacitors", Technical Notes CAT.8101H, page 15 (a reversed one passes current at a low voltage, and loses capacitance); figure slow-rc-button; this manual: dmm-first/continuity, dmm-first/resistor, dmm-functions/dc-voltage, dmm-tools/analog, dmm-tools/statistics, dmm-tools/logging, scope-controls/vertical, scope-controls/roll, scope-first/probe, safety/limits, practice/building !#}
{% set c = circuits["slow-rc"].facts %}
{% set bt = ex("ohm-loop") %}
This is the RC circuit of {{ ref("practice/rc-step", "A capacitor charging through a resistor") }}, made slow enough for
the multimeter to follow. A large resistor and a large capacitor charge over tens of seconds. A push button across the
capacitor empties it again.

**What it teaches.** The time constant at a pace you can watch on a meter, how a meter reading of a charging
capacitor is a curve, and how quickly the same capacitor empties through a small resistor.

{{ circuit("slow-rc", "A battery charges a capacitor through a large resistor. A push button across the capacitor, in series with a small resistor, empties it. The multimeter reads the point between the resistor and the capacitor.") }}

### What you need

{{ bom("slow-rc") }}

You also need the multimeter and its two test leads, and two clip leads from {{ ref("bench/kit", "What to buy") }}. {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows how the tips are held. The oscilloscope and one probe are used for the last measurement. The {{ c.try_r }} resistor is for the exercise at the end. Take
one more {{ c.drain_r }} resistor from the pack as well: it empties C1 if the button does not.

::: {.callout .safety}
C1 is an electrolytic capacitor, and it has a plus side and a minus side. Check its polarity before you connect the
battery. An electrolytic connected the wrong way round passes current, and with a strong source it can burst. We have not measured how this kit's capacitor behaves reversed, so do not test it. Here the {{ bt.volts }} battery is the source, so the plus leg, the one not beside the stripe, goes to the capacitor row, as step 5 shows. The drawing marks that side of C1 with a +.
:::

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}. The battery stays disconnected until the
last step.

SW1 has four pins, and which two of them you use matters. Inside the button the pins are joined in two pairs, and pressing
joins one pair to the other. The figure shows the pairs as the maker Omron gives them for its own buttons of this size (B3F,
Cat. No. A070-E1-08, page 4). {{ ref("parts/switch", "Measure it") }} finds the pairs of yours.

{{ figure("slow-rc-button", "SW1 across the centre gap, seen from above. By Omron's sheet the two pins that face each other across the gap are always joined, and pressing joins the two pairs. The two rows used here belong to two pins that are diagonally opposite. Drawn, not to scale.") }}

1. Push **SW1** across the centre gap, so that each of its four pins is in a row of its own, two on each side of the gap.
   Choose two pins that are diagonally opposite. They belong to different pairs whichever way the button is turned, so the
   path between them is open until you press. Leave the rows of the other two pins empty from now on: each of those pins is
   joined, inside the button, to one of the two you chose.
2. Check the button before anything else goes in. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With
   both leads lifted, select continuity, as in {{ ref("dmm-first/continuity", "Find a broken wire") }}: the black lead in COM,
   the red lead in VΩHz, and the hint reads {{ says("COM+V") }}. Clip the black lead on the row of one chosen pin and the red
   lead on the row of the other, so that a hand is free. The meter should stay silent with the button released, and beep while
   you press it. If it beeps while released, the two pins are not diagonally opposite, or the button's contacts are stuck:
   put that right before you go on. Then take both leads off.
3. Push **R2** in with one leg in the row of one of the two chosen pins, the button row, and the other leg in a new row, the
   capacitor row.
4. Push **R1** in with one leg in the capacitor row and the other in another new row, the plus row.
5. Push **C1** in with its plus leg, the one not beside the stripe, in the capacitor row, and its minus leg in one more new
   row, the ground row.
6. Join the row of SW1's other chosen pin to the ground row with a jumper wire.
7. Get the meter ready while the battery is still off. With both leads lifted, select DC volts, as in
   {{ ref("dmm-functions/dc-voltage", "DC voltage") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}: the top left reads {{ says("DC") }}, the unit is {{ says("V") }}, and
   the hint reads {{ says("COM+V") }}. Then clip the black lead on the ground row first, and the red lead on the capacitor row.
   Both hands are then free for the button.
8. Check every part and wire against the drawing, and once more which leg of C1 is beside the stripe. Then connect the battery
   last, its red wire to the plus row and its black wire to the ground row.

### Measure it

1. Watch the reading. It climbs from the moment the battery is connected, because C1 charges through R1. Wait until it is
   steady, about {{ c.five_tau }}: it is then close to the battery's voltage.
2. Start a session log, as in {{ ref("dmm-tools/logging", "Logging to a file") }}, and switch to the analog view, as in
   {{ ref("dmm-tools/analog", "The analog dial") }}, before you press the button.
3. Press the button and hold it for about a second, to empty C1. The reading drops to about {{ c.pressed_voltage }}.
   Release it. The release starts the count, and the needle climbs from it.
4. One time constant after the release, {{ c.tau }} later, the reading should be close to {{ c.one_tau_voltage }}.
   After five time constants ({{ c.five_tau }}), it is close to the battery's voltage. C1 is an electrolytic capacitor, and its
   capacitance can be a fifth away from its marking. Every time here can be a fifth longer or shorter with it.
5. When the reading is steady, stop the log: press {{ key("REL") }} briefly on the meter's screen. While the status word
   shows REC, that key stops the recording and does not change the reading.
6. Reset the statistics at {{ menu("Measurement", "Statistics", "Reset statistics") }}, as in
   {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}. Press the button, hold it for about a second, and
   release it. The minimum ends near {{ c.pressed_voltage }}, and the maximum is the final voltage, close to the
   battery's voltage. Wait until the reading is steady again before you read the maximum.

### Watch it on the oscilloscope

1. Take the meter off first. Disconnect the battery, and hold the button for at least {{ c.drain_wait }}, which puts R2 across
   C1 and empties it. The meter is still on C1's two rows: check that it reads close to 0 V. Then take both meter leads off.
2. Set the probe to X10, as in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}. Clip the channel 1 probe to
   the capacitor row, where the red lead was, and its ground clip to the ground row.
3. Press {{ key("MODE") }} to go back to the scope. Set channel 1 to match the probe, and to DC coupling, as in
   {{ ref("scope-controls/vertical", "Open the channel panel") }}: on AC the steady level of the trace is lost. Set the
   volts per division so that the whole rise, from 0 V to the battery's {{ bt.volts }}, fits on the screen.
4. Set Roll mode as in {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}, and the time per division to
   {{ c.roll_division }}, so that five time constants cross the grid.
5. Check the wiring against the drawing, and connect the battery last. The trace rises as C1 charges. When it is level, press
   and release the button as before: the trace falls at the press, and rises across the screen as the capacitor charges.
6. Look at the trace before and after the button, to compare the charge with the discharge. One time constant after the
   release, the level should be close to {{ c.one_tau_voltage }}, as the meter gave in step 4 above.

{{ figure("slow-rc-trace", "An expected trace in Roll mode: the voltage falls at the press of the button, then rises along a curve as C1 charges, with the level one time constant after the release marked. Drawn, not captured.") }}

| What | Worked out from the parts |
| --- | --- |
| Time constant | {{ c.tau }} |
| Time to reach half the battery's voltage, {{ c.half }} | {{ c.half_time }} |
| Reading after one time constant | {{ c.one_tau_voltage }} |
| Current at the start of charging | {{ c.start_current }} |
| Reading with the button pressed | {{ c.pressed_voltage }} |

The meter draws a little current itself. The manufacturer's manual does not give its input resistance, so the reading
may end a little lower than the table, and it may arrive a little sooner.

### When it goes wrong

Whatever you change, take the battery off first, empty C1, and check for 0 V, as in
{{ ref("bench/safe", "Stay safe while you build") }}. Holding the button for at least {{ c.drain_wait }} empties C1. Connect the
battery last again.

- **The reading does not climb, and stays near {{ c.pressed_voltage }}.** The path through R2 to the ground row is closed with
  the button released. Disconnect the battery, and check that C1 reads close to 0 V. Take out the jumper wire between SW1 and
  the ground row, and check the button as in step 2 of "Build it". If it beeps while released, the two pins are not
  diagonally opposite, or the button's contacts are stuck: choose two that are, or take another button. Turning the button
  does not help. If it beeps only while you press, a wire or a leg is in the wrong row: in one of the two rows that stay empty,
  or R2's leg in the ground row or in the jumper wire's row. Put that right, and put the jumper wire back.
- **The reading stays at 0 V.** No current reaches C1, or C1 is bridged: the capacitor row and the ground row are joined
  somewhere, or C1 has a short inside. Or the meter's leads are not on C1's two rows. Disconnect the battery, and check the
  battery, both of R1's rows, both of C1's, and the rows that the meter's leads are clipped on.
- **The reading does not fall when you press the button.** The path through R2 and SW1 is open, so the button cannot empty C1.
  Disconnect the battery. Push the extra {{ c.drain_r }} resistor into the capacitor row and the ground row, leave it there for at
  least {{ c.drain_wait }}, check that C1 reads close to 0 V, and take the resistor out again. Then check both legs of R2 and the
  jumper wire from SW1 to the ground row, and check the button as in step 2 of "Build it".
- **The reading starts near the battery's voltage.** C1 was not emptied. Press and hold the button for about a second,
  then release it to start the count. If the reading then jumps back at once instead of climbing, C1 is not in the circuit:
  one of its legs is not in its row, or both are in the same one.
- **The level on the oscilloscope is lower than the table.** The probe may be on X1, where it draws more current through R1 than
  on X10{% if board.probe is defined and board.probe.input_resistance is defined %}: the leaflet gives its input as {{ board.probe.input_resistance }}, X1 first{% endif %}. Set the probe to X10 and the channel to match.
- **The reading is negative.** Two faults look alike here: the meter's two leads are the wrong way round, or the battery's two
  wires are, and then C1 is the wrong way round for the battery as well. So disconnect the battery at once, before you look.
  The black lead, from COM, belongs on the ground row, and the red lead, from VΩHz, on the capacitor row. The battery's red
  wire belongs in the plus row, and its black wire in the ground row. If it was the battery, hold the button for at least
  {{ c.drain_wait }}, check that C1 reads close to 0 V, and put another capacitor from the pack in C1's place: a reverse voltage
  changes an electrolytic capacitor and lowers its capacitance (Nichicon, Technical Notes CAT.8101H, page 15).
- **The reading is positive, but stops far below the battery's voltage.** C1 may be the wrong way round: it then passes current,
  and most of the battery's voltage is across R1. Disconnect the battery at once, empty C1 as above, check that it reads close
  to 0 V, and look for the stripe: that leg belongs in the ground row. If it was in the capacitor row, use another capacitor,
  as above. If C1 is the right way round, measure the battery by itself: it may be flat.
- **The reading takes much longer than the table.** R1, between the plus row and the capacitor row, may be the wrong resistor.
  Disconnect the battery, and hold the button for at least {{ c.drain_wait }} to empty C1. If the oscilloscope is showing, press
  {{ key("MODE") }} for the meter. With both leads lifted, select DC volts, check the
  three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}, touch the black lead to the ground row and then the red
  lead to the capacitor row, and check that C1 reads close to 0 V.
  Lift the leads, take R1 out of the circuit, and read it on its own, as in {{ ref("dmm-first/resistor", "Measure a resistor") }}.
  Compare it with the parts list. Then lift the leads, put the right resistor in with the battery still disconnected, check the
  wiring against the drawing, connect the battery last, and time the charge again.

::: {.callout .try}
Put a smaller resistor in **R1**'s place: the {{ c.try_r }} one from the resistor pack. Work out the new time constant first, and
predict whether the reading reaches {{ c.half }}, half the battery's voltage, sooner or later.

1. Disconnect the battery, and hold the button for at least {{ c.drain_wait }}, which puts R2 across C1 and empties it.
2. If the probe is still on the circuit, take it and its ground clip off. If the oscilloscope is showing, press
   {{ key("MODE") }} for the meter. With both leads lifted, select DC volts, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Clip the black lead on the ground row first, then the red lead on
   the capacitor row, and check that the reading is close to 0 V.
3. Take R1 out, and push the new resistor into the same two rows. Check the wiring against the drawing, and connect the
   battery last.
4. When the reading is steady, press the button for about a second, release it, and time the climb to {{ c.half }}. It should
   take about {{ c.try_half_time }}, where the first R1 took {{ c.half_time }}.

The new R1 also changes the reading while you hold the button. R1 and R2 then divide the battery's voltage, and C1 keeps
R2's share: {{ c.try_pressed }} now, {{ c.pressed_voltage }} before. With an R1 of {{ c.r2 }}, as small as R2, the share would be
{{ c.equal_pressed }}, and the climb would start at the level you want to time. That is why R1 has to stay much larger than R2
here.

To put the first R1 back, do steps 1 to 3 again with it.
:::

**Read more.** {{ book("slow-rc") }}.
