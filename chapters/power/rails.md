{#! sources: physics: a source with its own resistance gives less voltage at its terminals as the current it supplies grows, the loss being that current times the resistance (analysis/source); physics: a USB supply is nominally 5 V; circuits/parts.yml (bt-9v: the 9 V battery; d-led: the red LED's forward voltage, typical at a few milliamperes); course/examples.yml (ohm-loop, ohm-loop-10k, heat-1k, led-5v); circuits/sketches/pin_pullup (its header: some power banks switch themselves off at a small load); boards/zt706s.yml inside.cell (rest_v_seen, one reading, with its state); course/datasheets.yml uno_r3_usb and nano_usb (the resettable fuse on both boards, as bench/supply gives it); this manual: analysis/source, dmm-first/battery, dmm-first/continuity, dmm-functions/dc-voltage, bench/kit, bench/supply, safety/usb-not-isolated, bench/safe !#}
{% set oh = ex("ohm-loop") %}
{% set lo = ex("ohm-loop-10k") %}
{% set h = ex("heat-1k") %}
{% set r5 = ex("led-5v") %}
{% if board.inside is defined %}{% set cell = board.inside.cell %}{% endif %}
A **rail** is a point held at one voltage, with every part that needs that voltage joined to it. On a breadboard it is one of the long runs of joined holes along the edge, and the battery's red wire goes to it. A rail stays steady only while its source can keep it steady. A source with its own resistance gives less voltage at its terminals as the current it supplies grows. The loss is that current times that resistance, as {{ ref("analysis/source", "A source and its load") }} works out.

A logic level, a reference voltage and the reading of a converter each depend on the rail they are fed from. If the rail moves, each of them moves with it. A rail made from the optional adjustable module is loaded with the kit's resistors in {{ ref("power/rail-module", "A rail from the module, under load") }}.

{{ figure("rail-load", "A source with its own resistance drawn in series, and a load from the rail to the ground row. The meter reads the rail's voltage across the load: the red lead on the plus row, which is the rail here, and the black lead on the ground row.") }}

### Measure it: the battery under a load

You need the test leads, the kit's 9 V battery, two resistors from the kit of {{ oh.ohms }} and {{ lo.ohms }}, two clip leads from {{ ref("bench/kit", "What to buy") }}, and the breadboard. {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows how the tips are held.

The battery's load in this part is at most {{ oh.current }}, through the {{ oh.ohms }} resistor. That resistor takes {{ oh.power }} as heat, under its rating of {{ h.rating }}.

1. With the battery off, choose two rows that are not joined to each other: the plus row and the ground row. Push a short jumper wire into each for the clip leads.
2. With both leads lifted, select DC volts, and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Then clip the black lead on the ground row and the red lead on the plus row. The reading should be close to 0 V.
3. Connect the battery last: its red wire to the plus row and its black wire to the ground row. Read the voltage, with no load. Write it down.
4. Disconnect the battery. The meter stays on the two rows: check that it reads close to 0 V, as {{ ref("bench/safe", "Stay safe while you build") }} says. Push the {{ oh.ohms }} resistor in, one leg in the plus row and one in the ground row, and connect the battery last again. Read the voltage with the load. Write it down, and disconnect the battery.
5. Check for 0 V again. Take the {{ oh.ohms }} resistor out, push the {{ lo.ohms }} resistor in at the same place, connect the battery last, and read again. Write it down, and disconnect the battery.

**Check.** The loaded reading is below the unloaded one, by the drop the battery's own resistance gives at the load's current. Divide each drop by its current: the two answers are the battery's resistance. Where a drop is above the meter's last digit, the two answers should agree within the meter's accuracy. The {{ lo.ohms }} load draws {{ lo.current }}, a tenth of the {{ oh.current }} of the other.

### Measure it: the USB bank's 5 V

A small computer board, fed from a USB power bank, has a 5 V pin. The power bank's output is nominally 5 V. Between the bank and the pin are the cable and the board's own parts, and their resistance is not printed by any source we have, so we read the pin.

You need the board, the bank with its cable, two jumper wires, a red LED, a resistor of {{ r5.ohms }} and the test leads. Unplug the instrument's USB cable first: the instrument's USB is not isolated ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).

1. With the bank's cable out of the board, run a jumper wire from the board's 5V to one breadboard row, the 5V row, and another from its GND to a second row, the GND row.
2. With both leads lifted, select DC volts and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Plug the bank's cable in last. Touch the black lead to the GND row first, then the red lead to the 5V row, and read. Write it down. Lift both leads, and unplug the bank's cable.
3. Check that the 5V row now reads close to 0 V, as {{ ref("bench/safe", "Stay safe while you build") }} says. Put the {{ r5.ohms }} resistor from the 5V row to a third row, the anode row. Put the red LED from the anode row to the GND row: its longer leg in the anode row, its flat side toward the GND row. It should take about {{ r5.current }}, worked from 5 V less the LED's typical forward voltage, over the resistor ({{ ref("semiconductors/led", "The light-emitting diode") }}).
4. Check every leg against step 3, then plug the bank's cable in last. The LED lights. Touch the black lead to the GND row first, then the red lead to the 5V row, and then to the anode row. Write both readings down. Lift both leads, and unplug the bank's cable.

If the LED does not light, goes out, or the 5V row reads 0 V, unplug the bank's cable before anything else. There are two opposite reasons, so find out which one it is before you change the load:

- **Too much current.** A leg or a wire in the wrong row can join the 5V row to the GND row. The bank, or the fuse on the board ({{ ref("bench/supply", "Power for a circuit") }}), then cuts the current off. Look for this first. With the cable out, check every leg against step 3. Then take both jumper wires off the board and test between the 5V row and the GND row, as in {{ ref("dmm-first/continuity", "Find a broken wire") }}: it must not beep. An LED the wrong way round stays dark too, but the 5V row then keeps its voltage.
- **Too little current.** Many power banks switch themselves off at a small load, some time after they are plugged in. That is a general property of such banks, and we have not measured the one you use. The LED only adds to the load, so such a bank switches off without the LED too. Take the LED and its resistor out, plug the cable in, and watch the 5V row for a few minutes. If it falls to 0 V again with nothing but the board on the bank, use another bank for this measurement.

**Check.** The 5V row reads a little lower with the LED than without it. The 5V row's reading less the anode row's is the voltage across the resistor, and that over {{ r5.ohms }} is the current the LED really takes. Divide the drop of the 5V row by this current. The answer is the resistance that the whole supply shows at the pin. It is not the resistance of the cable alone: the cable, the board's own parts and any change in the bank's own output are all in it, and readings at the pin cannot tell them apart. With another load the answer can be another one, because a converter, or a diode on the board, does not behave like a resistor.

### How it fails, and how the instrument shows it

- **A flat battery** reads low, and its voltage falls further under a load, because its own resistance has risen. The check above shows it: the drop divided by the current grows.
- **A power bank that has switched off** leaves the 5V row at 0 V, whether the current was too small or too large. The list above tells the two apart.
- **A short across a rail** leaves only the source's own resistance to limit the current. The rail reads far below its voltage, or close to 0 V, and the wires and the battery heat quickly. Take the battery off first, and find the short before the battery is connected again.

### Where it sits in the instrument

{% if board.inside is defined %}
The instrument runs from its own cell, printed {{ cell.marking }}. We read {{ cell.rest_v_seen }} across it once: {{ cell.rest_v_seen_state }}. We have not measured the rails inside the instrument.
{% else %}
We have not examined the inside of the ZT-703S.
{% endif +%}

**Read more.** {{ book() }}.
