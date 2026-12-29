{#! sources: physics: a field-effect transistor has an insulated gate, and a voltage on the gate relative to the source makes a channel between the drain and the source conduct, with no current held in the gate; datasheet:onsemi, MOSFET - Advanced Small-Signal 2N7000BU / 2N7000TA, 2N7000TA/D, July 2023, Rev. 1, p1 (the legs, the absolute maximum ratings), p2 (threshold voltage, gate leakage, on-resistance), printed through ex("ds-2n7000"); circuits/parts.yml (the 2N7000, led-red, r-1k, r-100k, bt-9v) through ex("fet-switch"); this manual: chips/inputs-outputs (an input takes almost no current), dmm-functions/resistance, dmm-first/battery (the three checks), electricity/resistance ("The voltage across one part"), bench/safe, semiconductors/bipolar (the same loop with a bipolar transistor); the handling of a gate against static (a charge does harm when it passes through the gate, so the hand, the part and the board are brought to one voltage first; a piece of metal that is joined to nothing can hold a charge of its own) is physics and general knowledge: onsemi's sheet gives only the gate-to-source limit; what the meter does to each loop it is touched to, with the transistor off, is worked from the drawing; board:inside (no field-effect transistor identified by its marking); figures fet-pair, fet-switch !#}
{% set q = ex("ds-2n7000") %}
{% set s = ex("fet-switch") %}
### What it does

A **field-effect transistor**, a FET, has three legs: the **gate**, the **drain** and the **source**. The gate is a plate with a very thin layer of insulation between it and the rest of the part. A voltage on the gate, measured from the source, makes a channel between the drain and the source, and current can pass through the channel. The 2N7000 is an **N-channel** FET of the kind called a **MOSFET**: with 0 V on the gate it is off.

A voltage switches it, not a current. The gate takes almost none: the sheet allows {{ q.igss }} ({{ q.igss_condition }}, page {{ q.igss_page }}). The gate is an input of the kind described in {{ ref("chips/inputs-outputs", "An input reads a level") }}.

Well below the **threshold voltage** there is no channel, and the part is off. Well above it the part is on. The 2N7000's threshold is {{ q.vgs_th }} ({{ q.vgs_th_condition }}, page {{ q.vgs_th_page }}), a range because parts differ. On, the channel is a small resistance, {{ q.rds_on }} for {{ q.rds_on_condition }} (page {{ q.rds_on_page }}). The sheet states no figure for a lower gate voltage.

### What it looks like

{{ figure("fet-pair", "A 2N7000 in a TO-92 case, flat face towards you, its legs named S, G and D, beside the symbol of an N-channel MOSFET.") }}

The 2N7000's sheet numbers its legs {{ q.pins }} ({{ q.pins_condition }}, page {{ q.pins_page }}): with the flat face towards you and the legs down, source, gate and drain from left to right. The order matches the 2N3904's: emitter, base and collector. Another part in the same case may have another order, so read the sheet of yours.

### Its symbol

The channel is a line with two leads, the drain at the top and the source at the bottom. The gate is a second line set apart from it: the gap is the insulation.

### How it is specified, and what may replace it

A FET is specified by its channel type, its ratings, its threshold and its on-resistance. The 2N7000's figures are onsemi's:

- Drain to source voltage: {{ q.vds_max }}, {{ q.vds_max_condition }} (page {{ q.vds_max_page }}).
- Drain current: {{ q.id_max }}, {{ q.id_max_condition }} (page {{ q.id_max_page }}).
- Gate to source voltage: {{ q.vgs_max }}, {{ q.vgs_max_condition }} (page {{ q.vgs_max_page }}).
- Power: {{ q.pd_max }}, {{ q.pd_max_condition }} (page {{ q.pd_max_page }}).

A replacement has the same channel type and ratings no lower than the circuit needs. Its threshold must be below the gate voltage the circuit gives, and its on-resistance must be stated at about that voltage.

### How it fails, and how the instrument shows it

The gate is the weak point. A punctured gate conducts to the channel, which the meter on resistance can show, as the Check says.

::: {.callout .safety}
Static can ruin the gate with no mark to see. Static is a charge that one thing holds and another does not, and it does its harm when it passes through the gate: from a hand to the part, or from the part to the board. The maker's sheet gives no rule for it, only the limit of the gate's voltage, {{ q.vgs_max }} (page {{ q.vgs_max_page }}). What follows is general practice, not the maker's word: the hand, the part and the board are brought to one voltage before they meet. Keep the 2N7000 in its pack until the rest of the build stands, and lay the pack open beside the breadboard. With the battery off, push a jumper wire into the ground row and hold its free bare end between two fingers of one hand. Keep hold of it while the other hand touches the pack, takes the part out by its case and pushes it in. Hold it again whenever you change something on the gate's side, and take it out before the battery goes on. To touch some other piece of metal first is not enough: metal that is joined to nothing can hold a charge of its own. Join the gate leg to a level through a resistor, as the build does.
:::

### Where it sits in the instrument

{% if board.inside is defined %}We have not identified a field-effect transistor on our board by its marking.{% else %}We have not examined the inside of the ZT-703S.{% endif +%}

### Measure it

You need the test leads, the {{ s.volts }} battery, the 2N7000, a {{ s.drain_ohms }} and a {{ s.gate_ohms }} resistor, the red LED, three jumper wires and the breadboard ({{ ref("bench/kit", "What to buy") }}). {{ ref("semiconductors/bipolar", "The bipolar transistor") }} has the same loop, here with the 2N7000.

{{ figure("fet-switch", "The " ~ s.volts ~ " battery feeding a " ~ s.drain_ohms ~ " resistor and the red LED down to the drain of a 2N7000; its source goes to the battery's minus side, and its gate goes through a " ~ s.gate_ohms ~ " resistor to an open circle marked gate, to plus or to minus.") }}

With the gate wire on plus, the loop passes {{ s.led_current }}. The sheet's on-resistance would drop {{ s.vds_on }} across the FET at that current, but it is stated for {{ q.rds_on_condition }}, and ours gets the battery's {{ s.volts }}, a little less: the figure is a guide, not a limit.

1. With the battery off, choose three free rows side by side for the transistor, from left to right: the source's row, the gate's row and the drain's row. Join the source's row to the ground row with a jumper wire. Put the {{ s.drain_ohms }} resistor between the +9 V rail and a free row, the LED's row. Put the LED's longer leg in the LED's row and its shorter leg in the drain's row.
2. Put the {{ s.gate_ohms }} resistor between the gate's row and another free row, the drive row. Join the drive row to the ground row with a second jumper wire: the gate is low. Now push one end of the third jumper wire into the ground row, hold its other end as the box above says, and put the transistor in, flat face towards you. If its legs stand closer together than the three rows, ease the two outer ones apart first, with the wire's end still between your fingers. Take the third wire out again. Check every wire against the figure, and the direction of the LED once more.
3. With both leads lifted, select DC volts, plug the black lead into COM and the red lead into VΩHz, and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Connect the battery last: its red wire to the +9 V rail and its black wire to the ground row. Read the battery first: touch the black lead to the ground row, then the red lead to the +9 V rail, and write the voltage down.
4. Leave the black lead on the ground row, touch the red lead to the drain's row, and write the voltage down: drain to source. Lift both leads. Touch the black lead to the drain's row, then the red lead to the +9 V rail, and write that down: across the resistor and the LED. Lift both leads, and disconnect the battery.
5. Check as {{ ref("bench/safe", "Stay safe while you build") }} says. Then, with the third jumper wire in the ground row and its end in your hand again, move the drive row's jumper wire from the ground row to the +9 V rail: the gate is high. Take the third wire out. Connect the battery last, and read the two as in step 4. The LED lights. Lift both leads, and disconnect the battery.

| Gate wire | Drain to source | Across the resistor and the LED |
| --- | --- | --- |
| to ground, low | near the battery's voltage, less the LED's drop at a tiny current: about {{ s.vds_off }} | close to 0 V: only what leaks through the transistor passes here |
| to plus, high | close to 0 V, about {{ s.vds_on }} by the sheet's on-resistance | near the battery's voltage |

**Check.** With the gate high, the two readings add up to the battery's, within the readings' accuracy ({{ ref("reference/specifications", "Reading an accuracy figure") }}). With the gate low they do not, and that is no fault. The meter is part of the loop it reads. From drain to source it lies across the transistor that is off. Its own small current then comes round through the resistor and the LED, and the LED drops a little. Across the resistor and the LED it has that same transistor in series with it, so almost no current passes and there is almost nothing to read. The two readings belong to two different loops, and what is missing from their sum is about the LED's drop at a tiny current.

The second way is the gate itself. With the battery off, and checked once more, leave the transistor in its three rows, so that no hand touches its legs. Hold the third jumper wire as before, and take out the {{ s.gate_ohms }} resistor and the LED: nothing else joins the gate's row or the drain's row now. Take the third wire out. Select resistance, and check the three things as in {{ ref("dmm-functions/resistance", "Resistance") }}. Touch the black lead to the source's row first, then the red lead to the gate's row. Then do the same with the black lead on the drain's row. Each time the meter should show {{ says("OL") }}, which means above its highest range ({{ ref("dmm-functions/resistance", "Resistance") }} lists the ranges). That does not prove the gate sound: the sheet's leakage, {{ q.igss }}, is stated at {{ q.igss_condition }}, and we hold no figure for the meter's test voltage, so it gives no resistance to compare. A number on the display shows a leak: a gross fault. Lift both leads. If the LED stayed lit with the gate low, look at the gate wire, then at the legs' order, then at the part, with the battery off.

**Read more.** {{ book() }}.
