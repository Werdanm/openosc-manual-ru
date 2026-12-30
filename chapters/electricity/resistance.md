{#! sources: physics: Ohm's law, the voltage across a resistor is the current through it times its resistance (V = I × R), and the heat in it is voltage times current; Kirchhoff's voltage law (named only); this manual: dmm-first/resistor, dmm-functions/resistance, dmm-first/continuity, dmm-functions/current, dmm-tools/relative, practice/divider, safety/usb-not-isolated, safety/limits, reference/specifications, bench/breadboard (rows and their names; the clip leads), faults/board-parts (what the readings in ohms say); board:inside.fuses.a_jack.resistance_seen, board:inside.fuses.ma_jack.resistance_seen (each read once, with a second meter); course/examples.yml (ohm-loop, ohm-loop-10k); figures ohm-loop, ohm-line !#}
{% set ohm = ex("ohm-loop") %}
{% set ohm10 = ex("ohm-loop-10k") %}
**Resistance** is how hard a path makes it for current to flow. Its unit is the **ohm**, written Ω. A wire has a little,
a resistor is a part made to have a chosen amount ({{ ref("parts/resistor", "The resistor") }}), and air has so much that no
current flows.

### Ohm's law

{{ figure("ohm-loop", "A battery, a resistor and the multimeter in one loop, drawn first as the parts and then as a drawing, with the names of the breadboard rows in grey.") }}

In the figure a battery drives current through a resistor, and the meter in the loop reads it. For a resistor, the voltage
across it is the current through it times its resistance:

$$V = IR$$

The same law reads

$$I = \frac{V}{R} \quad\text{and}\quad R = \frac{V}{I}$$

With {{ ohm.volts }} across {{ ohm.ohms }} the current is {{ ohm.current }}. Ten times the resistance, {{ ohm10.ohms }},
gives a tenth of the current, {{ ohm10.current }}. The next figure draws both: each line is straight, because twice the
current takes twice the voltage, and the steeper line is the larger resistance.

{{ figure("ohm-line", "The voltage across a resistor of each value against the current through it, computed from V = I × R. The steeper line is the larger resistance.") }}

The resistor turns voltage times current into heat: {{ ohm.power }} here, {{ ohm10.power }} with the larger one.

### Continuity

Continuity asks one question: is there a path? The meter beeps when the resistance between its tips is below a threshold
the manufacturer does not give. A beep means a low resistance, in an intact wire or a short. Silence and
{{ says("OL") }} mean a break ({{ ref("dmm-first/continuity", "Find a broken wire") }},
{{ ref("electricity/short-open", "A short circuit and an open circuit") }}).

### Why the meter needs the power off

To read a resistance the meter sends a small current of its own through the part, reads the voltage that makes, and
divides: $R = \frac{V}{I}$, done for you. Any other source in the circuit adds a current and a voltage of its own, and the answer
is wrong. The manufacturer forbids applying voltage in the resistance, continuity and diode functions, so the supplies
come off first ({{ ref("bench/safe", "Stay safe while you build") }}).

### The voltage across one part

Put the meter's two leads on the two ends of one part, with the circuit running and nothing taken out of it. The meter
reads the voltage across that part alone. It tells you:

- **Across a resistor of known value, the current through it,** with no wire opened: the reading divided by the
  resistance. Close to {{ ohm.volts }} across {{ ohm.ohms }} means about {{ ohm.current }}.
- **Across a part that should conduct and does not,** the whole voltage of the source, because no current passes
  ({{ ref("electricity/short-open", "A short circuit and an open circuit") }}). The whole voltage does not prove that a part is
  open: a sound resistor with nothing but wires beside it in the loop has the whole voltage too, as in the steps below.
- **Across a shorted part,** none. A sound part with no current through it shows none either.
- **Around a loop,** the voltages across the parts add up to the source's voltage. That is Kirchhoff's second law, and
  "Working a circuit out" teaches it. It is also a check on your readings.

It stops where the meter's own input draws a current that is no longer small beside the circuit's, which happens in
circuits of very large resistances. The manufacturer gives no input resistance for the volts functions, so we give no
figure ({{ ref("practice/divider", "A voltage divider") }} meets it). And an oscilloscope's ground clip may not go where a
meter lead may: both probes' clips and the generator's ground are joined, and through USB to a computer
({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }},
{{ ref("safety/limits", "What the inputs can take") }}).

