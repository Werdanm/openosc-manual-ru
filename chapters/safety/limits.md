{#! sources: zoyi (both manuals, on the same PDF pages): safety instructions (p5-6), probe safety (p13), multimeter input terminals and jack labels (p28), measurement cautions (p29-31), specifications (p36-37, p39); zoyi (ZT-706S manual only): signal generator notes (p25); zoyi (ZT-703S manual only): the ground of the serial output (PDF p32, printed page 28); IEC 61010 measurement categories, stated generally; board:markings, board:manual, board:probe (what is printed on the case, what the manuals state, and the probe leaflet); ours: the reading of the X1 and X10 figures at the probe's tip !#}
Every input has a highest voltage and current it is built for. Go above it and you can damage the
instrument and be hurt. Look here before you connect anything you have not measured before.

### The multimeter jacks

The marking beside a jack **is** its limit. How far a measuring range goes is not a rating. Voltage
is measured between the jack and **COM**.
{% if board.markings_seen == "instrument" %}
These are the markings on the case of the {{ board.label }} we photographed for this manual:
{% else %}
These are the markings as the manufacturer's manual for the {{ board.label }} draws them, and as the
manufacturer's own picture of the instrument shows them:
{% endif %}

| Jacks | The marking beside the jack |
|:--------|:------------------|
| **VΩHz** and **COM** | {{ board.markings.v_jack }} |
| **mA** and **COM** | {{ board.markings.ma_jack }} |
| **10A** and **COM** | {{ board.markings.a_jack }} |

The jack marked **VΩHz** is the one OpenOSC's screen calls **V**.

{% if board.id == "zt706s" %}
Check these against **your** instrument: what is printed there is the limit. Never exceed it. The
manufacturer's manual does not agree with the case about the **mA** jack. Its drawing of the jacks shows
{{ board.manual.ma_drawing }}. Its table says up to {{ board.manual.ma_table }}, which is also as far as the meter's mA
ranges go, and more than the case allows. Which of the two jacks to use, and how to work out the largest current
first, is in {{ ref("safety/current-jacks", "The current jacks") }}.
{% else %}
::: {.callout .safety}
Check these against your own instrument before you rely on them. We have not
had a {{ board.label }} in our hands, and on the ZT-706S the drawing in the manufacturer's manual
does not match the case. What is printed beside the jack on **your** instrument is the limit. Never exceed it.
:::

The manufacturer's table agrees with its drawing: the **mA** jack is for up to
{{ board.manual.ma_table }}. Which of the two jacks to use, and how to work out the largest current first, is in
{{ ref("safety/current-jacks", "The current jacks") }}.
{% endif %}

CAT II, CAT III and CAT IV are measurement categories from the safety standard for test instruments, IEC
61010. What counts is the point that the probes touch. CAT II: the contacts of a wall socket, and the mains side of
whatever is plugged into it. CAT III: the fixed wiring behind the sockets, and the distribution board. CAT IV: where
the supply enters the building. The low-voltage output of an adapter that separates it from mains is in none of them.
The higher the category, the larger the surges the input must survive, and the voltage printed with a category is the
most that category allows. That marking is beside the multimeter's V jack and applies to that jack only: the
oscilloscope inputs, the current jacks and the USB port have their own, lower limits. A category does not make a
measurement safe: see {{ ref("safety/mains", "Mains electricity") }}.

### The oscilloscope inputs

{% if board.markings.scope_inputs is defined %}
The case is marked **{{ board.markings.scope_inputs }}** between the two inputs, with no voltage beside
it.
{% endif %}
The manufacturer's manual gives the highest voltage by the position of the switch on the probe, and
warns that more than this may damage the instrument. The figures are peak figures: DC plus AC peak, which is the
voltage at its farthest from zero, at any instant. Take the highest and the lowest voltage the signal can reach,
spikes included, leave off any minus sign, and compare the larger of the two with the figure in
the table. An average, a multimeter's reading and the peak-to-peak height are not that number. If you do not know how
far the signal can go, do not connect: the readouts tell you only after the voltage is already on the input.

| Probe switch | Highest voltage at the probe's tip |
|:------|:-----------|
| **X1** range | {{ board.manual.scope_x1 }} |
| **X10** range | {{ board.manual.scope_x10 }} |

"<" means "less than". The manufacturer's probe notes call these the specifications of the probe, so they hold at its
tip. On **X10** the probe passes a tenth of the voltage on to the jack. On **X1** it passes all of it, and so does a
plain cable: never take the **X10** figure for a cable. How far the volts per division reach on the screen is not a
rating either.

::: {.callout .jargon}
The **RMS** value of a voltage is the steady voltage that would heat a resistor just as much. It counts the whole
voltage, a steady DC part included, and it is never larger than the peak.
:::

{% if board.probe is defined %}
The probe in the box of the {{ board.label }} we photographed for this manual is a {{ board.probe.model }}. Its
leaflet gives its limit in another measure: "{{ board.probe.max_input }}". That is an RMS figure, not a peak. Compare
the peak you worked out with it too, and not a multimeter's AC reading, which may leave a DC part out and is made for
slow signals. Both limits apply, and neither raises the other.
{% if board.probe.derating is defined %}The leaflet's curve, "{{ board.probe.derating.title }}", shows that its
figure holds for slow signals only. As we read that small graph, the full figure holds up to
{{ board.probe.derating.level_up_to }}; at 1 MHz it is down to {{ board.probe.derating.at_1_mhz }}, and at the
highest frequencies to {{ board.probe.derating.lowest }}, all RMS.{% else %}The leaflet's curve shows that its figure holds for slow signals only: the
voltage the probe may take falls as the frequency rises.{% endif %} If your probe is a different one, read the
leaflet that came with it.

The leaflet also says: "{{ board.probe.combination }}"
{% else %}
The probe has a leaflet of its own. It gives the probe's limit and a curve of how that limit falls as the frequency
rises. Read it, and obey both the leaflet and the table above.
{% endif %}
The lowest rating in the whole chain is the one that applies: the input, the probe, and any lead, clip or adapter
between them.

### Never put a voltage on these

The manufacturer strictly prohibits applying a voltage in these modes:

- **current** (see {{ ref("safety/current-jacks", "The current jacks") }}),
- **resistance**,
- **continuity** and **diode**.

Before you measure resistance, continuity, a diode or capacitance, disconnect every source of the circuit. Then empty
its capacitors, through a resistor and never with a tool or a probe tip across the leads:
{{ ref("dmm-functions/capacitance", "Discharge a capacitor") }} says how. In equipment with a mains plug, and in a
camera flash, they can hold hundreds of volts long after the power is off. Last, go through
{{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}.

Do not apply any external voltage to the **signal generator output**.
{% if board.manual.generator_caution %}
The manufacturer says so, and says that the output shares its ground with the oscilloscope inputs: mind
which wire is which.
{% else %}
The manufacturer's manual for the {{ board.label }} does not mention it. Its manual for the ZT-706S
does, and an output is not built to have a voltage pushed into it. The {{ board.label }} manual does
say that this port, used as the multimeter's serial output, shares its ground with the oscilloscope
probe (page 28).
{% endif %}

### Before every measurement

1. Look for cracks and damage: the case, the insulation near the input jacks, and then each lead and probe from its
   plug along the cable to its collar and its clip. Do not use a damaged instrument, or a lead that is split or shows
   metal where it should be covered.
2. Check that the front and rear covers are closed.
3. Find out how far from zero the circuit's voltage can get, either way, spikes included, from the documents of the
   circuit or the equipment it belongs to. If you cannot find out, do not connect.
4. Plug the leads into the right jacks for what you measure, and select the right function and
   range. On the multimeter, check the function, the unit and the hint at the top, as in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}.
5. Find the point that is the circuit's common, and put every ground clip on it, and the generator's ground lead, as in
   {{ ref("safety/usb-not-isolated#what-to-do", "What to do") }}. If you do not know which point it is, do not connect.
6. Keep your fingers behind the protective collar of the probe.
7. Do not touch the unused jacks while the instrument is connected to a circuit.
8. Before you change the function or range, take the probes off the circuit. If they carry its current, switch the
   circuit off first.

Do not use the instrument near explosive gases or vapours, or in damp surroundings.

::: {.callout .safety}
Above {{ board.manual.caution_ac }} AC or {{ board.manual.caution_dc }} DC, the manufacturer warns, there is a risk of serious harm to your body.
{{ ref("safety/mains#above", "Mains electricity") }} gives the cautions for that.
:::
