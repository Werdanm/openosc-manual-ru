{#! sources: circuits/circuits.yml (led); tools/circuits.py (led_facts); datasheet:Vishay Semiconductors, TLHG540 series, High Efficiency LED, document 83012, Rev. 2.6, 09-Sep-2022 (p2: absolute maximum reverse voltage; ds-tlhg540 vr_max; the kit's LED names no maker); book: The Art of Electronics (book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; nothing is copied); this manual: safety/limits, safety/current-jacks, dmm-first/which-jack, dmm-first/battery, dmm-functions/current, dmm-functions/dc-voltage, dmm-functions/continuity-diode, dmm-tools/hold, bench/breadboard, bench/supply, bench/safe !#}
{% set c = circuits["led"].facts %}
{% set d = ex("ds-tlhg540") %}
{% set oh = ex("ohm-loop") %}
A light-emitting diode lights when current passes through it in one direction only, and it needs a resistor in
series to limit that current. This circuit measures the current itself. The multimeter goes into the loop, where
it is part of the wire, so the current passes through it.

**What it teaches.** That current is measured in series, by putting the meter into the wire; why a diode needs a
resistor in series; and how the current in a loop follows from the battery's voltage and the resistor.

{{ circuit("led", "An LED and its resistor, in one loop with the battery. The gap in the loop is where the multimeter goes, so that the current passes through it.") }}

### What you need

{{ bom("led") }}

You also need the multimeter and its two test leads, and two clip leads from {{ ref("bench/kit", "What to buy") }}. {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows how the tips are held. The LED has a flat side on its rim. The flat side is the
cathode, which goes toward the battery's negative side. A shorter leg on that side marks it too; {{ ref("semiconductors/led", "The light-emitting diode") }} draws the flat side and the two leads.

### Build it

How a breadboard joins its holes, and what we call a row, is in {{ ref("bench/breadboard#rows", "Rows have names here") }}.

1. Push **R1** into the breadboard, with one leg in one row, the plus row, and the other in a second row, the resistor row.
2. Push the LED in with its anode, the leg away from the flat side, in a third row, the anode row. Its cathode, on the flat side, goes into
   a fourth row, the cathode row. If in doubt, test the LED now with the diode test, while it is alone in its two rows, as in
   {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}. Before you select the diode test, the battery
   must be disconnected and, on a circuit that has been powered, the points checked with DC volts, as in {{ ref("bench/safe", "Stay safe while you build") }}.
3. Leave the resistor row and the anode row apart for now. This gap is where the meter goes. While it is open, no current can flow.
4. With the battery disconnected, put its red wire into the plus row and its black wire into the cathode row. Leave it
   disconnected: it is connected in the next part, after the meter's leads.

::: {.callout .safety}
A reversed LED can be damaged: the battery's {{ oh.volts }} is above the reverse limit of {{ d.vr_max }}, {{ d.vr_max_condition }} ({{ d.document }}, page {{ d.vr_max_page }}), one maker's figure: the kit's LED names no maker, and another's may differ. Check the LED's direction before you connect the battery; a reversed LED does not light.
:::

### Measure the current

The current is measured in series, so the circuit has to be open where the meter goes: here, between the resistor row and the anode row. Read
{{ ref("safety/current-jacks", "Measuring current, step by step") }} before you start.

1. Choose the jack before you plug anything in. Work out the current the loop would carry at the battery's nominal {{ oh.volts }}, if the LED were shorted and only the resistor limited it: about {{ oh.current }}. The LED's expected current is lower, {{ c.current }}. The mA jack's marking is {{ board.markings.ma_jack }}, so the mA jack is the right one. What each jack takes is in {{ ref("safety/limits", "What the inputs can take") }}.
2. The battery is still disconnected. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With both leads lifted, plug the black lead into COM and the red lead into the mA jack, as in
   {{ ref("dmm-first/which-jack", "Which jack, which function") }}. Press {{ key("F3") }} for current, then
   {{ key("F4") }} for the mA jack, as in {{ ref("dmm-functions/current", "Current") }}. The top left shows
   {{ says("DC") }}, the unit is {{ says("mA") }}, and the hint reads {{ says("COM+mA") }}.
3. Clip the black lead on the anode row, then the red lead on the resistor row. The meter now bridges the gap. No current
   flows yet, because the battery is still disconnected.
4. Connect the battery last, as in {{ ref("bench/supply", "Power for a circuit") }}. The current now runs through the meter: the LED lights, and the reading shows the current.
5. The current should be {{ c.current }}. If the reading keeps changing, press {{ key("HOLD") }} to freeze it, as in
   {{ ref("dmm-tools/hold", "The four HOLD modes") }}, and press {{ key("HOLD") }} again to release it before the next step.
6. Disconnect the battery again, take the test leads off the two rows, and move the red lead back to the VΩHz jack, as in
   {{ ref("safety/current-jacks", "Measuring current, step by step") }}. Do this every time.

### What the numbers mean

The current is the battery's voltage, less the LED's forward drop, divided by the resistance of R1. The parts give:

| What | Worked out from the parts |
| --- | --- |
| Current through the LED and the resistor | {{ c.current }} |
| Voltage across the LED, its forward drop | {{ c.forward }} |

The forward drop is a typical figure for this kind of LED, not a measured one. It depends on the LED and on the
current through it. A lower drop gives a higher current, so your reading will differ from the figure above.

To measure the drop, close the gap with a jumper wire, so that the loop is whole again, and read the voltage across the LED.
Step 6 above has left the battery disconnected and the red lead in VΩHz.

1. With both leads lifted, set DC volts as in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}: the top left reads {{ says("DC") }}, the unit is {{ says("V") }}, and the hint reads
   {{ says("COM+V") }}. Touch the black lead to the cathode row, then the red lead to the plus row: the reading must be close to 0 V, as in
   {{ ref("bench/safe", "Stay safe while you build") }}. Lift both leads.
2. Push a jumper wire in, from the resistor row to the anode row.
3. Clip the black lead on the cathode row, then the red lead on the anode row.
4. Connect the battery last. The LED lights, and the reading is its forward drop. Compare it with {{ c.forward }} in the
   table above: at this current it should be close to that figure. If the LED is lit and the reading is far from it, see first that the
   black lead is on the cathode row and the red lead on the anode row. If they are, the LED is probably of another kind.
5. Disconnect the battery. Then take both leads and the jumper wire off.

The diode test is a second way to look at the LED. It sends a small current of its own through the part and reads the voltage that
this current leaves across it. While a battery drives the same points, the voltage there is no longer the work of that small current, and the reading means nothing you can use.
The manufacturer also strictly prohibits applying a voltage in this function. So take the battery off before you test anything with it, and use it on the LED alone, with the points checked as in
{{ ref("bench/safe", "Stay safe while you build") }}. For the test, see
{{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}.

### When it goes wrong

Each of these begins in the same way. Disconnect the battery, and look which jack the red lead is in and which rows the two test leads are on.
Then take both test leads off the circuit, and if the red lead is in the mA or the 10A jack, move it back to the VΩHz jack. Only then select DC volts and check for 0 V, as in {{ ref("bench/safe", "Stay safe while you build") }}. In a current jack, that lead is a
short between the two points it touches. When the fault is put right, take out any jumper wire that still joins the resistor row to the
anode row, and start again at step 2 of "Measure the current".

- **The LED stays dark.** Check the LED's direction: the flat side goes to the cathode row, toward the battery's negative side. One
  that was the wrong way round may be damaged: if it stays dark after you have turned it, try another.
  Check the gap too: the test leads belong on the resistor row and the anode row. Then look for a loose leg, and measure the battery by itself.
  The loop is also open, or as good as open, when the red lead was in the VΩHz jack instead of the mA jack, or when the fuse behind the mA jack has blown.
- **The reading is zero, or the screen shows no current.** If the LED was lit, a current flowed and the
  meter did not count it: the function did not match the jack the red lead was in, or a wire still joins the resistor row to the
  anode row beside the meter. The hint at the top of the screen names the jacks that the selected function needs, as in {{ ref("dmm-first/which-jack", "Which jack, which function") }}. If the LED was dark too,
  the loop is open somewhere, as in the point above.
- **The current jack stops giving a reading.** Its fuse may have blown: read
  {{ ref("safety/current-jacks#fuse", "If a fuse has blown") }}.
- **The battery is shorted through the meter.** A red lead in the mA jack across the battery is a short through the
  fuse. Disconnect the battery at once.
- **The current is much larger than you expect.** The current is not limited by **R1** as it should be. The plus row and the resistor row may be one and the same run of holes, with both legs of **R1** in it. The red lead
  may have been on the plus row instead of the resistor row. Or a resistor of a much lower value may be in the place of **R1**. When the current goes round the resistor, almost nothing limits it,
  and the LED and the fuse are at risk. Disconnect the battery at once. After the check for 0 V, take **R1** out and measure it, as in {{ ref("dmm-first/resistor", "Measure a resistor") }}. If it reads close to {{ c.resistor }}, put it back with its legs in two different rows, the plus row and the resistor row. If it does not, put the right resistor there.

::: {.callout .try}
Disconnect the battery, and check that the red lead is in the VΩHz jack. With both leads lifted, select DC volts (the top left reads {{ says("DC") }}, the unit {{ says("V") }}, the hint {{ says("COM+V") }}) and check that the plus row reads close to 0 V against the cathode row, as in {{ ref("bench/safe", "Stay safe while you build") }}. Then replace **R1** with a larger resistor from the resistor pack in the shopping list, and leave the battery disconnected. A
smaller one would let more current through the LED. Before you measure, work out the new current: the battery's voltage less the LED's forward
drop, divided by the new resistance. Then go through all six steps of "Measure the current" above: step 4 connects the battery, and step 6 disconnects it
again and puts the red lead back in the VΩHz jack.
:::

**Read more.** {{ book("led") }}.
