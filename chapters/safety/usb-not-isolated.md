{#! sources: wiki:USB-and-Remote-Mode; wiki:Multimeter; zoyi:safety instructions (ZT-703S and ZT-706S manuals, PDF p6), multimeter extended functions (ZT-703S manual, PDF p32), signal generator notes: the generator output shares the oscilloscope's ground (ZT-706S manual, PDF p25); board:inside.measured (spring_to_scope_ground, spring_to_generator_ground, spring_to_com_tab; cell out, a second meter on continuity); board:observed.com_to_scope_ground (our continuity test on one ZT-706S, 2026-12-08) !#}
The USB port is **not isolated** from the measurement inputs. While the cable is plugged into a
computer, the ground clips of both probes are joined to the computer's USB ground, and each probe tip measures from
that ground. This is easy to
forget, and forgetting it can damage the instrument and the computer, and can be dangerous.

::: {.callout .jargon}
Two things are **isolated** from each other when no current can pass directly between them. This
instrument's measurement side and its USB side are not.
:::

### When it matters

Any time the USB cable is plugged in: to move files, to use {{ ref("computer/remote", "remote control") }},
or to charge. Think of every ground clip as a wire running to the computer.
{% if board.id == "zt703s" %}

The multimeter's serial output is a second way to a computer, and it also shares the probe's ground
(manufacturer's manual, page 28): read the caution under "Send readings to a computer" in
{{ ref("dmm-tools/logging", "Logging to a file") }} before you use it.
{% endif %}

::: {.callout .safety}
Measuring a circuit with a different ground potential, such as mains-powered equipment, a car or
anything not floating, can short that potential through the instrument and the computer. That can
damage both and is dangerous. Unplugging the USB cable, running on battery or using a USB isolator only takes the
computer out of that path: the ground clips of both probes and the generator's ground stay joined to each other. None
of them shows that a circuit is separated from mains, and none makes such a measurement safe. If you do not know which
point is the circuit's common, or do not know that the circuit is separated from mains, do not connect.
**Never measure mains voltages with the USB cable connected**, and see {{ ref("safety/mains", "Mains electricity") }}.
:::

The manufacturer also warns about charging: while the USB cable is connected for charging, the
probe's ground wire must never touch high voltage. It may damage the instrument or injure you.

### An example

Suppose a small circuit board is powered from a USB port of the same computer that your instrument
is plugged into. You want to look at a signal, so you clip the probe's ground clip to the board.

1. If you clip it to the board's ground, the clip and the computer's ground are the same point.
2. If you clip it by mistake to the board's positive supply, that supply is now connected, through the
   clip, the instrument and the USB cable, straight to the computer's ground. That is a **short
   circuit**: a path with almost nothing to limit the current.

The same applies to the two probes: their ground clips are joined inside{% if board.manual.generator_caution %}, and to the ground of the generator output{% endif %}.
Two clips on two different points of one circuit connect those points to each other, whether or not USB is plugged
in.{% set m = board.inside.measured if board.inside is defined and board.inside.measured is defined else none %}{% if m and m.spring_to_scope_ground is not none and m.spring_to_generator_ground is not none and m.spring_to_com_tab is not none %} On ours, the battery spring {{ "beeped" if m.spring_to_scope_ground else "did not beep" }} to the oscilloscope's ground, {{ "beeped" if m.spring_to_generator_ground else "did not beep" }} to the generator's ground terminal, and {{ "beeped" if m.spring_to_com_tab else "did not beep" }} to the COM jack's own tab. A beep means a low resistance between the two points; no beep does not mean that they are isolated.{% endif +%}

{% if board.observed is defined and board.observed.com_to_scope_ground is defined %}
The multimeter's **COM** jack is another matter: no source says whether it is joined to the probes' ground. On one
{{ board.label }}, a continuity test between **COM** and a probe's ground clip found
{{ board.observed.com_to_scope_ground.probe_ground_clip }}, and between **COM** and the generator's ground terminal,
{{ board.observed.com_to_scope_ground.generator_ground_terminal }}. Which function was selected, and whether the
instrument was on, was not recorded, and relays inside switch when the function changes. A continuity test says
nothing about what happens at a higher voltage or in another function.
{% else %}
The multimeter's **COM** jack is another matter: no source says whether it is joined to the probes' ground.
{% endif %}
Treat every input as part of one instrument. Never connect the meter's leads and a probe to two circuits that are at
different potentials.

### What to do

{{ place("before-cable") }}**Before a cable goes into the USB socket**, from a computer or from a charger, take every lead off the circuit.
A cable that is plugged in while a clip still sits on the circuit joins the circuit to the computer or the charger at
that moment. The order is the same wherever this manual takes the leads off:

1. If the meter is measuring current, switch the circuit off.
2. Start at the circuit's end: the generator's signal lead first, then the test leads and the probe tips, and the ground
   clips last.
3. Only then pull the plugs out of the instrument, if the job needs them out. A test lead that you pull out there first
   still carries the circuit's voltage, now on a loose plug.
4. Only then touch the USB cable, or switch the instrument off.

To charge or to copy files, leave the leads off until the cable is out again. To measure with the cable in, as for
remote control, plug it in first, and then go through the steps below.

**Before you connect a probe or a test lead**, with the cable in or out:

1. {{ place("what-to-do") }}Look whether the USB cable is plugged in.
2. Find the point that is the circuit's common, its ground. Check that you know the circuit is separated from mains,
   as a circuit that runs only from a battery is. If you do not know which point is the common, or do
   not know that the circuit is separated from mains, stop here: do not connect. A label, running on battery or a USB
   isolator does not tell you.
3. Look whether something else already joins the circuit to earth: a computer, a bench supply, a second oscilloscope.
   If it joins a point other than the common, your ground clip shorts the two while the USB cable is in. In that case,
   or if the circuit's ground may not be the computer's ground, unplug the USB cable before you connect anything.
4. Clip both probes' ground clips, and the generator's ground if you use it, to that one point.
5. Then connect the probe tips and the test leads, and the generator's signal lead last, each to its own point.

Turning off USB data does **not** help. With
{{ menu("Settings", "Files & USB", "USB", "USB controller") }} on **Disabled**, only the data side is switched
off. The cable still connects power and ground.
