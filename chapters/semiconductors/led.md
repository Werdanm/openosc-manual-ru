{#! sources: physics: a diode lets current pass in its forward direction only, and in a light-emitting diode the current gives light at the junction, its colour set by the material (the general behaviour of a diode; no published figure copied); datasheet:Vishay Semiconductors, "TLHR540., TLHY540., TLHG540., High Efficiency LED, Ø 5 mm Tinted Diffused Package", document 83012, Rev. 2.6, 09-Sep-2022, p2 (red and yellow: forward voltage, absolute maximum ratings) and p3 (green), printed through ex("ds-tlhg540") from course/datasheets.yml; ex("ohm-loop") (the 9 V battery and the 1 kΩ resistor of the loop); circuits/parts.yml (led-red: the kit's 5 mm red LED, its typical forward voltage at a few milliamperes and at a few microamperes); circuits/circuits.yml (led) through tools/circuits.py (led_facts: the current in the loop from the battery, the resistor and the forward voltage); boards/zt706s.yml (the display's light: not identified); this manual: practice/led (the loop, its rows, the current and the drop), bench/kit (the clip leads), bench/safe, dmm-functions/continuity-diode (the diode test and its forward reading), safety/current-jacks !#}
{% set c = circuits["led"].facts %}
{% set x = ex("ohm-loop") %}
{% set r = ex("led-red") %}
{% set v = ex("ds-tlhg540") %}
A light-emitting diode is a diode that gives light when current passes through it in its forward direction. The kit's LED is a red one, and {{ ref("practice/led", "An LED and its resistor") }} builds it into a loop with a resistor to measure the current.

### What it does

An LED gives light when current flows from its anode to its cathode. Joined the other way round it gives none, because almost no current passes. It needs a resistor in series to limit the current, because a small rise in its voltage gives a large rise in current.

### What it looks like

The kit's LED, "{{ r.name }}" in the parts list, is a round package with a domed top. Its two leads differ in length, and the rim of the package has a flat side. {{ figure("led-pair", "A round LED with its longer leg and flat side, beside its symbol. Drawn, not to scale.") }}

On an LED the longer lead is usually the anode, and the flat side of the rim usually marks the cathode. Check the part, because the marks vary, as {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }} says. If the legs have been cut, the diode test tells the two leads apart.

### Its symbol

The symbol is the diode symbol: a triangle with a bar across its point. The triangle points from the anode to the cathode, so current flows in the way the triangle points. Two short arrows leave the symbol to show that it gives light.

### How it is specified, and what may replace it

A replacement LED must be the same colour. Its forward current rating must be no lower than the current the loop passes. Its forward voltage must be known, because the resistor in the loop is worked out from it: the current is the battery's voltage less the forward voltage, divided by the resistor. The brightness, the lens and the size of the package may differ.

The maker's figures for three colours are these, from {{ v.document }}:

| Colour | Forward voltage | Under | Page |
| --- | --- | --- | --- |
| Red | {{ v.vf_red }} | {{ v.vf_red_condition }} | {{ v.vf_red_page }} |
| Yellow | {{ v.vf_yellow }} | {{ v.vf_yellow_condition }} | {{ v.vf_yellow_page }} |
| Green | {{ v.vf_green }} | {{ v.vf_green_condition }} | {{ v.vf_green_page }} |

The sheet's limit on forward current is {{ v.if_max }} ({{ v.if_max_condition }}, page {{ v.if_max_page }}), and its limit on reverse voltage is {{ v.vr_max }} ({{ v.vr_max_condition }}, page {{ v.vr_max_page }}). Above either, the maker promises nothing, and the part may be damaged.

The kit's LED is a generic red one, from the LED assortment in {{ ref("bench/kit", "What to buy") }}. That list gives no figures for it, so we work with typical ones: at a few milliamperes its forward voltage is {{ r.forward }}, and at a few microamperes {{ r.forward_low }}. In the loop of {{ ref("practice/led", "An LED and its resistor") }}, with the battery's {{ x.volts }} and the {{ x.ohms }} resistor, the current is {{ c.current }}. Another colour has its own forward voltage: the table above gives a range.

### How it fails, and how the instrument shows it

On the diode test, a good LED gives a number one way and OL the other. OL both ways: check the contacts first, then suspect the part, since a poor contact also gives OL. A number both ways: it does not match a working diode. An LED put into a circuit the wrong way round does not light and looks like an open one, so check its direction before you blame the part. The wrong way round can also ruin it. Almost no current passes then, so the resistor takes almost no voltage, and nearly the whole {{ x.volts }} of the battery is across the LED in reverse: more than the {{ v.vr_max }} at which the sheet above sets its limit. So find the direction with the diode test before the battery goes on. If an LED has been in the wrong way round, disconnect the battery, take the LED out, and test it both ways round before you use it again.

### Where it sits in the instrument

The light of the instrument's display is its own backlight. We have not identified the part that makes it.

### Measure it

You need the kit's LED, the breadboard, three jumper wires, the two clip leads from the kit ({{ ref("bench/kit", "What to buy") }}), as {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} explains, the meter, and, from step 5 on, the resistor and the battery of {{ ref("practice/led", "An LED and its resistor") }}. The LED stays in the same place for every step.

Set up first. Put the LED in the breadboard as {{ ref("practice/led", "An LED and its resistor") }} does: its anode, the longer leg, in one row, the anode row, and its cathode, the flat side, in a second row, the cathode row. Push one jumper wire into the anode row and one into the cathode row, so that each has a free end. Leave the battery and the resistor out for now.

1. Lift both leads. Plug the black lead into COM and the red lead into VΩHz. Select the diode test, as in {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}, and check the three things: the diode symbol at the top left, the unit, and the hint, which reads {{ says("COM+V") }}.
2. Clip the black lead on the cathode row first. Then clip the red lead on the anode row. Check that neither clip touches the other. Read the forward voltage. Lift both clips.
3. Reverse the leads: clip the black lead on the anode row first, then the red lead on the cathode row. Read the display. It should show {{ says("OL") }}. Lift both clips.
4. Check: a number one way and OL the other is a working LED. If the number came in step 3 and not in step 2, the LED is the wrong way round: turn it, and take both readings again before you go on. This number is the forward voltage at the meter's own small test current, which no source gives; it need not equal the loop's figure. Step 6 gives the loop's figure.
5. Build the rest of the loop of {{ ref("practice/led", "An LED and its resistor") }} around the LED, without moving it. Push the resistor in with one leg in a third row, the plus row, and the other in a fourth row, the resistor row. Join the resistor row to the anode row with the third jumper wire. The battery stays off. Select DC volts, and check the three things, as in {{ ref("dmm-first/battery#check", "Measure a battery") }}.
6. Clip the black lead on the cathode row first, then the red lead on the anode row. Connect the battery last, its red wire to the plus row and its black wire to the cathode row: the LED lights. Read the voltage across the lit LED. Disconnect the battery, and lift both clips only then. Before you take a part or a wire out, check as {{ ref("bench/safe", "Stay safe while you build") }} says.
7. Check: the reading is close to {{ c.forward }}, the kit's typical figure at a few milliamperes. It is the second way to the same part.

**Read more.** {{ book() }}.
