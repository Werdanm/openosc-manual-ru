{#! sources: physics: a coil's voltage is L times the rate of change of its current, so cutting the current makes the coil's voltage rise until something carries the current on, and a coil's time constant is L over R; a diode across the coil holds a nearly steady voltage against the current, which therefore falls to nothing in a finite time, not later than the coil's own decay (the standard relations; no published figure is copied); datasheet:onsemi, "1N5817, 1N5818, 1N5819, 1.0 A Schottky Rectifier", publication 1N5817/D, Rev. 11, August 2021, p1 (maximum ratings, among them the reverse voltage of the 1N5817) and p2 (maximum instantaneous forward voltage of the 1N5817: 0.32 V at 0.1 A, 0.45 V at 1.0 A), printed through ex("ds-1n5817") from course/datasheets.yml; datasheet:onsemi, "MOSFET, Advanced Small-Signal 2N7000BU / 2N7000TA", 2N7000TA/D, July 2023, Rev. 1, p1 (absolute maximum: 60 V drain to source, 200 mA drain current; the order of the legs) and p2 (on-resistance: 5.0 Ω at most, 10 V on the gate, 0.5 A), printed through ex("ds-2n7000") from course/datasheets.yml; circuits/parts.yml (l-1m, the coil's typical resistance; r-1k; d-schottky; q-nfet; bt-9v); circuits/circuits.yml (timer-astable) through tools/circuits.py (astable_facts: the duty of the 555); boards/zt706s.yml (the relay's marking and place); this manual: practice/timer-astable and practice/transistor-switch (the loops), semiconductors/bipolar and semiconductors/fet (the switches on and off), parts/coil (the diode across a coil), practice/tank (the coil's resistance read first), dmm-tools/statistics (the average and its reset), dmm-first/battery, bench/safe, bench/breadboard (clip leads), scope-first/probe !#}
{% set x = ex("coil-switch") %}
{% set f = ex("ds-2n7000") %}
{% set dd = ex("ds-1n5817") %}
{% set t = circuits["timer-astable"].facts %}
A transistor driven hard on is almost a closed switch, and one that is off passes almost no current. The bipolar
and field-effect transistors do this ({{ ref("semiconductors/bipolar", "The bipolar transistor") }};
{{ ref("semiconductors/fet", "The field-effect transistor") }}). Here the load is a coil.

### Why a coil needs a diode

When a coil's current is cut, the coil's voltage rises until something carries the current on, and that voltage can
damage the part that cuts the current. A diode across the coil carries the current on, as {{ ref("parts/coil", "What it looks like") }} promised.

### The circuit

The coil is in series with the resistor {{ x.r_series }} from the supply, and its far end goes to the drain of the
2N7000. The source of the 2N7000 goes to the common point. The 1N5817 is across the coil, with its band towards the
supply. The 555 of {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }} drives the gate of the
2N7000 from its output. The oscilloscope's probe, at X10, is on the drain, and its ground clip is on the common point
(see {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}).

The resistor is there because the coil's own wire would not limit the current. With no resistor, the supply would
drive the coil's resistance of {{ x.coil_r }} alone: {{ x.no_resistor_current }}, against the 2N7000's drain-current limit
of {{ f.id_max }} (page {{ f.id_max_page }} of its sheet). The resistor sets the current at {{ x.on_current }}.

{{ figure("coil-switch", "The 555 drives the gate of a 2N7000 that switches a coil from the battery through a resistor. A diode is across the coil. The probe is on the drain. Drawn, not measured.") }}

### What the transistor and the diode do

While the 555's output is high, the 2N7000 is on, and the drain is close to the common point. The coil's current rises
to about {{ x.on_current }}, carried by the resistor. When the output goes low, the transistor is off, but the coil's
current does not stop at once. It goes on through the diode, so the drain is held at the supply plus the diode's drop
while the current dies away.

Two things bring the current down. The coil's own resistance alone would let it fall with the coil's time constant, its
inductance over its resistance: about {{ x.tau_off }} with the typical resistance of {{ x.coil_r }}. After five of those,
{{ x.five_tau_off }}, about {{ x.left_five }} of the current would be left. The diode's drop works against the current too, and ends it
sooner. If the drop stayed at the sheet's most all the way, the current would be gone after {{ x.fall_least }}. The real drop
is lower and shrinks with the current, so the end comes a little later than that. The drain does not leave its plateau at
one sharp moment: it sinks to the supply as the current fades, at some time between those two. The off time of the
555, {{ x.off_time }}, is longer than both, so we expect no current left at the next turn-on. The coil you measure may
differ (see the check below).

{{ figure("coil-switch-trace", "The drain's voltage over two periods of the 555. Expected, drawn from the numbers of the section, not measured: near zero while on, a short step a little above the supply at turn-off while the coil's current dies away, then the supply until the next turn-on. The step is drawn with the diode's drop at the sheet's most.") }}

### What the parts must stand

