{#! sources: wiki:Signal-Generator; wiki:Controls; docs/AWG.md; src:include/openosc/generator/waveform.hpp (referenceSettings); src:src/ui/application_view.cpp; src:include/openosc/generator/module_output.hpp; src:src/generator/module_output.cpp; src:include/openosc/generator/module_link.hpp; src:src/instrument/data_access.cpp; src:src/instrument/poll.cpp; src:src/ui/screens/generator_screen.cpp; locales/en.json; release:v0.23.12; src:include/openosc/board/zt706s.hpp; board:inside; board:observed (probe_reference); src:src/acquisition/frontend.cpp; screenshot generator-on-scope !#}
{#! open: ZT-706S: the module's own square as its supply comes on at start-up is from a comment in the source; it was not looked for on an instrument. !#}
The generator does not stop when you leave its screen. Its output keeps running while you use the oscilloscope or
the multimeter, so a signal can be going out while you look at something else. Here is how to tell whether it is
running, and what happens when the instrument starts.

{% if board.id == "zt706s" %}
On a ZT-706S the signals come from the generator module, a circuit of its own inside the case. The firmware keeps
the module's supply on while you use the multimeter as well as the oscilloscope. {{ says("Off") }} means that your
signal is not sent. It does not mean that the module is without power.

{% endif %}

**What it is for.** Keeping a test signal going while you measure with the other screens, and knowing when it is on.

**When would I use it?** You are testing a circuit with the generator and you switch to the oscilloscope to watch
the result. Or you have finished and want to connect something else: unclip the generator's signal lead first.
Switching the output off is not enough: the 1 kHz reference can still be on the terminal, as explained below.
Which lead goes where on a circuit that is not one of ours, and when to stop, is in
{{ ref("safety/usb-not-isolated#what-to-do", "What to do") }}.

{{ shot("generator-on-scope", "The oscilloscope screen with a small orange sine symbol in the top bar, just left of the memory label. It shows the generator output is on.") }}

### Tell whether the output is on

The output has three signs:

- On the generator screen, the word at the top left reads {{ says("Off") }} or {{ says("On") }}. The word follows the
  display language you chose in {{ menu("Settings", "Language") }}.
- On the oscilloscope screen, a small orange sine symbol appears in the top bar while the generator output is on. It
  sits just left of the memory label. When the output is off, the symbol is not there. The symbol shows only your
  output. It does not show the 1 kHz reference, which can be on the terminal while the output is off.
- On the grid of the oscilloscope, at the top right, a line such as **GEN Square 10kHz** gives the shape and the frequency
  while the output is on. To keep that part of the grid free, set {{ menu("Analyze", "Display", "Generator details") }} to
  {{ says("Off") }}. The symbol in the top bar stays.

To turn the output on or off:

1. Hold {{ key("MODE") }} to open the generator screen.
2. Press {{ key("F4") }}; {{ key("HOLD") }} does the same. The word at the top left changes between {{ says("Off") }} and {{ says("On") }}.
3. Tap {{ key("MODE") }} to go back to the oscilloscope. The sine symbol is there while the output is on.

### What happens when you switch the instrument on

The output is off after you switch the instrument on, unless you change
{{ menu("Settings", "Device", "Power", "Generator", "Generator at startup") }}. Its default is
{{ default("settings/device/power/generator/generator-at-startup") }}.

- **{{ says("Off") }}** leaves your signal off. The 1 kHz reference, described below, still comes on with the oscilloscope.
- **{{ says("Restore last") }}** turns the output on again if you last switched it on before you turned the
  instrument off. Your wave is then on the terminal from the start. An Arbitrary waveform loaded from a file comes back
  only when the file passes its check: see
  {{ ref("generator/awg", "Your own waveforms") }}. A wave cloned from the oscilloscope comes back only if you saved it as
  a file straight after sending it, or loaded that file later: see {{ ref("scope-measure/waveform-clone", "Waveform clone") }}.

{% if board.id == "zt706s" %}
The module also has a square wave of its own: 1 kHz at about 5 V. By our reading of the firmware's source, the module plays
it at every start, a restart included, from the moment its supply comes on until it takes a message from the processor. So
for a moment this square can be on the terminal, whichever of the two settings you chose. We have not looked for it on an
instrument: the 5 V is the source's figure. Changing between the oscilloscope and the multimeter does not bring it, and
neither does switching the output off or on.

{% endif %}
So **unclip the generator's signal lead from the circuit before every start**, a restart included, whatever that row says.
Clip it on again, last, when the instrument has started{% if board.id == "zt706s" %} and the word at the top left of the generator
screen reads {{ says("Off") }} or {{ says("On") }}: the module has then taken its first message, and its own square is over.
While the word is {{ says("SENDING") }}, wait. With {{ says("NO ACK") }}, the square may still be there:
{{ ref("faults/generator", "The generator") }}{% endif %}.

### The probe reference square wave

While the oscilloscope is in use and the generator output is off, the instrument puts a 1 kHz square on the generator's
signal terminal, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. It is
there so that you can check a probe, as in {{ ref("scope-first/first-signal", "Put a signal on the screen") }}, and it is
not the wave you set. The oscilloscope still counts as in use on the generator screen that you opened from it: by our reading
of the source, the square is on the terminal as soon as you switch your own output off there. In
{{ ref("computer/remote#parallel", "parallel mode") }}, which only a program on a computer turns on, the oscilloscope counts as
in use with the multimeter on the screen too.

A zero or gain calibration stops both your signal and the square. When it is over, your output stays off, and the square
can come back.

A 1 kHz square on the terminal while the generator screen reads {{ says("Off") }} is this reference, not a fault. No
square at all with the output off is normal when the reference setting is off, the oscilloscope is not in use, or a zero or
gain calibration runs.
{% if board.id == "zt703s" %}
It is normal, too, while the multimeter's serial output is on, which uses the same port.
On the ZT-703S the square wave is made by the timer as PWM, at 1 kHz and 50 % duty, and it comes out of the signal generator
output port.
{% endif %}
{% if board.id == "zt706s" %}
{% if board.generator_terminals is defined %}
On the ZT-706S this is the firmware's reference square wave, sent out of the signal terminal under the GEN cover, {{ board.generator_terminals.signal }}. Its nominal height is 3.0 V. On one ZT-706S we once read about {{ board.observed.probe_reference.peak_to_peak }} peak to peak at {{ board.observed.probe_reference.frequency }}, with the generator output off.
{% else %}
On the ZT-706S this is the firmware's reference square wave, sent out of the signal generator output port (marked **{{ board.markings.generator }}**). Its nominal height is 3.0 V. On one ZT-706S we once read about {{ board.observed.probe_reference.peak_to_peak }} peak to peak at {{ board.observed.probe_reference.frequency }}, with the generator output off.
{% endif %}
{% endif %}

{% if board.id == "zt703s" %}
### The sample rate with the DAC

While the generator streams from its DAC, the highest sample rate of the oscilloscope is halved. The oscilloscope
shows the note {{ says("GEN on DAC: Scope max sample rate /2 while it runs") }} while this is so.
{% endif %}

### When it goes wrong {.checks}

- **A square wave is still on the output after you switched the output off.** At 1 kHz, that is the reference described
  above, not your signal. The sine symbol in the top bar being gone shows only that your signal is off. Unclip the
  generator's signal lead before you change the circuit.
- **The output is on after you switched the instrument on.** Check {{ menu("Settings", "Device", "Power", "Generator", "Generator at startup") }}.
  It may be set to {{ says("Restore last") }}.

::: {.callout .try}
Turn the output on, tap {{ key("MODE") }} to see the oscilloscope, and find the sine symbol in the top bar. Then hold
{{ key("MODE") }} to go back to the generator, press {{ key("F4") }} to turn the output off, and tap
{{ key("MODE") }} again. The symbol should be gone.
:::
