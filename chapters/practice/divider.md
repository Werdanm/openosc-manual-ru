{#! sources: circuits/circuits.yml (divider); tools/circuits.py (divider_facts); course/examples.yml (tol-10k: the kit's resistors' tolerance); book: The Art of Electronics (book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; nothing is copied); this manual: dmm-first/battery, dmm-first/resistor, dmm-first/which-jack, dmm-functions/dc-voltage, dmm-functions/resistance, dmm-functions/millivolts, dmm-tools/ranges, dmm-tools/relative, safety/current-jacks, bench/breadboard, bench/supply, bench/safe; zoyi:resistance (ZT-703S manual, PDF p30) !#}
{% set c = circuits["divider"].facts %}
{% set t = ex("tol-10k") %}
Two resistors in a row across a battery share its voltage between them. The point where they meet sits at a
fraction of the battery's voltage, and that fraction depends only on the two resistors. Many circuits that need
a steady voltage smaller than the battery's start from a divider like this one.

**What it teaches.** How a battery's voltage is split between two resistors, why the split sags when something
is connected to the middle point, and how to measure a voltage in the millivolt range.

{{ circuit("divider", "A voltage divider. Two resistors share the battery's voltage. The multimeter reads the point between them, across the lower resistor.") }}

### What you need

{{ bom("divider") }}

You also need the multimeter and its two test leads, and two clip leads from {{ ref("bench/kit", "What to buy") }}. {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows how the tips are held.

### Measure the resistors first

Measure each resistor on its own, before you build anything, with only that one in the breadboard. Resistance is measured
with the power off: the battery must not be connected, and no current may flow through the resistor.

1. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. Plug the black lead into COM and the red lead into VΩHz, as in {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
   Then select resistance as in {{ ref("dmm-functions/resistance", "Resistance") }}: the top left shows the resistor symbol,
   the unit is Ω, kΩ or MΩ, and the hint reads {{ says("COM+V") }}.
2. If you want the leads' own resistance taken out of the readings, do it now, before the first one: hold the two tips together, wait until the
   reading is steady, and press {{ key("REL") }}, as in {{ ref("dmm-tools/relative", "Relative measurement") }}. Beside resistors as
   large as these the leads' share is too small to matter. Selecting another function clears it.
3. Push **R1** into the breadboard, with its two legs in two different rows. Clip the black lead on one of the two rows and the red lead on the other, so that both hands are free, and read the value, as in
   {{ ref("dmm-first/resistor", "Measure a resistor") }}. A resistor from these packs is within {{ t.tolerance }} of its
   printed value, so the reading should agree closely with the parts list.
4. Take **R1** out, push **R2** into the same two rows, and read it. If both were in these rows at once, the meter would read
   the two together, about {{ c.thevenin }}, and neither one by itself.
5. Take **R2** out, and do the same for the resistor in the row "for the variations" of the parts list. Then take it out too, and
   take both leads off.

### Build it

How a breadboard joins its holes, and what we call a row, is in {{ ref("bench/breadboard#rows", "Rows have names here") }}.

1. Push **R1** into the breadboard, with one leg in one row, the plus row, and the other leg in a second row, the middle
   row.
2. Push **R2** in with one leg in the middle row, so that the two resistors share that row. Its other leg goes into a third
   row, the ground row.
3. With the battery disconnected, put its red wire into the plus row and its black wire into the ground row. Leave it
   disconnected: it is connected in the next part, once the meter is ready.

### Measure it

1. With both leads lifted, set the multimeter to DC volts, as in {{ ref("dmm-first/battery#check", "Measure a battery") }} and
   {{ ref("dmm-functions/dc-voltage", "DC voltage") }}: the top left reads {{ says("DC") }}, the
   unit is {{ says("V") }}, and the hint reads {{ says("COM+V") }}. If not, move the red lead to the V jack and press {{ key("F1") }}
   until all three are right. The meter chooses its range
   by itself, as in {{ ref("dmm-tools/ranges", "Auto and manual range") }}.
2. Clip the black lead on the ground row. It stays there. Keep the red lead in your hand, with its tip in the air.
3. Connect the battery last, as in {{ ref("bench/supply", "Power for a circuit") }}.
4. Touch the red lead to the plus row, on the bare leg of **R1**. This is the battery's own voltage. A battery is rarely exactly its
   rated voltage, and the output below moves in proportion to it, so use the reading you take here.
5. Touch the red lead to the middle row. The two resistors are equal, so the reading should be about half of what you read
   in step 4. With the battery at exactly its rated voltage, it is {{ c.out }}. Yours will be close to that figure, not the
   same. Lift the red lead.

Worked out from the parts, the current through the two resistors is {{ c.current }}. From the middle row, the
rest of the circuit looks like one resistor of {{ c.thevenin }}. We work this current out rather than measure it: measuring it means opening the divider to put the meter in the wire, and the circuit does not need the reading.

### Measure a millivolt

The same circuit gives a much smaller voltage when the top resistor is much larger. Use the resistor in the
row "for the variations" of the parts list in place of **R1**.

1. Disconnect the battery. The meter is still on DC volts, and its black lead is still on the ground row. Touch the red lead to the plus row,
   and then to the middle row: both must read close to 0 V, as in {{ ref("bench/safe", "Stay safe while you build") }}. Lift the
   red lead.
2. Take **R1** out, and push the variations resistor in where it was: one leg in the plus row, the other in the middle row.
3. With the red lead still in the air, select the millivolt function, as in {{ ref("dmm-functions/millivolts", "Millivolts") }}: the top left reads {{ says("DC") }}, the
   unit is {{ says("mV") }}, and the hint reads {{ says("COM+V") }}.
4. Connect the battery last, as in {{ ref("bench/supply", "Power for a circuit") }}.
5. Touch the red lead to the middle row, and to no other: the plus row is far above what the millivolt function can show.
   The reading should be {{ c.mv_out }}. If the screen shows {{ says("OL") }}, lift the red lead and disconnect the battery: **R1** may still be
   in its old place, or a leg of **R2** may be loose.

The reading may be lower than that. The meter is connected across the lower resistor, and its own input resistance
may pull the reading down. The manufacturer's manual does not give that resistance for the volts functions, so this
section cannot say by how much. If the reading is far below the figure, rule out the other causes first: a battery that reads
low on DC volts, and then, with the battery disconnected, a loose leg or a wrong resistor in one of the two places. If none of
them is the cause, the meter may be loading the divider. The lower resistor is the one it loads.

### When it goes wrong

- **The middle row reads the battery's whole voltage.** The red lead is on the plus row, the plus row and the middle row are
  one and the same run of holes, or **R2** makes no contact. When **R2** is open no current flows, and **R1** takes no share of the voltage. Disconnect the
  battery first, as in {{ ref("bench/safe", "Stay safe while you build") }}, then check each leg against the drawing.
- **The reading has a minus sign.** The meter's two leads, or the battery's two wires, are the wrong way round. Disconnect the
  battery first, as in {{ ref("bench/safe", "Stay safe while you build") }}, then turn round the pair that is wrong.
- **There is no reading, or the reading is wrong.** Disconnect the battery first. Then look at the red lead's jack, before that lead touches
  anything again. A red lead left in a current jack is a low-resistance path between the points it touches,
  not only a wrong reading. Move it to VΩHz, and only then select DC volts and check for 0 V, as in {{ ref("bench/safe", "Stay safe while you build") }}.
  If it touched the plus row from a current jack, that jack's fuse may have blown: see {{ ref("safety/current-jacks#fuse", "If a fuse has blown") }}.
  If the lead was in the right jack, look for a loose leg of **R1** or a loose battery wire, and measure the battery by itself.
- **A resistor reads differently with the battery on.** The battery is still connected. Disconnect it, lift both leads, check with DC
  volts that the points read close to 0 V, take the resistor out, and measure it by itself. See
  {{ ref("bench/safe", "Stay safe while you build") }}.
- **The meter's range keeps changing.** The meter chooses its range by itself. {{ ref("dmm-tools/ranges", "Auto and manual range") }}
  explains when that matters.

::: {.callout .try}
Predict before you measure. Lift the red lead and disconnect the battery. Then select DC volts (the top left reads {{ says("DC") }}, the unit
is {{ says("V") }}, and the hint reads {{ says("COM+V") }}), as in {{ ref("dmm-first/battery#check", "Measure a battery") }}, and check that the plus row and the middle row
read close to 0 V. Take both resistors out.
Put **R1** back on top, between the plus row and the middle row, and the resistor from the variations row in
place of **R2**, between the middle row and the ground row, so that the top resistor is the small one. Will the reading on the middle row rise or fall? Work out the answer
from the two resistors. Then connect the battery last, and touch the red lead to the middle row. The answer is far above what the millivolt function
can show, so this reading belongs on DC volts. Disconnect the battery when you have it.
:::

**Read more.** {{ book("divider") }}.
