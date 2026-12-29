{#! sources: wiki:Multimeter; zoyi:multimeter input terminals and jack labels (ZT-703S and ZT-706S manuals, PDF p28), current measurement (both, PDF p29-30), fuse replacement (both, PDF p34); src:src/application/instruments/meter_keys.cpp; src:include/openosc/measurement/dmm/terminals.hpp; screenshot safety-current-a; board:markings (the label on the back of the case); board:inside (the fuse marking, on the ZT-706S); ours: the surge worked out from the resistance of a motor or a filament at rest, a fifth of the jack's marking as the margin for a supply that fills empty capacitors, and the jack's marking as the ceiling for a ZT-703S fuse whose print cannot be read !#}
**Current** is how much electricity flows through a wire. To measure it, the meter has to be part of
the wire: you break the circuit and let the current run through the meter. Measuring voltage is the
opposite: you touch two points and open nothing.

That difference is why current is the easiest way to blow a fuse, or worse. If you hold the leads
across a battery or a supply, as you would to measure voltage, while a lead is in a current jack,
almost nothing limits the current that rushes through the meter.

::: {.callout .jargon}
Measuring **in series** means the meter sits in the path of the current, like a link added to a
chain. A **fuse** is a part that melts and opens the path when too much current flows.
:::

### The two current jacks

The **mA** jack is for small currents and the **10A** jack for larger ones. The black lead always stays in **COM**. The
ratings are in {{ ref("safety/limits", "What the inputs can take") }}.

Before you use either one, work out the largest current the circuit could draw: its voltage divided by its resistance.
If you do not know the resistance, read the label of the device or of its power supply. It gives the current, or the
power: for DC, the power divided by the voltage is the current; for AC, the real current can be larger than that.

Some circuits draw much more for a moment when they are switched on, and the label does not say so. The jack has to
carry that **surge** too:

- **A motor, or a lamp with a filament.** Disconnect it, measure its resistance while it stands still and is cold, and
  divide the supply's voltage by it. The surge can come close to that.
- **A circuit with large capacitors**, as most things that run from a plug-in adapter have. Empty capacitors take all
  the supply can give, for a moment a few times the figure on its label. Stay on the **10A** jack and use a small supply:
  alkaline AA or AAA cells, or a label of at most a fifth of the jack's marking (our margin: 2 A for 10 A). Join
  everything first and switch on the supply itself last: one that already runs also empties its own capacitors into the
  circuit. A car battery or a lithium pack can push far more than the jack may carry.

If the current or its surge could reach the marking beside the **10A** jack, or you can find no figure for them, leave the
jacks alone and measure from outside the wire, with a clamp meter or as in
{{ ref("dmm-functions/clamp", "Current with a clamp") }}. Within that bound, the manufacturer says to start on the
**10A** jack when you are not sure how big the current is, then choose the jack and range from what you read. That
reading is the running current and may never show the surge, so move to the **mA** jack only if the surge also stays
well below the marking there.

The limit of the **mA** jack is what is printed beside it on your instrument{% if board.markings_seen == "instrument" %}, {{ board.markings.ma_jack }} on
ours{% else %}; the manufacturer's drawing shows {{ board.markings.ma_jack }}{% endif %}.{% if board.id == "zt706s" %} The manufacturer's manual gives other figures
({{ ref("safety/limits", "What the inputs can take") }}): obey the case.{% endif %} Keep well below it:
{% if board.inside is defined %}on {{ board.inside.seen }} (board marked {{ board.inside.board.revision }}), the fuse traced on photographs to
this jack is marked {{ board.inside.fuses.ma_jack.marking }}.{% if not board.inside.fuses.place_checked %} Which fuse sits behind which jack is not confirmed.{% endif %}
{% else %}no source gives the rating of the fuse behind it.
{% endif +%}

The hint at the top of the screen names the jacks of the function you selected. {{ says("COM+V") }} is for everything that
is not a current.

{{ shot("safety-current-a", "DC current on the large jack. The line above the reading, next to DC, names the jacks to use: COM+10A.") }}

### Measuring current, step by step

1. Switch off the power of the circuit you want to measure.
2. Take the probes off anything they are touching. If a USB cable is plugged into the instrument, unplug it: the USB port is
   not isolated from the inputs ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).
