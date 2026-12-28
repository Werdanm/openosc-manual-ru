{#! sources: physics: the current through a point is the charge that passes it each second (I = Q ÷ t); the ampere is one coulomb each second (the SI definition); the electron carries a negative charge; this manual: electricity/drawings ("The supply, the ground and the open circles", the convention), electricity/resistance (Ohm's law; "The voltage across one part"), dmm-functions/current, dmm-first/which-jack, dmm-first/resistor, safety/current-jacks, parts/capacitor, parts/fuse, reference/specifications, bench/breadboard (rows and their names; the clip leads), bench/supply, bench/safe, inside/traced; board:markings.ma_jack, board:inside.fuses.a_jack.marking, board:inside.fuses.ma_jack.marking (one ZT-706S, board V2.7); course/examples.yml (ohm-loop; tol-10k: the kit's resistors' tolerance); figure current-flow !#}
{% set ohm = ex("ohm-loop") %}
{% set t = ex("tol-10k") %}
**Charge** is a property of matter. Electrons carry it as negative charge, and atoms that lack electrons carry it as positive charge. Charges of one sign repel each other.

**Current** is charge that moves. The current through a point is the charge that passes that point each second. It is written I and measured in **amperes**, written A. One ampere is one coulomb of charge passing a point each second. A coulomb is written C.

### Charge moving in a wire

{{ figure("current-flow", "Charge moving along a wire, with the conventional direction of the current beside it: from plus to minus.") }}

In a metal wire the charge is carried by electrons, which carry negative charge and move from minus to plus. The current is drawn the other way round, from plus to minus. That is the convention. {{ ref("electricity/drawings", "The supply, the ground and the open circles") }} shows how the drawings keep it.

### A closed loop carries one current

A current that lasts needs a closed loop. Where a wire leads nowhere, charge gathers at its end, and that charge pushes back: on a bare wire a very small charge is enough to stop the flow, almost at once. ({{ ref("parts/capacitor", "A capacitor") }} is a part made to hold much more of it, so there the flow lasts longer.) A steady current flows only round a loop that goes back to its source. A break anywhere in the loop stops it ({{ ref("electricity/short-open", "A short circuit and an open circuit") }}).

In a single loop the current is the same at every point. Only one path is there for it, so none is lost on the way. With {{ ohm.volts }} across {{ ohm.ohms }}, the current is {{ ohm.current }} ({{ ref("electricity/resistance", "Ohm's law") }}), and that is the charge that passes any point of the loop each second.

### Measure it

You need the test leads, a battery of {{ ohm.volts }}, a resistor of {{ ohm.ohms }}, a short jumper wire, the breadboard ({{ ref("bench/kit", "What to buy") }}), and two clip leads with two more jumper wires, to hold the meter's tips ({{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }}). The voltage across the resistor is taken first, with the jumper wire in the loop where the meter will go, as the steps of {{ ref("electricity/resistance", "Resistance and Ohm's law") }} do. The drawing there has the names of the three rows.

Before you choose the jack, work out the largest current the loop could carry, as {{ ref("safety/current-jacks", "The current jacks") }} says. For this loop it is {{ ohm.current }}, and the mA jack's marking is {{ board.markings.ma_jack }}, so the mA jack is the right one. Use the 10A jack for a larger current, and only if its marking allows it.

1. Push the resistor into the breadboard with one leg in one row, the plus row, and the other leg in a second row, the resistor row. Put the jumper wire from the resistor row to a third row, the ground row. Connect the battery last: its red wire to the plus row and its black wire to the ground row.
2. Lift both leads. Put the black lead in **COM** and the red lead in **VΩHz**, select DC volts, and check the three things. Touch the black lead to the resistor row first, then the red lead to the plus row. To touch a row means to put the tip on bare metal that stands in it, a part's leg or a wire's end. Write the voltage down: it is the voltage across the resistor alone ({{ ref("electricity/resistance", "The voltage across one part") }}). Lift both leads.
3. Disconnect the battery, and check for 0 V as {{ ref("bench/safe", "Stay safe while you build") }} says. Lift both leads, and take the jumper wire out. Put the red lead in the **mA** jack, select DC milliamps as {{ ref("dmm-functions/current", "How to measure") }} says, and check the three things. With the battery still off, clip the black lead on the ground row first, then the red lead on the resistor row. Check that neither clip touches the other. The meter is now in series with the resistor.
4. With both hands free, connect the battery. Read the current. Disconnect the battery, and take both leads off their rows. Put the red lead back in **VΩHz**. Only then select DC volts, and check that the plus row reads close to 0 V against the ground row.

The check uses a second way. Divide the voltage of step 2 by the resistance: the resistor's own reading in ohms if you have taken it, as in {{ ref("dmm-first/resistor", "Measure a resistor") }}, or its marking, {{ ohm.ohms }}. The answer should come close to the milliamp reading of step 4. Three things keep the two apart. The resistor may be {{ t.tolerance }} away from its marking. Each reading carries the meter's own error ({{ ref("reference/specifications", "Reading an accuracy figure") }}). And in step 4 the meter stands in the loop where the jumper wire was: it has a small resistance of its own, so the current it reads is a little smaller than the one you work out from step 2.

A reading that stays at zero in step 4 means that no current passes through the meter. Disconnect the battery before you look for the cause. A leg, a wire or a clip may not be in its row, both leads may be on the same side of the gap, the battery may be flat, or the fuse behind the mA jack may have blown ({{ ref("safety/current-jacks#fuse", "If a fuse has blown") }}).

{% if board.inside is defined %}
### In the instrument

The two current jacks each have a fuse in series with them: the fuse printed {{ board.inside.fuses.ma_jack.marking }} for the mA jack, and the fuse printed {{ board.inside.fuses.a_jack.marking }} for the 10A jack. {% if board.inside.measured.a_tab_to_fuse_clip is sameas true and board.inside.measured.ma_tab_to_fuse_clip is sameas true %}Which jack each fuse serves we read on the board ({{ board.inside.measured.current_paths_how }}): each jack's tab is joined to a clip of its fuse ({{ ref("faults/board-path", "The current path at the jack end") }}).{% else %}We traced which fuse serves which jack on photographs, and did not test it with a meter ({{ ref("inside/traced", "What can be followed on the photographs") }}).{% endif %} {{ ref("parts/fuse", "The fuse") }} says what a fuse does and how it is rated.
{% endif +%}

**Read more.** {{ book() }}.
