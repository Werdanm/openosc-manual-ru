{#! sources: docs/WAVEFORM_CLONE.md; docs/AWG.md; src:include/openosc/acquisition/waveform_clone.hpp; src:src/acquisition/waveform_clone.cpp; src:src/application/instruments/clone_keys.cpp; src:src/ui/editors/waveform_clone_properties.cpp; src:src/application/data_actions.cpp; src:src/application/awg_restore.cpp; src:src/generator/output.cpp; src:src/generator/module_output.cpp; src:src/generator/module_wave.cpp:54-69; src:src/generator/module_wave.cpp:152-166; src:include/openosc/ui/editors/scope_actions.hpp; board:observed (generator_sine); locales/en.json; screenshot waveform-clone-1; screenshot waveform-clone-no-period-1 !#}
{#! open: Waveform clone has not been tried on an instrument; the text follows the firmware's source and guide. !#}
**Waveform clone** takes a piece of a signal that the oscilloscope has captured and makes it a repeating wave for the
signal generator. The wave can also be saved as an AWG file ({{ ref("generator/awg", "Arbitrary waveforms from a file") }}).

**When would I use it?** You recorded a sensor's pulse, and you want to feed the same shape into your circuit again and
again without the sensor. The generator's six built-in shapes cannot give it. We have not tried this on an instrument.

::: {.callout .safety}
The replayed wave does **not** have the voltage of the signal you captured. It can be far higher, and can damage a circuit
made for the original. The generator's signal lead stays off the circuit until you have measured the wave. It goes on last
and comes off first.

The probe's ground clip and the generator's **ground** lead go on the circuit's one common point; the generator's **signal**
lead never does. If you do not know which point is the common, or that the circuit is separated from mains, stop. See
{{ ref("safety/usb-not-isolated#what-to-do", "What to do") }}. Do not apply any external voltage to the signal generator
output port.
:::

### Capture the signal

1. Connect the probe and get the whole height of the signal on the grid, in the {{ says("Y-T") }} or {{ says("Y-T+FFT") }}
   view. To repeat one period, show at least two rising edges.
2. Look at the badge at the top left. {{ says("STOP") }} and {{ says("SINGLE") }} mean that the capture is already kept: do
   not press {{ key("HOLD") }}, which would start a new one. With any other word, press {{ key("HOLD") }} to keep it.
3. To pick an exact piece, turn on the time cursors and place A and B on it
   ({{ ref("scope-measure/cursors", "Cursors") }}).
4. Press {{ key("F4") }} to open {{ says("ANALYZE") }}. With cursors on, {{ key("F4") }} selects the cursor card: press
   {{ key("MENU") }} on it.
5. Choose {{ menu("Analyze", "Waveform clone") }} and press {{ key("MENU") }}.

{{ shot("meas-clone", "The Waveform clone panel: the first row gives the points and repeat frequency of the wave made, with its sample rate at the right; the preview at the foot shows a few repeats, with thin lines between them. From the firmware's own screen test.") }}

### Choose what repeats

The first row tells you what was made: the number of **points** (the values that describe one repeat), how often it
repeats, and the rate at which the points are played. {{ key("MENU") }} changes the row you are on.

| Row | Choices |
| --- | --- |
| {{ says("Source") }} | CH1 or CH2. It starts on the selected channel |
| {{ says("Part") }}: {{ says("One period") }} | The choice at first: the cycle nearest the middle of the screen, from one rising crossing of the middle level to the next |
| {{ says("Part") }}: {{ says("Whole screen") }} | All the time in view, zoomed and moved as you see it |
| {{ says("Part") }}: {{ says("Between cursors") }} | The time between A and B. The time cursors must be on |
| {{ says("Level") }} | 100 % at first, 75 %, 50 % or 25 % of the generator's range |
| {{ says("Invert") }} | On turns the wave upside down |

{% if board.id == "zt703s" %}
The wave has from 2 to 1024 points.
{% endif %}{% if board.id == "zt706s" %}
The wave has from 20 to 255 points, and each is sent to the generator module as one of 256 steps.
{% endif +%}
A long piece is averaged down into the points, so a narrow spike can be lost or rounded. A shorter piece keeps more detail.

The clone is made from the input without the channel's {{ says("Filter") }}. New captures do not change the preview. Changing
{{ says("Source") }} or {{ says("Part") }} reads a capture again, and {{ says("Take the newest record") }} does so on demand.

### How high the output goes

{{ place("how-high") }}The voltage and the steady (DC) level are **not** copied. Even for a tiny signal, the lowest point becomes the
generator's lowest output and the highest point its highest. {{ says("Level") }} shrinks the wave about its middle, not
towards 0 V. The generator's own level or amplitude setting does not change an arbitrary wave.

{% if board.id == "zt703s" %}
By the generator's default {{ ref("generator/level-dac", "Full scale") }} setting, 100 % runs from 0 V to
about 2.5 V, and 25 % from about 1.0 V to 1.6 V. These are estimates: measure your own.
{% endif %}{% if board.id == "zt706s" %}
At 100 % the highest point is the generator module's largest number, 255. The built-in 1 kHz sine at the highest amplitude
reaches only 198, and on one instrument we measured it as {{ board.observed.generator_sine.peak_to_peak }} peak to peak,
from {{ board.observed.generator_sine.lowest }} up. In proportion, a clone would reach about 7 V at 100 %, and lie between
about 2.6 V and 4.4 V at 25 %. That is calculated: measure your own.
{% endif +%}

If your circuit takes less, choose a lower {{ says("Level") }} **before** you send: measuring the output starts the
oscilloscope again, and the capture is gone. If 25 % is still too much, put a divider of two resistors in between
({{ ref("practice/divider", "A voltage divider") }}).

### Send it to the generator

1. Take the generator's signal lead off your circuit. If the output is on, the new wave comes out at once.
2. Choose {{ says("Send to generator") }} and press {{ key("MENU") }}.
3. If the output is on, the screen asks {{ says("Change live output?") }}, with {{ says("Cancel") }} selected. To go
   ahead, move down to {{ says("Send to generator") }} and press {{ key("MENU") }}.
4. A message confirms it: {{ says("Sent to the generator: {points} points at {frequency}") }}, or
   {{ says("Sent: {points} points at {frequency}. Output is off: turn it on in GEN") }}. The braces stand for your
   numbers.
5. To keep the wave after a restart, save it now, before you leave the panel: see "Keep it as a file" below.

### Measure the output

1. Take the probe off the circuit, its tip first and then its ground clip. Hook the tip onto the generator's signal
   terminal, as in {{ ref("generator/what-for", "Feed the signal into the oscilloscope") }}.
2. Hold {{ key("MODE") }} for the generator screen. If the word at the top left is {{ says("Off") }}, press {{ key("F4") }},
   {{ says("Output") }}.
3. Tap {{ key("MODE") }} to go back to the oscilloscope. Press {{ key("F1") }} until the card names the probe's channel, then
   {{ key("MENU") }}. Check {{ says("Coupling") }} {{ says("DC") }}, {{ says("Type") }} {{ says("Voltage") }},
   {{ says("Probe") }} the same as the switch on the probe, and {{ says("Filter") }} {{ says("Off") }}. Press {{ key("F4") }}.
4. Press {{ key("F3") }} until the card reads {{ says("AUTO") }}. If the badge at the top left still reads {{ says("STOP") }}
   or {{ says("SINGLE") }}, press {{ key("HOLD") }}. It must read {{ says("TRIG'D") }},
   {{ says("AUTO") }} or {{ says("ROLL") }}: with any other word you are looking at an old picture, perhaps the sensor's.
5. Choose the volts per division so that the whole wave stands on the grid. Read its shape, its frequency, and its lowest and
   highest voltage. If your circuit does not take both, capture the signal again and send it with a lower
   {{ says("Level") }}, or use a divider.

### Connect it to your circuit

1. Take the probe off the terminal and leave the output on: with it off, the terminal carries the
   {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}, unless that is switched off.
2. Switch the circuit off. Take the sensor, or whatever else drives the input, off it. Fix a short insulated wire to the
   input, its bare end clear of everything: a clip that slips on a running board can join two points.
3. Put the generator's ground lead on the circuit's common. The far end of its signal lead touches nothing yet.
4. Switch the circuit on. While a circuit has no supply, its input can be damaged even by a voltage that it takes when it
   runs. Now touch the probe's tip to the free end of the wire, with its ground clip on the common and the channel on DC
   coupling. The trace must lie on the channel's zero. If it does not, the circuit puts a voltage there that would go into the
   generator: leave the signal lead off.
5. Take the probe off the wire. Last, clip the signal lead to the free end of the wire.
6. When you finish, take the signal lead off first. Then switch the circuit off.

### Keep it as a file

Choose {{ says("Save as AWG file") }}. The file goes into `/openosc/AWG`, named like `CLONE001_200000Sps.csv`: a number, then
the rate. The screen says {{ says("Saved {name} in /openosc/AWG") }}.

A restart loses an unsaved wave, and sending also drops the file you had loaded before. **Send first, then save**, without
leaving the panel or changing a row in between: the generator then loads the file again at start-up. A file saved in any
other way must be loaded by hand: {{ ref("generator/awg", "Play the file") }}. Take the generator's signal lead off the
circuit before a restart ({{ ref("generator/background", "What happens when you switch the instrument on") }}).

### What can go wrong {.checks}

The instrument refuses with a message:

| Message | What to do |
| --- | --- |
| {{ says("Switch to Y-T or Y-T + FFT") }} | Change {{ says("View") }} first |
| {{ says("No record: capture a signal first") }} | Let the oscilloscope capture one |
| {{ says("Not in Roll: use Y-T") }} | Shorten the time per division until Roll ends |
| {{ says("CH1 is off") }} or {{ says("CH2 is off") }} | Switch it on, or change {{ says("Source") }} |
| {{ says("Flat signal: nothing to clone") }} | Check the source and the volts per division |
| {{ says("No whole period: lengthen the time/div") }}, or {{ says("No whole period on screen") }} | Show more cycles, or choose another {{ says("Part") }} |
| {{ says("Too fast for the generator: lengthen the time/div") }} | Take a longer piece |
| {{ says("Too slow for the generator: shorten the time/div") }} | Take a shorter piece |
| {{ says("Turn the time cursors on first (Analyze > Cursors)") }} | Press {{ key("F4") }}, turn them on, then open the panel again |
| {{ says("Not loaded: waveform memory or rate unavailable") }} | Wait for a running Bode sweep or zero calibration to end, then send again |
| {{ says("AWG memory in use over USB") }} | Let the computer finish its upload |
{% if board.id == "zt703s" %}
| {{ says("Turn the output off or select AWG first") }} | Turn the generator's output off, then send |
| {{ says("Take the newest record") }} | The clock setting changed: choose that row, then send |
{% endif %}
| {{ says("Could not save: the disk is not writable") }} | See {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }} |

{{ shot("meas-clone-no-period", "The panel when the screen holds no whole period: the message takes the first row, and where the preview belongs the panel says that no AWG waveform is loaded.") }}

With no message:

- **The wave looks ragged at the joint.** The piece did not start and end at the same height. Use {{ says("One period") }},
  or move the cursors.
{% if board.id == "zt703s" %}
- **There is no Waveform clone row.** A ZT-703S whose processor was changed to a GD32H737 makes square waves only
  ({{ ref("mods/gd32", "GD32H737 processor") }}).
{% endif %}
