{#! sources: physics: the current in a loop is the voltage of its source divided by the resistance of the whole loop (Ohm's law), and the heat in a path is the voltage across it times the current through it; this manual: dmm-first/continuity, dmm-first/battery, bench/breadboard (the clip leads), parts/switch (which pins of the button are joined inside, and its test; Omron's sheet is cited there), reference/specifications, safety/usb-not-isolated, safety/current-jacks, safety/battery, opening/before, opening/cell; board:inside.fuses.a_jack.resistance_seen (once, with a second meter), board:inside.cell; course/examples.yml (ohm-loop, short-1ohm); figure short-open !#}
{% set ohm = ex("ohm-loop") %}
{% set sh = ex("short-1ohm") %}
A **short circuit** is a path with almost no resistance, where current flows that should not, most often from one end
of a source straight to the other. An **open circuit** is the opposite: a break, so that no current flows at all.

### Current needs a loop

Current is a flow of charge. It runs round a loop: out of one end of a source, through the parts, and back into the
other end. Break the loop anywhere and the flow stops everywhere. Each part has a resistance, how hard it makes the path
for the current ({{ ref("electricity/resistance", "Resistance and Ohm's law") }}), and the current is the source's
voltage divided by the resistance of the whole loop.

{{ figure("short-open", "A 9 V battery, a resistor and a push button in one loop. The multimeter's two leads are across the button.") }}

Pressing the button in the figure closes the loop. The battery pushes {{ ohm.volts }} through {{ ohm.ohms }}, the current
is {{ ohm.current }}, and the resistor turns {{ ohm.power }} into heat.

### A short circuit

Now imagine the resistor gone, so that the button joins the battery's two ends. Only the button's contacts and the wires
are left, and their resistance is small. If the battery kept its full voltage, a path of {{ sh.ohms }} would carry
{{ sh.current }} and turn {{ sh.power }} into heat. It does not keep it. The current is held back by the resistance that
is left: the wires, and the source's own **inner resistance**, the resistance inside it, which the current passes through
whatever you connect. So the current is less, but the heat goes where the resistance is, and part of it
is made inside the battery. A cell is built to deliver current, so its inner resistance is small
({{ ref("parts/cell", "Cells and batteries") }}), and a short through one is hard on it. A wire can glow, and a battery
can swell, leak or catch fire. We worked these figures out; nobody should measure them. A short needs no wire across a
battery: a solder bridge, a loose strand or a probe's ground clip on the wrong point will do
({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).

::: {.callout .safety}
A lithium cell holds much energy in a small can and can pass a very large current. A metal tool slipping across its two
ends heats the tool, the cell and the board together. Do not join a cell's ends to see
what happens: the figures above show it. When you must work near one, take it out first, lever with plastic, and put it
down where nothing metal can touch both ends{% if board.inside is defined %} ({{ ref("opening/before", "Before you open it") }}){% endif %}.
:::

### An open circuit

An open circuit is a wire parted inside its insulation, a contact that no longer touches, a switch that is off, a fuse
that has blown. No current flows, and the voltage across a resistor is its current times its resistance, which is zero.
So the battery's whole voltage appears across the break instead. A part that shows no voltage is not necessarily dead:
it may have no current through it.

### How the instrument shows each

- **Continuity** ({{ ref("dmm-first/continuity", "Find a broken wire") }}): a beep means a resistance below the meter's
  threshold, as in an intact wire or a short. Silence and {{ says("OL") }} mean a break.
- **Resistance**, power off and the part out of its circuit: near zero for a short, {{ says("OL") }} for an open circuit.
- **DC volts:** close to 0 V across a short; the source's voltage across an open circuit. Neither reading proves the fault
  by itself. A sound part that no current passes through reads 0 V as well, and a sound resistor with only wires beside it
  in the loop has the source's whole voltage. The measurement below shows both.

### Measure it

You need the test leads, a 9 V battery, a resistor of {{ ohm.ohms }}, a push button, a breadboard
({{ ref("bench/kit", "What to buy") }}), and two clip leads with two jumper wires, which hold the meter's tips while you
press the button ({{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }}).

1. Push the button into the breadboard across the centre gap, two pins on each side of it, so that each of its four pins
   has a row of its own. Use two pins at opposite corners: the row of the one is the button row, the row of the other is
   the ground row. In Omron's own buttons of this size the two pins that face each other across its body are joined inside,
   and two at opposite corners never are, whichever way round the button stands
   ({{ ref("parts/switch", "Switches and push buttons") }}, where "Measure it" finds the joined pins of yours). Push the
   resistor in with one leg in the button row and the other in a row that nothing else uses, the plus row. Connect the
   battery last: its red wire to the plus row and its black wire to the ground row. The figure shows the loop and the names
   of the rows.
2. Read the battery first. With both leads lifted, select DC volts, plug the black lead into COM and the red lead into
   VΩHz, and check three things as in {{ ref("dmm-first/battery#check", "Measure a battery") }}: the top left reads
   {{ says("DC") }}, the unit is {{ says("V") }}, the hint reads {{ says("COM+V") }}. Touch the black lead to the
   ground row first, then the red lead to the plus row. Write the reading down, and lift both leads.
3. Now the voltage across the button. Disconnect the battery, and check that the plus row reads close to 0 V against the
   ground row. Clip the black lead on the ground row first, then the red lead on the button row. Connect the battery, and
   read the voltage with the button released, then pressed and held.
4. Now the voltage across the resistor. Disconnect the battery: the reading falls to close to 0 V. Move the black lead to the
   button row and the red lead to the plus row. Connect the battery, and read with the button released, then pressed and
   held. Disconnect the battery.

| Button | Across the button | Across the resistor |
| --- | --- | --- |
| Released (loop open) | close to the battery's voltage | close to 0 V |
| Pressed (loop closed) | close to 0 V | close to the battery's voltage |

**Check.** In each state the two readings add up to the battery's reading from step 2, to within the meter's accuracy
({{ ref("reference/specifications", "Reading an accuracy figure") }}). With the button pressed the sum may be a little lower:
the battery then gives a current, and its own inner resistance takes a little of its voltage.

If the button reads close to 0 V when it is released, look at the resistor's reading. If the resistor has the battery's
voltage all the time, the button row and the ground row are joined. They may be on two pins that are joined inside the
button. The cure is to move a wire, not to turn the button: with the battery off, move the battery's black wire to the row of
the pin at the opposite corner from the pin in the button row. That is the ground row now. If it is there already, look
whether the button stands across the gap: with all four pins on one side of it, the breadboard's own rows can join them. If
that is right too, the button's contacts may be stuck, and you take another button. If the resistor reads close to 0 V all
the time as well, no current comes round the loop at all: with the battery off, look for a leg or a wire that is not in its
row, then check the battery as in step 2.

::: {.callout .try}
Leave the battery off and check that the loop reads close to 0 V, as in
{{ ref("bench/safe", "Stay safe while you build") }}. Take both leads off their rows, select continuity and check the speaker
symbol, {{ says("Ω") }} and {{ says("COM+V") }}; touch the tips together and hear the beep. Then clip the black lead on the
ground row and the red lead on the button row: released, {{ says("OL") }} and no beep; pressed, a beep.
:::

### In the instrument

- **The fuses and the current jacks.** A fuse is a thin link made to melt in a short: an open circuit made on
  purpose ({{ ref("parts/fuse", "The fuse") }}). The current function puts the meter into
  the wire, so its path has very little resistance ({{ ref("safety/current-jacks", "The current jacks") }}).{% if board.inside is defined %}
  On the one instrument where we read it (once, with a second meter) the 10A fuse showed {{ board.inside.fuses.a_jack.resistance_seen }}.{% endif %} Leads in a current jack held across a
  source make a short through the fuse.
- **The cell.** {% if board.inside is defined %}Ours is printed {{ board.inside.cell.marking }}. Whether it or the board
  protects against a short, we have not established. {% endif %}{{ ref("safety/battery", "Battery and charging") }} says what to do with a cell that has swollen or got hot.

**Read more.** {{ book() }}.
