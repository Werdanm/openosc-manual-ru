{#! sources: wiki:Signal-Generator; wiki:Controls; wiki:Bode-Analyzer; zoyi:generator (ZT-706S manual, PDF p25); zoyi:generator (ZT-703S manual, PDF p7, PDF p24); zoyi:serial-output (ZT-703S manual, PDF p32); locales/en.json; src:include/openosc/generator/capabilities.hpp; src:include/openosc/generator/module_output.hpp; board:inside; src:src/ui/screens/generator_screen.cpp; release:v0.24.3; screenshot generator-screen-706; screenshot generator-screen-703 !#}
A signal generator makes a signal you choose: a sine, a square wave or another shape, at a frequency you set.
You feed that signal into something and look at what comes out. Because you know what went in, a difference
tells you something about the thing in between, or about your oscilloscope and probe.

**What it is for.** Giving you a signal of known shape and frequency, to test an instrument, a probe or a
circuit.

**When would I use it?** You want to check that the oscilloscope shows the right shape and frequency, before you
trust it on an unknown circuit. Or you want to see what a circuit does with a known input.

{% if board.id == "zt703s" %}
The generator on the ZT-703S is built into the instrument. It is a DAC output, and square waves are also made by PWM. Its output is the signal generator output port, on the right-hand side of the instrument below the USB interface.
{% endif %}{% if board.id == "zt706s" %}
The generator on the ZT-706S is a circuit of its own inside the case. The firmware calls it an external module: external to
the processor, not to the instrument. There is nothing to buy or to plug in. Its sine goes up to 10 MHz when the
amplitude is low. The highest sine frequency falls as the amplitude rises, as {{ ref("generator/level-module", "Output level") }} explains.
{% if board.generator_terminals is defined %}
Its output is two bare terminals under the rubber cover. The signal is on {{ board.generator_terminals.signal }}.
Ground is on {{ board.generator_terminals.ground }}.
{% endif %}
{% endif %}

A frequency is how many waves happen in one second, written in hertz (Hz): 1 kHz is a thousand waves a second.
It is explained in {{ ref("scope-first/what-it-shows", "What the grid means") }}.

### Find the generator screen

The generator has its own screen. The oscilloscope and the multimeter are the other two.

1. Hold {{ key("MODE") }} for about one second, while the oscilloscope or the multimeter is showing. The generator
   screen opens.{% if board.observed is defined and board.observed.generator_screen is defined %} On one ZT-706S running OpenOSC {{ board.observed.on_firmware }}, after
   switching on and holding {{ key("MODE") }}, it opened with the {{ says(board.observed.generator_screen.card_lit_when_opened) }} card
   lit, the one above {{ key("F2") }}, not the {{ says("Wave") }} card.{% endif +%}
2. Tap {{ key("MODE") }} to go back to the oscilloscope.
3. Hold {{ key("MODE") }} in the oscilloscope or the multimeter to return to the generator.

The generator keeps its output running while you look at the other screens. This is explained in
{{ ref("generator/background", "Keeping the output on") }}.

{% if board.id == "zt706s" %}
{{ shot("generator-screen-706", "The generator screen with the output off, made on a computer with Wave selected. The sine preview line reads Amplitude 3.0 V, module nominal.") }}

{{ photo("instrument-generator-opened", "The generator screen as one ZT-706S running OpenOSC " ~ board.observed.on_firmware ~ " showed it after it was opened, with nothing else pressed: a screenshot the instrument saved itself. The " ~ board.observed.generator_screen.card_lit_when_opened ~ " card is lit. The picture above was made on a computer with Wave selected.") }}

{% endif %}{% if board.id == "zt703s" %}
{{ shot("generator-screen-703", "The generator screen with the output off, made on a computer with Wave selected. The preview line reads DAC 0.37-2.23 V, the volts that the codes of a Dedicated sine reach at the default Full scale.") }}
{% endif %}

The four cards along the bottom of the generator screen are labelled {{ says("Wave") }}, {{ says("Frequency") }},
{{ says("Params") }} and {{ says("Output") }}. Press the key under a card to open it:
{{ key("F1") }} for the waveform, {{ key("F2") }} for the frequency, {{ key("F3") }} for the other parameters.
{{ key("F4") }} turns the output on and off, and {{ key("HOLD") }} does the same. The word at the top left of the
screen is the output state: {{ says("Off") }} or {{ says("On") }}. Those words, and the Output card, follow the display
language you chose in {{ menu("Settings", "Language") }}.

{% if board.id == "zt706s" %}
The Params card shows the amplitude. In the picture it reads 3.0 V.
{% endif %}{% if board.id == "zt703s" %}
The Params card shows the level profile. In the picture it reads {{ says("Dedicated") }}.
{% endif %}

{{ ref("generator/waveforms", "Waveform and frequency") }} explains the shapes and the frequency.

### Feed the signal into the oscilloscope

This is the first exercise with the generator. You make a wave, send it to channel 1, and look at it on the
oscilloscope. You will know exactly what the wave should look like, so you can see what the oscilloscope shows.

1. Hold {{ key("MODE") }} to open the generator screen.
2. Set a sine wave at 1 kHz. The waveform and frequency steps are in
   {{ ref("generator/waveforms", "Waveform and frequency") }}.
3. Connect the probe to CH1, and its tip to the generator's signal terminal{% if board.id == "zt706s" %}, {{ board.generator_terminals.signal }}{% else %}: {{ ref("tour/jacks", "The signal generator output") }} shows which of the two it is{% endif %}.
   Lay its ground clip where it touches nothing metal: inside the instrument it is already joined to the generator's
   ground, and on the signal terminal it would short the output.
4. Press {{ key("F4") }} to turn the output on. The word at the top left changes from {{ says("Off") }} to
   {{ says("On") }}.
5. Tap {{ key("MODE") }} to go to the oscilloscope. The generator keeps running.
6. Read the wave as you learned in {{ ref("scope-first/what-it-shows", "What the grid means") }}.

::: {.callout .safety}
Do not apply any external voltage to the signal generator output port. The generator's signal lead goes on a circuit last
and comes off first. Take it off

- before you change the wiring: switching the output off does not remove the 1 kHz reference from the terminal, unless the
  1 kHz reference setting is off;
- before the instrument is switched on or restarted{% if board.id == "zt706s" %}: for a moment the terminal can then carry a square of about 5 V, whatever the settings say{% endif +%}
  ({{ ref("generator/background", "What happens when you switch the instrument on") }}).

{{ place("own-circuit") }}On a circuit that is not one of ours, first find its one common point. The probes' ground clips and the generator's
ground lead go there. The signal lead goes on its own point, an input that nothing else drives. Switch the circuit on before
the lead goes on, and off only after it is off: an input without its supply can be damaged even by a voltage that it takes
when it runs. Look at the input with the probe first: it must carry no voltage of its own. If you do not know which
point is the common, or do not know that the circuit is separated from mains, stop. See
{{ ref("safety/usb-not-isolated#what-to-do", "What to do") }}.

{% if board.manual.generator_caution %}
The manufacturer's manual says that the oscilloscope input and the generator output share a common ground, so pay attention
to polarity when using them.
{% else %}
The manufacturer's manual for the ZT-703S has no caution about a voltage on this port; its manual for the ZT-706S does. The
ZT-703S manual does say, about the multimeter's serial output, that the ground of this port is the same as the ground of the
oscilloscope probe (page 28): mind which wire is which.
{% endif %}
:::

### When it goes wrong {.checks}

- **The wave does not appear.** Look at the word at the top left of the generator screen. If it reads {{ says("Off") }},
  press {{ key("F4") }} to turn the output on. With the output off, a 1 kHz square on
  the oscilloscope is the reference, not your wave. No square at all with the output off can be
  normal too: {{ ref("generator/background", "The probe reference square wave") }} says when.
- **The top-left word reads {{ says("OUTPUT ERROR") }} or {{ says("NO ACK") }}.** {{ says("OUTPUT ERROR") }} means the
  output has an error. {{ says("NO ACK") }} means the output module did not answer, so the output state is unknown.
- **The wave on the oscilloscope does not match the frequency you set.** Check the time per division first, as in
  {{ ref("scope-first/what-it-shows", "What the grid means") }}. Then check the frequency on the generator screen.

::: {.callout .try}
Make a 1 kHz sine, loop it into channel 1, and count the waves across the grid at the current time per division. Then
change the frequency to 2 kHz on the generator. Count again: there should be about twice as many.
:::
