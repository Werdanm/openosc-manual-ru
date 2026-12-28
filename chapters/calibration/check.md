{#! sources: board:observed (probe_reference); src:include/openosc/generator/waveform.hpp (the 1 kHz reference: 50 % duty; a TIM13 PWM on the ZT-703S; the module's frame at its default 3.0 V on the ZT-706S); wiki:Calibration !#}
{#! open: A picture of the oscilloscope showing the 1 kHz reference at 500 µs per division with the two time cursors one repeat apart and dT near 1 ms: an emulator shot (shots.yml), for the project lead to decide. !#}
An instrument is trusted when it has agreed with something you already know. Each of these five short checks measures a source whose value you know, or one thing a second way. {% if board.observed is defined and board.observed.probe_reference is defined %}We have done part of check 3, on a pair of ZT-706S, and none of the others.{% else %}We have done none of them on a {{ board.label }}.{% endif +%}

**When would I use it?** When the instrument is new to you; after a fall or a repair; whenever a reading looks strange; and before a calibration ({{ ref("calibration/when", "When to calibrate") }}), because a calibration treats its source as the truth.

**After a fall or a repair, look before you connect anything.** A cracked case, a loose jack or a cut lead can pass all five checks. Look at the case and its covers as {{ ref("safety/limits", "Before every measurement") }} says. Move each jack gently: none may be loose. Replace a lead or a probe whose insulation is cut or worn.

**You need:** the {{ board.label }}, two probes, the test leads, a fresh alkaline AA or AAA battery, and a 1 kΩ and a 10 kΩ resistor from {{ ref("bench/kit", "What to buy") }}.

::: {.callout .jargon}
**Tolerance** is how far a part may be from the value printed on it. A 1 % resistor marked 1 kΩ is anything from 990 Ω to 1010 Ω. The meter adds its own allowance of ±(0.2 % of the reading + 3 steps of its last digit) ({{ ref("reference/specifications", "Reading an accuracy figure") }}). So the 1 kΩ resistor, on the {% if board.id == "zt706s" %}6.6000{% else %}2.5000{% endif %} kΩ range with its steps of 0.1 Ω, normally reads from about 988 Ω to 1012 Ω, and a 1 % 10 kΩ one, on the {% if board.id == "zt706s" %}66.000{% else %}25.000{% endif %} kΩ range with its steps of 1 Ω, from about 9877 Ω to 10123 Ω.
:::

### 1. The meter on a fresh battery

1. Read the battery as {{ ref("dmm-first/battery", "Measure a battery") }} says, with the jack and the function checked before the leads touch: a red lead in a current jack across a battery is a short through the fuse.
2. A fresh alkaline battery reads a little over 1.5 V; more exactly we cannot say. Another kind of cell reads differently.
3. If the reading is far off, check the jack, the function and the contact at both tips. If it stays, read a second fresh battery: a normal reading there points to the first one. If both read wrong, try other leads, then another meter.

### 2. The meter on a resistor

1. Measure the 1 kΩ resistor, then the 10 kΩ one, as {{ ref("dmm-first/resistor", "Measure a resistor") }} says. Lay it on the bench, and touch one probe to each of its two metal ends, both at the same time. Keep your fingers off the ends: they pull a large value down.
2. A reading inside the band above is normal. One far outside it points first to a poor contact, or to a resistor of another value. If it stays, measure a second resistor with the same marking, then use another meter. This finds gross faults only: a kit resistor is not a standard.

### 3. The time per division, the cursors and the counter, on the 1 kHz reference

1. Switch the reference on ({{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}), keep the generator output off and the oscilloscope on screen. Put the probe on it as {{ ref("scope-first/first-signal", "Put a signal on the screen") }} says, with the probe's switch and the channel's ratio matched.
2. Start Auto Setup with {{ key("AUTO") }}: a tap on the Quick setting, the default, or a hold of two seconds on the Classic one ({{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}). Then set the time per division to 500 µs ({{ ref("scope-controls/horizontal", "Time per division") }}). One repeat of 1 kHz lasts 1 ms, so from one rising edge to the next you count about two divisions.
3. Put the two time cursors on two rising edges one repeat apart ({{ ref("scope-measure/cursors", "Cursors") }}). {{ says("dT") }} reads about 1 ms and {{ says("1/dT") }} about 1 kHz.
4. Switch the hardware counter on for this channel ({{ ref("scope-measure/counter", "The frequency counter") }}). It reads about 1 kHz too: the three agree closely.

{% if board.observed is defined and board.observed.probe_reference is defined %}
On our pair, one instrument's oscilloscope read the other's reference at {{ board.observed.probe_reference.frequency }}, and at {{ board.observed.probe_reference.readout_frequency }} on a second look. Either of the two can be off, or both, so this check finds large faults, not small ones.
{% endif %}

{% if board.id == "zt703s" %}
This check has a blind spot. The reference is a timer of the processor itself, so it shares the processor's clock with the time per division: a clock that is off moves both, unseen.
{% else %}
The generator module plays the reference. The source does not say what clock it keeps time by, so we cannot say how independent of the oscilloscope's clock this check is.
{% endif %}

The height of the reference is not a check: {% if board.id == "zt703s" %}the firmware gives no figure for it on this model{% else %}the firmware's figure is a nominal 3.0 V, not a standard{% endif %}.

### 4. One channel against the other on one point

{{ place("two-channels") }}Use a square wave: the 1 kHz reference, or the generator's square. The height between its two levels does not depend on a channel's zero. In a single reading of a battery, a wrong zero and a wrong gain look the same.

1. Put both ground clips on the source's ground, one and the same point. With this instrument's own reference they can also stay free, away from anything metal: the grounds are joined inside. Then put both probe tips on the signal.
2. Set both channels to the same volts per division, the same ratio and DC coupling, and put the two 0 V marks, the numbers 1 and 2 at the left edge, at one height.
3. On each channel in turn, measure from the flat part of the low level to the flat part of the high one, with the voltage cursors ({{ ref("scope-measure/cursors", "Measure a height") }}). Vpp is no use here: it counts the spikes on the edges, which depend on each probe's compensation{% if board.observed is defined and board.observed.probe_reference is defined %}. On one ZT-706S it read {{ board.observed.probe_reference.readout_peak_to_peak }} on the reference{% endif %}.

- **Equal heights:** the gains agree.
- **Equal heights, but one trace sits higher:** the zero differs, or the position. Take both tips off the signal, then join each to its own ground clip. A trace that is not on its own 0 V mark needs {{ ref("calibration/how#hardware-zero", "Hardware zero") }}.
- **Different heights:** the channels differ, or the probes do. Take both tips off the signal, exchange the two probes' plugs at the inputs, put the tips back and measure again. A difference that stays with the input is the channel's: see {{ ref("calibration/match", "Match the two channels") }}. One that moves with the probe is the probe's.

### 5. The meter against the oscilloscope on one battery

1. Read the battery with the meter, as in check 1. Lift the meter's leads and press {{ key("MODE") }} to go back to the oscilloscope.
2. Set the probe's switch to X1, and the channel to 1:1, DC coupling and 500 mV per division. Put the probe's ground clip on the battery's minus end, and touch the tip to the minus end too. The trace now shows 0 V: put voltage cursor {{ says("a") }} on it. {{ key("HOLD") }} keeps the picture while you do it; press it again for the next step.
3. Touch the tip to the plus end. The trace moves up by about three divisions. Put cursor {{ says("b") }} on it in the same way.
4. Read {{ says("dV") }}, the voltage between the two cursors.

The two readings agree closely, but not to the last digit: a cursor is less fine than the meter. A {{ says("dV") }} near zero means that both cursors are on the same level. A factor of ten means that the probe's ratio is wrong.

### When a check fails

Repeat it with a second known source or a second instrument, to learn which of them is off. {{ ref("calibration/when", "When to calibrate") }} says what a calibration can correct.{% if board.inside is defined %} For a fault inside the instrument, {{ ref("faults/order", "Two instruments, and the order of work") }} is the next step, and {{ ref("opening/live-check", "Check that a reading is right") }} has the checks for readings taken on the open board.{% endif +%}
