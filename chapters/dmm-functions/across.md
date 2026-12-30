{#! sources: circuits/circuits.yml (led); tools/circuits.py (led_facts: battery, resistor, resistor_drop, forward, current); this manual: dmm-functions/dc-voltage (the three checks and the USB cable before the leads touch), dmm-first/battery, dmm-first/resistor, practice/led, safety/limits, safety/usb-not-isolated; zoyi:voltage (ZT-706S manual, PDF p32); wiki:Multimeter; book: The Art of Electronics, third edition, the section of the led circuit (read for the citation; nothing is copied) !#}
{#! open: The voltage across one part: no figure yet. The drawing of the LED circuit with the two leads across R1 and the loop closed by the jumper wire is our own (circuits.yml led-across, tools/circuits.py draw_led_across); the practice drawing shows the loop opened for the current measurement. Every reading in the text is worked out from the practice data, none was read on an instrument: the LED's forward drop is a typical figure. The meter's input resistance on DC volts is in none of the manufacturer's pages, so the text gives none. !#}
{% set c = circuits["led"].facts %}
A voltage is measured between two points, so the leads do not have to go across a supply. They can go across **one part** of a circuit that is running: the two ends of one resistor, and also of one diode or one transistor ({{ ref("dmm-functions/across-semiconductors", "The voltage across a diode or a transistor") }}). The reading is the voltage between those two ends. No wire is opened and no part comes out. That is an **in-circuit** measurement.

::: {.callout .jargon}
The **voltage across** a part is the difference in voltage between its two ends. It can be there with no current through the part: a charged capacitor has one, and so has the open switch of a circuit whose battery is connected. Where a current goes with it, as in a resistor, it is also called the part's **voltage drop**.
:::

### One resistor

A resistor passes a current in proportion to the voltage across it. Divide the voltage in volts by the resistance in ohms and you have the current in amperes. So the drop across a resistor of known value gives the current through it, with the circuit left whole. {{ ref("dmm-functions/current", "Current") }} measures the same thing the other way, by opening the circuit and putting the meter in the loop.

**You need:** the {{ board.label }} with its two leads, and a running circuit with a resistor of known value. The example is {{ ref("practice/led", "An LED and its resistor") }}: a {{ c.battery }} battery, a {{ c.resistor }} resistor, R1, and a red LED.

{{ circuit("led-across", "The LED circuit of An LED and its resistor, with the multimeter's two leads across R1. The jumper wire closes the gap that the current measurement leaves, so the LED lights. The red lead is on the end of R1 toward the battery and the black lead on the end toward the LED.") }}

1. Build the circuit as in {{ ref("practice/led", "Build it") }}, with one change: put a jumper wire from the resistor row to the anode row, where those steps leave a gap for the meter, and connect the battery last. The LED lights. {{ ref("bench/breadboard", "Rows have names here") }} says what a row is and how it gets its name.
2. With both leads lifted, select DC volts and check its three signs, as in {{ ref("dmm-functions/dc-voltage", "How to measure") }}, steps 2 to 4: they check the jacks and take the USB cable out as well.
3. Touch the black lead to the resistor row, the end of R1 that leads to the LED, and then the red lead to the plus row, its end toward the battery's red wire.
4. Read the number. Lift the red lead first, then the black one.

The reading should be near {{ c.resistor_drop }}: the battery's {{ c.battery }} less the LED's forward drop of {{ c.forward }}. Divide it by the resistor's value:

$$\frac{ {{ c.resistor_drop | tex }} }{ {{ c.resistor | tex }} } = {{ c.current | tex }}$$

That is the current round the whole loop. {{ ref("practice/led", "Measure the current") }} measures it with the meter in the loop. Expect the two to be close, not equal: a meter in the loop takes a little of the battery's voltage for itself, so the current it reads is a little smaller than the one that flows without it. The resistor's value and each reading add small errors of their own. We worked these numbers out from the parts, with a typical figure for the LED, and have not read them on an instrument.

A minus sign means the red lead is on the lower end: swap the leads ({{ ref("dmm-functions/dc-voltage", "Polarity") }}). The meter takes a little current to make its reading, which does not matter with ordinary resistors. The manufacturer does not give the input resistance of the voltage function, so with resistors of a megohm or more, take the same reading a second way before you trust it.

### An open part and a shorted part

The parts in one loop share the source's voltage, and the same current passes through all of them. A fault shows as a drop in the wrong place.

- **A part that should conduct and does not.** It is open. No current flows round the loop, so the other parts read 0 V, and the whole voltage stands across the open part. In the LED circuit the meter across a broken R1 closes the loop through the LED with its own tiny current, and an LED keeps most of its drop even then: about {{ c.forward_low }} by the kit's typical figure. So a broken R1 reads about {{ c.open_reading }}, close to the healthy {{ c.resistor_drop }}, and that reading does not show the fault. The LED is dark and has 0 V across it, but a shorted LED looks just the same. What differs is R1's reading: with a shorted LED it is the whole {{ c.battery }}. To be sure, disconnect the battery, lift one end of R1 out of the board and measure its resistance ({{ ref("dmm-first/resistor", "Measure a resistor") }}): {{ says("OL") }}, with both tips firmly on its leads, says that R1 is broken; {{ c.resistor }} says that it is good, and the fault is in the LED or in a contact.
- **A shorted part.** None of the voltage stands across it, and the rest take more. A shorted LED reads 0 V, and R1 takes the whole {{ c.battery }}.
- **0 V across a part is not always a short.** It can also mean that no current passes at all, because the source is dead or the loop is broken somewhere else. Read the source first.

### The check: the drops add up

Go round the loop and read each part in turn. The drops add up to the source's voltage: R1's {{ c.resistor_drop }} and the LED's {{ c.forward }} make {{ c.battery }}, which the battery reads across its own two wires. If your sum differs from the source by more than the three allowances added together, check the set-up first: a probe was not on clean metal, or you left a part out. Each allowance is the accuracy figure for the range that reading was taken on, from {{ ref("reference/specifications", "Specifications") }}, which gives a percentage of the reading and a count of display steps. Read again before you decide that a part is faulty.

### Before the leads touch, and the limit

Measure only voltages that {{ ref("safety/limits", "What the inputs can take") }} allows. The meter's two leads may go across any one part within those limits. An oscilloscope probe's ground clip may not: it is joined to every other ground clip and goes on the circuit's one common point only ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}). Take every probe off the circuit while you do this, and leave the USB cable out.

**Read more.** {{ book("led") }}.
