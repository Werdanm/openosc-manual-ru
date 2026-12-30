{#! sources: physics: duty is the width divided by the period, both taken where the trace crosses half its height, and the average of a pulse train is its duty times its height; the rise time of an RC edge is about 2.2 times the time constant; this manual: scope-first/what-it-shows, scope-measure/readouts (the Duty readout), scope-measure/cursors, generator/waveforms ("Set the duty of a square wave"), scope-trigger/advanced (pulse width, rise time), practice/rc-step (rise time), practice/glitch (runts), practice/pwm (a voltage made from pulses), scope-first/first-signal, settings/device/power/generator/generator-reference; src:include/openosc/acquisition/analysis.hpp (the edges of the Duty readout: crossings at 50 % of the band); src:src/ui/scope/cursor_control.cpp (a fine step moves a line by one point of the screen); course/examples.yml (wave-square); figure pulse-numbers; screen scope-pulses (the firmware's screen test, pictured on a computer); board:observed.probe_reference.readout_duty (the 1 kHz reference's duty, read once on one ZT-706S) !#}
{% set sq = ex("wave-square") %}
{% set fw = ex("firmware") %}
A **pulse** is a voltage that steps up, stays up for a time, and steps down again. A **pulse train** is a run of pulses at a steady rate. The square wave of {{ ref("signals/waves", "Waves and their numbers") }} is a pulse train with equal halves.

### A pulse and its four numbers

{{ figure("pulse-numbers", "A pulse train. Its width and its period are marked where the trace crosses half its height, its rise and fall between a tenth and nine tenths of the height. Computed.") }}

Four numbers describe a pulse train:

- **Width:** the time the pulse is high, from the point where its rising edge crosses half the height to the point where its falling edge crosses half the height.
- **Period:** the time from one rising edge to the next, taken at the same height on both.
- **Duty:** the width as a share of the period, which is:

  $$\frac{\text{width}}{\text{period}}$$
- **Rise and fall:** the time an edge takes to climb from a tenth of the height to nine tenths, and to fall back the same way.

### A pulse train, worked out

A pulse train with a height of {{ sq.high }} at a frequency of {{ sq.frequency }} has a period of {{ sq.period }}. At a duty of {{ sq.duty }} it is high for that share of each period. Its average is the duty times the height: {{ sq.average }}. The average is the level that a smoothing filter settles to, as {{ ref("practice/pwm", "A voltage made from pulses") }} shows.

A slow edge reaches half the height later than a quick one. If the rise and the fall are slowed alike, both crossings move by the same time, and the width stays as it was. If only one of them is slowed, the width changes: a slower rise makes the pulse narrower, a slower fall makes it wider. The period does not change, because every rising edge is late by the same time. An RC circuit slows both edges alike, as long as the pulse and the gap after it last long enough for the capacitor to come close to each level: the rise time is about 2.2 times the time constant, so a bigger resistance or a bigger capacitance makes the edge slower ({{ ref("practice/rc-step", "A capacitor charging through a resistor") }}). A pulse that is too short to reach its full height is a runt, and {{ ref("practice/glitch", "Faults on purpose: runts and short pulses") }} makes one on purpose. The trigger can be set to find a pulse by its width, a runt, or its rise time: {{ ref("scope-trigger/advanced", "Pulse width") }} and {{ ref("scope-trigger/advanced", "Rise/fall time") }} show how each is set.

{{ shot("scope-pulses", "A pulse train on the oscilloscope. The picture is made on a computer by the firmware's screen test, not taken from an instrument.") }}

### Measure it

You need the 1 kHz reference of the instrument, which is a square wave on the signal terminal while the oscilloscope is in use and the generator output is off, and the generator itself. The reference is there only while the row {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} in Settings is {{ says("On") }}, as it is unless somebody changed it. The reference gives the duty. The period and the width are both read from the generator's own wave, on one trace.

1. With the generator output off, hook the channel 1 probe on the signal terminal. The square wave there is the 1 kHz reference. If none comes, look at the row in Settings first. Set the probe and the channel as in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}, and let Auto Setup find the picture, as in {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.
2. Read the duty from the Duty readout.{% if board.observed is defined %} On one ZT-706S it read {{ board.observed.probe_reference.readout_duty }}.{% else %} We have not read the reference of the ZT-703S.{% endif +%}
3. Set the generator to a square wave at {{ fw.reference_hz }}, the reference's own frequency, and at a duty of {{ sq.duty }}, as {{ ref("generator/waveforms", "Set the frequency") }} and {{ ref("generator/waveforms", "Set the duty of a square wave") }} show, and switch its output on. Tap {{ key("MODE") }} to go back to the oscilloscope: the channel 1 probe on the signal terminal shows the new train. Let Auto Setup find it, then change the time per division until about two periods fill the grid ({{ ref("scope-controls/horizontal", "Change the time per division") }}).
4. Read the period on that trace. Put one time cursor where the rising edge of one pulse crosses half the height, and the other where the rising edge of the next pulse crosses half the height, as {{ ref("scope-measure/cursors", "Measure with time cursors") }} shows. The distance between them is the period.
5. Measure the width on the same trace. Leave one time cursor where the rising edge of that pulse crosses half the height, and put the other where its falling edge crosses half the height. The distance between them is the width.

The check: the width divided by the period, from steps 4 and 5, should agree with the duty the generator was set to and with the Duty readout on that trace, which takes its edges at half the height too. Expect a difference of a step or two of the cursors; one step is one point of the screen. Switching the cursors on puts their own values in the row where the readouts stand: press {{ key("REL") }} until Duty shows there again. If the two disagree by more, the cursors are on the wrong edges: look at the picture again before you change the duty.

**Read more.** {{ book() }}.
