{#! sources: wiki:Bode-Analyzer; zoyi:Signal Generator Operation Guide (ZT-706S manual, PDF p. 25); zoyi:Safety Instructions (ZT-703S manual, PDF pp. 5-6); src:src/application/bode.cpp (an output that was off is off again after the sweep, so the reference comes back); src:src/generator/waveform.cpp (the codes of the ZT-703S levels); src:include/openosc/board/zt706s.hpp (the module's square at a start); board:generator_terminals; board:observed.generator_sine; a capacitor in front of a biased input, stated generally, its −3 dB point 1/(2πRC) worked out here; locales/en.json !#}
A sweep of the Bode analyzer plays a sine wave straight into your circuit. Before that, check that the circuit's input can
take the wave, then put the leads on in an order in which nothing feeds a voltage into the generator. Do both for every new
circuit, and the level check again for every new level.

::: {.callout .safety}
Use the analyzer only on a circuit whose common you have identified and which you know is separated from mains. If you do
not know which point is the common, or that the circuit is separated from mains, do not connect. The ground clips of both
probes and the generator's ground are joined to each other, and to the computer while a USB cable is in: all three go on
that one common. Unplugging the USB cable,
running on battery or using a USB isolator only takes the computer out of that path. None of them shows that a circuit is
separated from mains. Read
{{ ref("safety/usb-not-isolated", "the USB isolation section") }} first.
:::

**You need:** the circuit to test, the two probes for CH1 and CH2, and two leads with a small hook clip for the generator output.

### Check the level before you wire

Find the lowest and the highest voltage that the circuit's input may take, in the data sheet of its part or in the
circuit's documents. Then look at what the generator gives, before the circuit is connected:

1. On the oscilloscope, switch on both channels. Each channel's {{ says("Probe") }} row must match the switch on its own probe
   ({{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}): with 1:1 for X10, a voltage reads ten times too small.
{% if board.id == "zt706s" %}
2. Hold {{ key("MODE") }} for the generator screen. Set a sine at 1 kHz with the amplitude that you want.
{% else %}
2. Hold {{ key("MODE") }} for the generator screen. Set a sine at 100 Hz with the level that you want. Below 1 kHz the
   Dedicated level reaches furthest.
{% endif %}
3. Hook the tip of the channel 1 probe onto the generator's signal terminal, with nothing else on it. The probe's ground clip
   stays free, away from anything metal ({{ ref("scope-first/first-signal", "Put a signal on the screen") }} says why).
4. Press {{ key("F4") }} to switch the output on, and tap {{ key("MODE") }} for the oscilloscope. Set channel 1 to DC
   coupling ({{ ref("scope-controls/vertical", "Volts per division") }}), and read the lowest and the highest point of the wave ({{ says("Min") }} and {{ says("Max") }} in
   {{ ref("scope-measure/readouts", "Automatic measurements") }}). Both must lie inside the limits of the input. If not,
   choose a smaller {{ "amplitude" if board.id == "zt706s" else "level" }} and look again.{% if board.observed is defined and board.observed.generator_sine is defined %} On one
   ZT-706S, a sine set to {{ board.observed.generator_sine.setting }} was {{ board.observed.generator_sine.peak_to_peak }} high and
   went from {{ board.observed.generator_sine.lowest }} up: taller than the setting, and all of it above zero.{% endif +%}
5. Switch the output off on the generator screen, and go back to the oscilloscope. The square that you see is the 1 kHz
   reference: with the output off, it is on the terminal before and after every sweep. If the input cannot take it, switch
   {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} off.
6. Take the probe off the terminal.

### Wiring

::: {.callout .safety}
Do not apply any external voltage to the signal generator output port. So first take every other source off the circuit's
input: another generator, or the part of the circuit that normally drives it. See {{ ref("safety/limits", "What the inputs can take") }}.
:::

1. Switch the circuit's own supply off, if it has one.
2. Hook one lead on the generator's ground terminal: {{ board.generator_terminals.ground }}. Hook the other on its signal
   terminal: {{ board.generator_terminals.signal }}. {{ ref("tour/jacks", "Jacks and connectors") }} shows them. The far end of
   the signal lead touches nothing yet.
   {% if not board.generator_terminals_checked %}
   Nobody on this project has checked these terminals on a ZT-703S: compare that drawing with your instrument first.
   {% endif %}
3. Clip the generator's ground lead and the ground clips of both probes to the circuit's one common.
4. Clip the tip of the channel 1 probe to the circuit's input, and the tip of the channel 2 probe to its output.
5. Switch the circuit's supply on, if it has one. Look at channel 1, on DC coupling and at 1 V per division, with the oscilloscope
   running: its trace must lie on the channel's zero. If it does not, first read "If the trace is not at zero" below.
6. Last, clip the generator's signal lead to the circuit's input.

The signal lead also comes off first: before you change the wiring, and before the circuit's supply goes off.
{% if board.id == "zt706s" %}
Take it off before you switch the instrument on or restart it, too: at every start the terminal can briefly carry a square of
about 5 V, whatever the settings.
{% endif %}

With the signal lead on, go on with {{ ref("scope-bode/run", "Running a sweep") }}.

### If the trace is not at zero

Something puts a voltage on the input: keep the signal lead off. Is another source still connected? Take it off. Or the
circuit holds its own input at a steady voltage, a **bias**, as many amplifiers do. A capacitor in front of such an input
passes the sine and holds the bias back, and many amplifiers have one built in.

1. Move the tip of channel 1 to the outer end of that capacitor, where the signal normally arrives. If there is none,
   switch the supply off and add one in front of the input: 1 µF, of a kind without + and −, for more volts than the
   circuit's supply gives. Then switch the supply on again.
2. Wait until the trace has sunk to zero. That can take minutes: the capacitor charges through the probe.
3. Clip the signal lead to the same outer end.

The sine now pushes the input up and down from its bias, by as much as the highest voltage that you read on the generator:
both ends must lie inside the input's limits. The capacitor is also part of what you measure, so the gain falls towards the lowest
frequencies. With 1 µF into an input of 10 kΩ it is 3 dB down at 16 Hz and 0.1 dB at 100 Hz. We have not tried this with a
biased circuit.
