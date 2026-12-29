{#! sources: physics: a comparator's output is high or low as one input is above or below the other, and positive feedback from the output to the reference input gives two switching levels, one rising and one falling; datasheet:Texas Instruments, LM358 and family, SLOS068AB, revised October 2024 (p3: pins; p5: the recommended common-mode voltage, V− to V+ − 2 V over 0 to 70 °C; p10: at 5 V, the positive rail at most 1.5 V below V+ with a load of 2 kΩ or more, and the least current the output takes when it is held at 200 mV; p23: the typical sinking curve, Figure 5-47, read at 5 V; ds-lm358); datasheet:onsemi, MC78L00A Series, MC78L00A/D, Rev. 21, July 2025 (p2: the standard application's input and output capacitors, cin and co; p3: the 5 V output over the whole temperature range, and 4.75 V to 5.25 V over it, the lower limit used for the low-rail levels; ds-mc78l05a); circuits/parts.yml (u-opamp; u-reg, the 78L05; the potentiometer; the resistors; c-330n and c-100n); course/examples.yml (comparator-levels and comparator-levels-low, worked out from these values); this manual: switching/opamp, practice/relaxation, chips/inputs-outputs, power/regulator, dmm-functions/dc-voltage, dmm-first/battery, practice/building, bench/safe, bench/kit, bench/breadboard !#}
{% set c = ex("comparator-levels") %}
{% set cl = ex("comparator-levels-low") %}
{% set d = ex("ds-lm358") %}
{% set r = ex("ds-mc78l05a") %}
A comparator compares two voltages and says which is higher. Its output is high when the input on one side is above the input on the other, and low when it is below. Noise near the level makes such a switch chatter, so the usual cure is hysteresis: positive feedback from the output to the reference input, which gives two levels, one rising and one falling. {{ ref("switching/opamp", "Feedback") }} gives the op-amp's own gain, and {{ ref("practice/relaxation", "An oscillator from one op-amp") }} uses one op-amp as a comparator in this way.

**What it teaches.** That a comparator switches at a level, that noise near the level makes it chatter, and that hysteresis gives two levels with a gap between them.

### What you need

You need the multimeter and its two test leads, a clip lead ({{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }}, from {{ ref("bench/kit", "What to buy") }}), the kit's 9 V battery, the LM358, the kit's 78L05 regulator, the potentiometer, four resistors of {{ c.r_top }} (the series resistor, the divider's top and its two bottom resistors), one of {{ c.r_fb }} for the feedback, a 330 nF and a 100 nF ceramic capacitor for the regulator, jumper wires and the breadboard.

### The supply: 5 V from the 78L05

The 78L05 takes the 9 V battery at its input, which is inside its sheet's {{ r.vi_range }}, and gives 5 V at its output ({{ ref("power/regulator", "The linear regulator") }} explains the part). Its sheet gives the output as {{ r.vo_all }} over the whole temperature range. The sheet's standard application puts {{ r.cin }} at the input, which it needs if the regulator is an appreciable distance from the supply filter, and {{ r.co }} at the output, which is not needed for stability and improves the transient response. We fit both, as the regulator section draws them. We run the comparator from that 5 V, because the LM358's sheet prints the limits of its output for 5 V, and the levels below are worked from those limits.

### The inputs and the output

The LM358 has two op-amps; we use the first. Its pins are {{ d.pins }}. Pin 8 goes to the 5 V rail and pin 4 to the ground rail.

The LM358's recommended common-mode input range is {{ d.vcm_rec }} ({{ d.vcm_rec_condition }}, page {{ d.vcm_rec_page }}). At 5 V that is 0 V to {{ c.vcm_hi }}, so both inputs must stay inside it.

The potentiometer's wiper goes to pin 2, the negative input, and its top leg goes to the 5 V rail through a series resistor of {{ c.r_top }}. The wiper's span is therefore {{ c.span_lo }} to {{ c.span_hi }}, inside the range above. The reference goes to pin 3, the positive input: a divider from the 5 V rail: one resistor of {{ c.r_top }} on top, and below it two of the same in parallel. That gives {{ c.ref }}. The feedback resistor of {{ c.r_fb }} goes from pin 1, the output, to the divider's junction.

The second op-amp is not used. A floating input reads whatever the stray fields around it set, so tie it off as {{ ref("practice/relaxation", "An oscillator from one op-amp") }} does at its step 6: join pin 7 to pin 6, and join pin 5 to pin 3, which sits at {{ c.ref }}. {{ ref("chips/inputs-outputs", "An input must be held") }} gives the reason.

{{ figure("comparator-levels", "The output against the wiper's voltage as the knob turns: two switching levels with a gap between them, and the output high below the lower level. The high output lies somewhere in the upper grey band, the low one in the lower. Worked, not measured.") }}

### Build it

Count the LM358's leads as {{ ref("chips/pins", "How the leads of a chip are counted") }} says: with its notch at the end away from you, lead 1 is to the left of the notch.

1. With the battery off, push the 78L05 in with its three legs in three free rows. With its flat face towards you and its legs down they are, from the left, {{ r.pins }} (page {{ r.pins_page }} of its sheet). The row of its input is the +9 V row. Join the row of its output to one of the long rails at the board's edge, the 5 V rail, and the row of its ground leg to another, the ground rail. The ground takes more legs and wires here than one row has holes.
2. Push the 330 nF capacitor from the +9 V row to the ground rail, and the 100 nF capacitor from the 5 V rail to the ground rail.
3. Push the LM358 in across the gap, its notch away from you, so that no two leads share a row. Join pin 8 to the 5 V rail, and pin 4 to the ground rail.
4. Push the potentiometer in with its three legs in three free rows. Join the row of one end leg to the ground rail. Push the series resistor from the row of the other end leg to the 5 V rail. Join the row of the wiper, the middle leg, to pin 2.
5. Push one {{ c.r_top }} resistor from the 5 V rail to a free row, the reference row, and two of the same from the reference row to the ground rail. The reference row is the divider's junction. Join it to pin 3 with a wire: the row of pin 3 itself has too few free holes for all that meets there.
6. Push the feedback resistor from the row of pin 1 to the reference row.
7. Tie off the second op-amp: join pin 7 to pin 6, and pin 5 to pin 3.
8. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With both leads lifted, select DC volts, and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Clip the black lead on the ground rail. It stays there, and the red lead stays in your hand.
9. Check every wire against these steps, and the 78L05's three legs against the drawing in {{ ref("power/regulator", "The linear regulator") }}. Connect the battery last: its red wire to the +9 V row, and its black wire to the ground rail.

### Measure it: the supply and the reference

Where a step says touch, hold the red lead's tip on a bare leg in that row or rail, one at a time, and keep it off the legs beside it.

1. Touch the red lead to the 5 V rail, and write the reading down. It should be close to {{ c.supply }}, within the regulator's sheet figure.
2. Touch the red lead to the reference row. This is the reference. Without the feedback resistor it would be close to {{ c.ref }}, worked out from the resistors. With the feedback resistor in place, it sits at one of the two levels below, which depend on the output.

### Measure it: the switch

3. Hold the red lead on the row of pin 1, the output, and turn the knob with the other hand to the end where the reading is high. The wiper is now at its lowest.
4. Turn the knob slowly towards the other end. The output is high while the wiper is below the reference, and it drops to near 0 V as the wiper passes the rising level, {{ c.vh }}.
5. Turn it back. The output rises again as the wiper falls past the falling level, {{ c.vl }}. The gap between the two is {{ c.gap }}.

**Check.** The output high is {{ d.vout_high_max }}, so it reads no lower than the supply you read in step 1 less that drop (LM358, page {{ d.vout_high_max_page }}, {{ d.vout_high_max_condition }}). Our load is the feedback resistor of {{ c.r_fb }} with the divider behind it. That is lighter than the sheet's 2 kΩ, and a lighter load gives a high output at least as high, so the printed figure still bounds it.

The output low is close to 0 V, but not at it. While the output is low, the feedback resistor sends a current of about {{ c.sink }} into it, and the LM358 cannot pull its output all the way down against that current. Expect {{ d.sink_curve }} (page {{ d.sink_curve_page }}, {{ d.sink_curve_condition }}). How much current the output takes near 0 V differs from part to part: {{ d.sink_low }} (page {{ d.sink_low_page }}, {{ d.sink_low_condition }}). Worked with the least of these, the output low is {{ c.low_most }} at most, and the falling level above has that in it.

### Hysteresis

The feedback resistor makes the level depend on the output. While the output is high, the reference is raised slightly, and while it is low, lowered. The wiper must go past the raised level to switch the output low, and back past the lowered level to switch it high.

One meter cannot read the output and the wiper at the same time, so read them in turn. The black lead stays on its clip.

6. Hold the red lead on the row of pin 1, and turn the knob slowly, from the end where the output is high, until the output drops low. Stop there.
7. Leave the knob alone. Touch the red lead to the row of pin 2, and read the wiper. This is the rising level, about {{ c.vh }}.
8. Hold the red lead on the row of pin 1 again, and turn the knob slowly back until the output rises high. Stop there.
9. Touch the red lead to the row of pin 2, and read the wiper again. This is the falling level, about {{ c.vl }}. The difference between the two readings is the gap, {{ c.gap }}. The levels are worked for {{ c.supply }}. At the lower limit of the regulator's output, {{ cl.supply }}, the rising level is {{ cl.vh }} and the falling level is {{ cl.vl }}, from the same resistors. A lower supply lowers both, so use your reading from step 1.

### Noise near the level

Disconnect the battery first, as {{ ref("bench/safe", "Stay safe while you build") }} says, and take the feedback resistor out. Connect the battery last. Hold the red lead on the row of pin 1, and turn the knob to the place where the output just changes. Then touch the insulation of the wiper's jumper wire with a finger. Noise comes in through the body's capacitance all the same, and the output should chatter between high and low: the reading jumps about, or stands somewhere between the two, because the meter averages. Disconnect the battery as before, put the feedback resistor back, and connect the battery last. Find the place where the output just changes, and touch the same wire again: the output should stay steady, because the wiper must move through the whole gap, {{ c.gap }}, before the output switches back.

### How it fails, and how the instrument shows it

Before you move a part or a wire, disconnect the battery, as {{ ref("bench/safe", "Stay safe while you build") }} says.

- **A comparator with no feedback** chatters near its level, as above.
- **An output that stays high or low** whatever the knob does: read pin 2 while you turn the knob, and pin 3. If pin 2 does not move, look at the potentiometer, its wires and the series resistor. If both read as above, check that the wiper is on pin 2 and the reference on pin 3, the right way round.
- **A 5 V rail that is not near 5 V:** read the +9 V row first, because a flat battery shows the same. If that is right, check the 78L05's three legs ({{ r.pins }}) against its drawing, and look for something that joins it to the ground rail, before the comparator is blamed.

We have not measured a comparator inside either instrument, so the levels above come from this circuit alone.

**Read more.** {{ book() }}.