### Measure it

You need the test leads, a 9 V battery, a resistor of {{ ohm.ohms }}, a short jumper wire, a breadboard
({{ ref("bench/kit", "What to buy") }}), and two clip leads with two more jumper wires, to hold the meter's tips
({{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }}). The names of the three rows are in the
first figure of this section.

1. Read the resistor alone, out of any circuit: select resistance as in
   {{ ref("dmm-first/resistor", "Measure a resistor") }} (the zigzag symbol, a kΩ unit, the hint {{ says("COM+V") }}). It
   should be within a hundredth of its marking. Write it down, and lift both leads.
2. Build the loop of the figure with the jumper wire where the meter will go. Push the resistor in with one leg in one row,
   the plus row, and the other in a second row, the resistor row. Put the jumper wire from the resistor row to a third row,
   the ground row. Connect the battery last: its red wire to the plus row and its black wire to the ground row.
3. Take the voltage across the resistor. With both leads lifted, select DC volts, black lead in COM, red lead in VΩHz,
   and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Touch the black lead to the resistor
   row first, then the red lead to the plus row. Write the reading down, and work out $I = \frac{V}{R}$ with the ohms
   reading of step 1. Lift both leads. Then read across the jumper wire, the black lead on the ground row first and the red
   lead on the resistor row: close to 0 V. Lift both leads.
4. Disconnect the battery and check for 0 V as in {{ ref("bench/safe", "Stay safe while you build") }}. Lift both leads, and
   take the jumper wire out. Move the red lead to mA, select current as in {{ ref("dmm-functions/current", "Current") }}, and
   check {{ says("DC") }}, {{ says("mA") }} and {{ says("COM+mA") }}. With the battery still off, clip the black lead on
   the ground row first, then the red lead on the resistor row: the current then goes in at the red lead, and the reading has
   no minus sign. Connect the battery, read, and disconnect it. Take both leads off their rows, and put the red lead back in
   VΩHz. Only then select DC volts, and check that the plus row reads close to 0 V against the ground row.
5. Work out

   $$R = \frac{V}{I}$$

   from the voltage of step 3 and the current of step 4.

**Check.** The R of step 5 comes close to the ohms reading of step 1, and the milliamps of step 4 to the current of step 3.
Each reading carries the meter's own error ({{ ref("reference/specifications", "Reading an accuracy figure") }}). There is one
more difference, and the errors may hide it. The voltage was read with the jumper wire in the loop and the current with the
meter there, and the meter has a small resistance of its own. So the current of step 4 is a little smaller than that of
step 3, and the R of step 5 is larger than the resistor by about the meter's resistance: beside {{ ohm.ohms }}, each ohm of
it counts for a thousandth.

::: {.callout .try}
Predict first: with the {{ ohm10.ohms }} resistor the current should be {{ ohm10.current }}. With the battery still off, change
the resistor and put the jumper wire back between the resistor row and the ground row. Connect the battery, take the voltage
across the resistor as in step 3, work out the current, and disconnect the battery.
:::

### In the instrument

The leads add a resistance of their own, which matters for a small one: touch the tips together on resistance, press
{{ key("REL") }}, and it is taken away ({{ ref("dmm-tools/relative", "Relative measurement") }}). {% if board.inside is defined %}{% set m = board.inside.measured %}The current jacks put a fuse into the loop. On the one instrument where we read them, with a second meter, the 10A fuse showed {{ board.inside.fuses.a_jack.resistance_seen }} and the mA jack's fuse {{ board.inside.fuses.ma_jack.resistance_seen }}. These were seen once, and they are not a specification.

A small resistance is read beside the leads' own. With the cell out, a second meter read {{ m.ma_fuse_to_com_ohms }} between the upper clip of the fuse at the right edge and the COM jack's tab; its leads read {{ m.leads_shorted_ohms }} touched together. That is about an ohm more: something of about an ohm lies between those two points, and we have not found what. Between two other pairs of points it read {{ m.a_tab_to_fuse_clip_ohms }}, close to the leads' own reading, and {{ m.wire_end_to_com_tab_ohms }}, which is more than the leads' own. The points of each pair are joined. How much of the second reading is the path, and how much is the contact of two tips held by hand, one reading does not tell. Each was read once.{% endif +%}

**Read more.** {{ book() }}.