The series resistor is {{ x.r_series }}, a kit resistor rated at {{ x.heat_rating }}. Its heat, averaged over the 555's
duty of {{ t.duty }}, is {{ x.heat }}. The 2N7000 carries {{ x.on_current }}, against its drain-current limit of
{{ f.id_max }} (page {{ f.id_max_page }} of its sheet). The drain's voltage while on is the current times the on-resistance: at most
{{ x.drain_on }} with the sheet's figure. The sheet gives that figure at 10 V on the gate, and the 555's output is
lower than that, so the true figure is higher; we have not measured it. The diode's drop is {{ dd.vf_01 }}
({{ dd.vf_01_condition }}, page {{ dd.vf_01_page }} of its sheet); the coil's current is lower than that, so its drop is lower
too. With {{ x.volts }} from the battery, the plateau is therefore no higher than {{ x.clamp }}.

### Measure it

You need the 555 circuit of {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }}, the 2N7000, the 1N5817,
the kit's coil and a {{ x.r_series }} resistor, the battery, the meter with two clip leads, one probe and jumper wires.

1. With the battery off and the coil out of any circuit, measure the coil's resistance, as step 1 of
   {{ ref("practice/tank", "Build it") }} does for another circuit, and write it down. Divide {{ x.coil_l }} by it: that is your coil's own time constant.
2. With the battery off, build the 555 of its section, but clip no probe on yet and leave the battery off. Its output,
   pin 3, is free for step 4.
3. Push one leg of the {{ x.r_series }} resistor into the row of pin 8, which is joined to the +9 V row: the +9 V row itself is full. Push
   its other leg into a free row, the coil row. Push the coil from the coil row to another free row, the drain row, and choose one
   with two free rows beside it on either side. Push the 1N5817 in beside the coil, with the leg at its band in the coil row and the other in the drain row.
   The band matters at turn-off. A diode the wrong way round blocks when the coil drives the drain up, so it catches
   nothing: the drain rises until something else takes the current. The reversed diode's own limit is {{ dd.vrrm }} (page {{ dd.vrrm_page }}
   of its sheet), and the 2N7000's is {{ f.vds_max }} (page {{ f.vds_max_page }} of its sheet). While the 2N7000 is on, the reversed diode would also bypass
   the coil, and the resistor bounds the current through it at {{ x.reversed_current }}.
4. Turn the board so that its rows lie side by side from left to right. The row to the left of the drain row is the gate's row,
   and the next one the source's row. Join the source's row to the ground
   row, which is the common point, and the gate's row to the 555's pin 3, with no resistor between them. The 2N7000 goes in last,
   because static can ruin its gate: {{ ref("semiconductors/fet", "How it fails, and how the instrument shows it") }} says how to
   take the part out of its pack and push it in. With its flat face towards you and its legs down they are, from the left,
   {{ f.pins }} (page {{ f.pins_page }} of its sheet).
5. Clip the probe to the drain row, and its ground clip to the ground row. If the meter is showing, press {{ key("MODE") }} for
   the oscilloscope. Set the probe to X10 and the channel's probe
   row to 10:1, as {{ ref("practice/rectifier", "A rectifier and its smoothing capacitor") }} does, and set the volts per
   division so that the trace fits, as {{ ref("scope-controls/vertical", "Vertical") }} explains. Set the channel to DC coupling, and let the trigger
   follow the drain's fall.
6. Check every wire against the drawing, and the diode's band once more. Connect the battery last: its red wire to the
   +9 V row and its black wire to the ground row.
7. Check: while the drain is low, it reads close to 0 V. At each turn-off it rises to the supply plus the diode's drop, a
   step that is small beside the whole height, and sinks to the supply as the coil's current dies away. By five of the
   time constants of step 1 the drain should read the supply, and the diode's drop should bring it there well before that. A coil
   of low resistance has a long time constant; its current is then ended mostly by the diode's drop.
8. Check the average. Disconnect the battery, as {{ ref("bench/safe", "Stay safe while you build") }} says, and press {{ key("MODE") }} for the meter. With
   both leads lifted, select DC volts and check the three
   things, as in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Clip the black lead on the ground row first, then the red lead
   on the drain row, as {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows. Connect the battery
   last. Start the statistics again with {{ menu("Measurement", "Statistics", "Reset statistics") }}, and wait until {{ says("AVG") }} settles. With
   {{ x.volts }} from the battery it lies between {{ x.average_low }}, the
   supply for the off share of the period, and {{ x.average_high }}, the same with the diode's drop all that time. With more or
   less from your battery, both move in proportion. A reading in that range agrees. Disconnect the battery before you take
   the clip leads off.

### In the instrument

{% if board.inside is defined %}On our board, a relay is marked {{ onboard("relay").marking }}, {{ onboard("relay").where }}. A relay has a coil, and something on the board drives it. We have not traced what drives it, or whether a diode sits across its coil.
{% else %}We have not examined the inside of the ZT-703S.
{% endif +%}

**Read more.** {{ book() }}.
