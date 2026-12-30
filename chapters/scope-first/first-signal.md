{#! sources: wiki:Oscilloscope; wiki:Signal-Generator; wiki:Controls; zoyi:generator (ZT-706S manual, PDF p25); zoyi:generator (ZT-703S manual, PDF p7, PDF p24); zoyi:serial-output (ZT-703S manual, PDF p32); src:include/openosc/generator/module_output.hpp; release:v0.23.12; screenshot scope-first-look; board:markings !#}
The first thing to see on the screen should be a signal you already know. A square wave is the easiest
shape to recognise: it jumps between two levels and stays on each level for a while. If the screen shows
one, the signal gets all the way through the probe and the channel to the screen.

**What it is for.** Checking that the whole chain works, from the probe tip to the picture, before you
measure anything you care about.

**When would I use it?** Right after you unpack the instrument, and again whenever a picture looks wrong
and you want to know whether the instrument or your circuit is at fault.

{{ shot("scope-first-look", "The oscilloscope with a sine wave on channel 1 (yellow) and a square wave on channel 2 (blue). A square wave on your screen looks like the blue trace.") }}

{% if board.id == "zt703s" %}
### The ZT-703S test signal

While the generator output is {{ says("Off") }}, the oscilloscope screen drives the signal generator output port with a 1 kHz square wave, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. It is the signal used to adjust the X10 probes. The port is on the right-hand side of the instrument, below the USB interface (manufacturer's manual, page 3). After you switch the instrument on, the generator
output is off by default. It comes on again only if **Generator at startup** is set to {{ says("Restore last") }}
and the output was on when you last switched the instrument off.

1. Switch the instrument on. Hold {{ key("MODE") }} for about one second to open the generator screen. Check that
   the output reads {{ says("Off") }}, and leave it off. Tap {{ key("MODE") }} to go back to the oscilloscope.
2. Connect the probe to the **CH1** input.
3. Lay the probe's ground clip where it touches nothing metal, away from the output port. This check does not need
   it: inside the instrument the probe's ground is already joined to the ground of the port
   ({{ ref("tour/jacks", "Jacks and connectors") }}). On the port's signal terminal, the clip would short the square
   wave to ground.
4. Connect the probe's tip to the signal terminal. {{ ref("tour/jacks", "The signal generator output") }} shows which of the
   two it is.
5. Read the picture. A square wave jumps between two flat levels. Count the divisions between the levels
   as you learned in {{ ref("scope-first/what-it-shows", "What the grid means") }}.

::: {.callout}
The voltage at the signal generator output port has not been measured. Do not assume a size for it.
:::
{% endif %}

{% if board.id == "zt706s" %}
### The ZT-706S test signal

{{ board.status }}

The ZT-706S has its own 1 kHz square wave for probe checks. It comes out of the signal terminal,
{{ board.generator_terminals.signal }}. The two bare terminals sit under the rubber cover marked
**{{ board.markings.generator }}** and USB. The square wave is there while the generator output is {{ says("Off") }} and the
oscilloscope is the screen in use, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off.
By the firmware's source, its height from the lower level to the upper one is nominally 3.0 V.
The OpenOSC maintainer tested this on a ZT-703S. We have seen it twice on a ZT-706S. Once the screen read
{{ board.observed.probe_reference.screen_read }}, with the probe's switch at {{ board.observed.probe_reference.probe_switch }} and the channel set to {{ board.observed.probe_reference.channel_setting }}: that means
{{ board.observed.probe_reference.peak_to_peak }} at the terminal. The other time, with the channel at 10:1, the {{ says("Vpp") }} readout showed
{{ board.observed.probe_reference.readout_peak_to_peak }}: it includes the short spikes on the edges. To judge the height, count the
divisions between the two flat levels.

1. Hold {{ key("MODE") }} for about one second to open the generator screen. Check that the output reads {{ says("Off") }},
   and leave it off.
2. Tap {{ key("MODE") }} to go back to the oscilloscope screen.
3. Connect the probe to the **CH1** input.
4. Lay the probe's ground clip where it touches nothing metal, away from the two terminals. This check does not need
   it: inside the instrument the probe's ground is already joined to the generator's ground
   ({{ ref("tour/jacks", "Jacks and connectors") }}). On the signal terminal, the clip would short the square wave to
   ground.
5. Hook the probe's tip onto the signal terminal. The probe's hook fits it.
6. Read the picture. A square wave jumps between two flat levels. Count the divisions between the levels as
   you learned in {{ ref("scope-first/what-it-shows", "What the grid means") }}.

For other signals, such as a sine wave or a square wave at another frequency, set the generator yourself, as
described in {{ ref("generator/what-for", "What a signal generator is for") }}.

{% endif %}

::: {.callout .safety}
Do not apply any external voltage to the signal generator output port.
With the output OFF, the 1 kHz square can still be on the generator output while the oscilloscope is in use. Disconnect the probe or lead from the output before you change the wiring or connect another circuit. Switching the output off is not enough.
{% if board.id == "zt706s" %}
Take it off before you switch the instrument on or restart it, too: for a moment the terminal can then carry a square of
about 5 V, whatever the settings say ({{ ref("generator/background", "Keeping the output on") }}).
{% endif %}
{% if board.manual.generator_caution %}
The manufacturer's manual says that the oscilloscope input and the generator output share a common ground, so pay attention
to polarity when using them.
{% else %}
The manufacturer's manual for the ZT-703S says, about the multimeter's serial output, that the ground of this port is the same as the ground of the
oscilloscope probe (page 28): mind which wire is which.
{% endif %}
:::

### When it goes wrong

- **The screen shows a flat line.** The probe is not reaching the signal, or the scale is too large for
  it. Check the connections first. Then change the scale as shown in
  {{ ref("scope-first/what-it-shows", "What the grid means") }}. A 1 kHz square with the output off is the reference, not a
  fault. No square with the output off is normal when the {{ says("1 kHz reference") }} setting is off, the oscilloscope is
  not the instrument in use, {% if board.id == "zt703s" %}a zero or gain calibration is running, or the multimeter's serial output is on{% else %}or a zero or gain calibration is running{% endif %}: see
  {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}.
- **The square wave looks rounded or has a bump at each corner.** The probe may not be adjusted to the
  channel, or a filter is set on the channel. {{ ref("scope-first/probe", "Compensate the probe") }} deals with both.
- **The screen shows the multimeter.** Press {{ key("MODE") }} to switch to the oscilloscope.

::: {.callout .try}
Once you see the square wave, press {{ key("HOLD") }} to freeze it. Count the divisions across one full
wave. Press {{ key("HOLD") }} again to let the picture move on.
:::