3. Plug the black lead into **COM** and the red lead into **10A**, or into **mA** only if the largest current, its surge
   included, is well below the marking there.
4. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. Then choose the function:
   - **For the 10A jack**, press {{ key("F3") }} until the top left reads {{ says("DC") }} or {{ says("AC") }}, whichever
     you need. The unit must be A, and the hint {{ says("COM+10A") }}.
   - **For the mA jack**, press {{ key("F3") }}, then {{ key("F4") }} until the top left reads what you need: {{ says("DC") }},
     {{ says("AC") }}, or **4-20 mA**, a scale for sensors that send their reading as a current
     ({{ ref("dmm-functions/current-loop", "A 4-20 mA current loop") }}). The unit must be mA. The hint is {{ says("COM+mA") }} for all
     three, so it does not tell them apart.
5. Open the circuit: disconnect one wire where you want to measure.
6. Connect the two probes in the gap, so that the current has to pass through the meter.
7. Switch the circuit on and read the value. If it is too large for the screen ({{ says("OL") }}), switch the circuit off before you
   move a lead, and compare the current you expect with the marking beside the jack.
8. Switch the circuit off, then take the probes away.
9. **Move the red lead back to the V jack.** Do this every time: a red lead left in a current jack turns your next
   voltage measurement into a short circuit through the meter.

For a full walk-through with a battery, a resistor and an LED, see
{{ ref("dmm-functions/current", "Current") }}.

::: {.callout .safety}
Never apply a voltage in current mode: the manufacturer strictly prohibits it. Never let the current exceed what the
jack is rated for. Both can damage the instrument and endanger you.
:::

### If a fuse has blown

A current jack that reads zero in a circuit that should carry a current points to a blown fuse. A lead that is not
pushed home, or a gap left in the circuit, reads the same, so look at those first.

{% if board.inside is defined %}
{{ place("fuse") }}The manufacturer's manual says to replace a blown fuse with a new one of the same model (page 30).
{{ ref("opening/fuse", "Replace a fuse") }} says how to do it on the {{ board.label }}, and what to do with the old one.
{{ ref("opening/fuse-choice", "Choose a fuse") }} gives the specification that a new fuse has to meet.
{% else %}
{{ place("fuse") }}To replace a fuse (manufacturer's manual, page 30):

1. Take every lead off the circuit ({{ ref("safety/usb-not-isolated#before-cable", "What to do") }}). Switch the
   instrument off, pull out the USB cable, and take the leads out of the instrument.
2. Unscrew the four screws on the back cover and take the cover off.
3. We have not opened a ZT-703S. If its battery sits in a holder on the board, lift it out with a plastic tool before
   you touch a fuse: a metal tool that slips on a board with its battery in can short the battery.
4. Take out the old fuse, and judge it out of its clips: with another meter on resistance, touch one lead to each of its
   two end caps at the same time. A good fuse reads close to 0 Ω, a blown one {{ says("OL") }} or a similar sign.
5. Fit a new one of the same model, matched as below.
6. Put the battery back last, refit the back cover and tighten the screws.

{% if board.markings.back is defined %}
The back of the case says: "{{ board.markings.back }}".
{% endif %}
The manufacturer's manual does not give the ratings of the fuses, so read them off the old
fuse: they are printed on its end caps or its body. The new one matches the old one in five things:

- the current: the same, or the next lower value, and never a higher one;
- the voltage: the same or more;
- the speed: the same. Catalogues mark a quick-acting fuse F and a slow one T; if the old fuse gives none, choose quick
  acting;
- the size: the same length and diameter;
- the breaking capacity, the largest fault current it can still switch off: the same or more. Catalogues mark a high
  one H and a low one L; if the old fuse gives none, choose a ceramic fuse marked H, because glass has a low one.

If the print cannot be read, the marking beside the jack is the ceiling: take a quick-acting ceramic fuse marked H, for
that current or the next lower value, and for at least that voltage. Put the blown fuse with small electrical waste,
where your area collects it.
{% endif %}

::: {.callout .try}
With no leads connected, press {{ key("F3") }} and read the jack line. Press {{ key("F4") }} and read
it again. Then press {{ key("F1") }} and see it return to {{ says("COM+V") }}.
:::
