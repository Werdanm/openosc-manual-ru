{#! sources: physics: a diode conducts one way and blocks the other; the reversed voltage falls across the blocking part; two blocking parts in series share a reversed voltage by their leakage, which the sheets give for the 1N5817 and not for the LED; datasheet:onsemi, Axial Lead Rectifiers, Schottky Barrier Rectifiers, 1N5817, 1N5818, 1N5819, 1N5817/D, Rev. 11, August 2021 (p2: maximum forward voltage at 0.1 A; maximum reverse current at the rated voltage, 25 °C; repetitive peak reverse voltage); datasheet:Vishay Semiconductors, TLHG540 series, document 83012, Rev. 2.6, 09-Sep-2022 (p2: absolute maximum reverse voltage; ds-tlhg540 vr_max; one maker's figure, the kit's LED names no maker); course/examples.yml (ohm-loop: the 9 V battery and a 1 kΩ resistor; ds-1n5817; ds-tlhg540); circuits/parts.yml (bt-9v; d-schottky); boards/zt706s.yml inside.fuses (the instrument's two fuses, as printed); this manual: dmm-first/battery, bench/safe, bench/supply (what connecting the battery means), parts/fuse, opening/fuse-choice (the fuse is taught there, not here), semiconductors/diode-kinds (the suppressor diode), electricity/resistance ("The voltage across one part"), analysis/kirchhoff !#}
{% set oh = ex("ohm-loop") %}
{% set s = ex("ds-1n5817") %}
{% set d = ex("ds-tlhg540") %}
{% if board.inside is defined %}{% set f = board.inside.fuses %}{% endif %}
A protection part makes a fault cost less than it would without it. This section covers two of them: a diode that stops a battery connected the wrong way round, and a resistor that limits the current. The fuse is taught in {{ ref("parts/fuse", "The fuse") }}{% if board.inside is defined %} and chosen for the instrument in {{ ref("opening/fuse-choice", "Choose a fuse") }}{% endif %}. This section does not teach its ratings again.

### Reverse polarity: a diode in series

Put a diode in series with the load, its anode toward the battery's plus. Forward, the diode conducts, and the load gets the battery's voltage less the diode's forward voltage. Reversed, the diode blocks, and the load sees almost nothing.

{{ figure("reverse-diode", "A battery, a 1N5817 and a resistor in series. On the left the diode's anode is toward the battery's plus, and it conducts. On the right the battery is turned round and the parts stay where they are: the diode blocks. The grey names are the rows of the steps below.") }}

The cost is the diode's forward voltage. For the kit's 1N5817 that voltage is {{ s.vf_01 }}, {{ s.vf_01_condition }} ({{ s.document }}, p. {{ s.vf_01_page }}). A diode's voltage falls as its current falls, so at the current in this section the drop is no more than that figure.

### Current limit by a resistor

A resistor bounds the current. A battery of {{ oh.volts }} across a resistor of {{ oh.ohms }} lets at most {{ oh.current }} through. The diode in the loop takes some of the battery's voltage, so the current is a little less.

### Measure it

You need the test leads, the kit's 1N5817 diode, the kit's {{ oh.ohms }} resistor, the 9 V battery, and the breadboard ({{ ref("bench/kit", "What to buy") }}).

Reversing the battery in a circuit with no diode sends current the wrong way through every part of it. Here the battery is reversed with the diode in the loop, which blocks the reversed current.

The first two steps have the battery the right way round, the last two turned round. The battery's wires change places only while the clip is off the block, or a cell is out of each holder.

1. With the battery off, push the diode in with its anode, the end without the band, in one row, the anode row, and its cathode, the band end, in a second row, the cathode row. Push the resistor in from the cathode row to a third row, the resistor row. Connect the battery last: its red wire to the anode row and its black wire to the resistor row.
2. With both leads lifted, select DC volts, and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. The circuit is running, so hold the tips in your hands, and touch the black lead first each time. For the battery, touch the black lead to the resistor row and the red lead to the anode row. For the resistor, leave the black lead there and touch the red lead to the cathode row. For the diode, touch the black lead to the cathode row and the red lead to the anode row. Write all three down, and lift both leads. Each is a voltage across one part, as {{ ref("electricity/resistance", "The voltage across one part") }} says.
3. Disconnect the battery, and check for 0 V as {{ ref("bench/safe", "Stay safe while you build") }} says. Now let its two wires change places: the red wire goes into the resistor row and the black wire into the anode row. The diode and the resistor stay where they are. Check the wiring against the right half of the figure, then connect the battery last.
4. Read the three voltages again. For the battery, touch the black lead to the anode row and the red lead to the resistor row. For the resistor, touch the black lead to the cathode row and the red lead to the resistor row. For the diode, touch the black lead to the anode row and the red lead to the cathode row. Write all three down, lift both leads, and disconnect the battery.

**Check.** In each direction the three readings add up round the loop: the battery's voltage is the diode's plus the resistor's ({{ ref("analysis/kirchhoff", "Kirchhoff's two laws") }}). Forward, the diode's voltage stays within the sheet's figure, {{ s.vf_01 }}, and the resistor takes the rest. Reversed, the diode takes close to the battery's voltage across it, and the resistor reads only the leakage, as bounded below.

The reversed reading of the resistor is bounded by the diode's leakage: the reverse current is {{ s.ir_25 }}, {{ s.ir_25_condition }} ({{ s.document }}, p. {{ s.ir_25_page }}). That is the sheet's bound at the rated voltage, and it holds at the battery's lower voltage too. Across the resistor, the reading is at most that current times {{ oh.ohms }}. The battery's {{ oh.volts }} is well under the diode's repetitive reverse voltage of {{ s.vrrm }}, so the diode is not stressed beyond that.

### Why an LED is not the load

A light-emitting diode is not used as the load here, because a reversed battery can take it past its limit. The red LED's sheet gives a reverse voltage limit of {{ d.vr_max }} ({{ d.vr_max_condition }}, {{ d.document }}, page {{ d.vr_max_page }}), and the battery's {{ oh.volts }} is above that, so a reversed battery across the LED can damage it first. That is one maker's figure; the kit's LED names no maker, and another's may differ. Two blocking parts in series share the reversed voltage by their leakage, and we hold no figure for the LED's leakage, so that sharing cannot be stated here. The load in this section is a resistor, which passes current the same way in both directions.

### What the readings show when a part is wrong

- **A shorted diode** passes current both ways. The reversed reading then shows the battery's voltage across the resistor, not close to 0 V, and the diode reads close to 0 V in both directions. Two legs of the diode in one row read the same.
- **An open diode** blocks both ways. The forward reading shows the whole battery voltage across the diode, and the resistor reads 0 V. A sound diode put in the wrong way round, or a leg that makes no contact in the anode or the cathode row, reads nearly the same. With the battery off, look at the band and push the legs in before you call the diode open.

Suppressor diodes, which clamp a short, large voltage spike, are described in {{ ref("semiconductors/diode-kinds", "Kinds of diode") }}.

### Where it sits in the instrument

{% if board.inside is defined %}
The instrument has two fuses, one on each current jack: the one traced to the 10 A jack is printed {{ f.a_jack.marking }}, and the one traced to the mA jack is printed {{ f.ma_jack.marking }}. {{ ref("parts/fuse", "The fuse") }} says what they are. We have not identified a diode in the instrument's supply path by its print.
{% else %}
We have not examined the inside of the ZT-703S.
{% endif +%}

**Read more.** {{ book() }}.
