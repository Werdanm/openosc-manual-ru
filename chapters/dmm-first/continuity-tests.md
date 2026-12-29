{#! sources: wiki:Multimeter; zoyi:continuity !#}
This section uses the continuity function as {{ ref("dmm-first/continuity", "Find a broken wire") }} sets it up: the
black lead in COM, the red lead in the voltage and resistance jack, and the beeper on.

### Testing a fuse

A fuse is a thin wire inside a small body, with a metal cap at each end; a car fuse has two flat blades instead. It is
built to break on purpose if too much current flows. To practise, take a loose spare fuse.

A fuse that sits in a device or a circuit comes out of its holder first, for two reasons. While the device is on, the
full supply voltage can stand between the two ends of a blown fuse. And in the holder the meter measures the rest of the
circuit as well. So unplug the device or disconnect its battery, go through
{{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }} from each end of the fuse to the circuit's
common point (between its own two ends a whole fuse shows 0 V even when it is live), and then take it out.

That is for a device that runs on a battery or on the low-voltage cable of an adapter. **Inside equipment with its own mains
plug**, a capacitor near the fuse can hold more than 300 V after the plug is out, and 0 V against the ground of the low-voltage
side says nothing about it. Leave that fuse where it is, unless you can find that capacitor and read close to 0 V across its
own two leads: {{ ref("dmm-functions/capacitance#discharge", "Discharge a capacitor") }}.

A fuse in a mains plug or beside a mains socket comes out only after the plug has been pulled out of the wall.{% if board.inside is defined %} The fuses of this instrument are inside its case: see {{ ref("opening/fuse", "Replace a fuse") }}.{% endif +%}

1. Lay the fuse on the bench and press {{ key("F2") }} until the speaker shows. Touch both end caps at the same time, one probe on each. A beep means that the wire inside
   still joins the two caps.
2. If the beeper stays silent, lift both probes, press {{ key("F2") }} until the zigzag resistor symbol shows, and touch both
   caps again. {{ says("OL") }}, also when you try other places on the caps, means that the fuse is blown.
3. A number means that the wire is still whole. A fuse for a small current has a thinner wire and a higher resistance, which
   can be too high for the beeper. Compare the number with a new fuse of the same marking, or with the resistance in the
   maker's data sheet. A number far above that points to a damaged fuse.

### Testing the leads themselves

Before you trust a silent result, check that the meter and its leads work. Touch the two probe tips
together. The beeper should sound. If it does not, check the leads are fully pushed into their jacks, and
that the black lead is in COM and the red lead in the voltage and resistance jack.

::: {.callout .try}
Touch the two probe tips together, and watch the number while they touch. The beep sounds, and the number is
small: that is the resistance of the leads and the tips. Write it down. Later, in
{{ ref("dmm-tools/relative", "Relative measurement") }}, you will see how the {{ key("REL") }} key takes that number away
from your readings.
:::
