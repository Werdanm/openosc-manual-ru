{#! sources: docs/PLUGINS.md; wiki:Plugins; src:sdk/plugins/examples/pressure/plugin.json; src:sdk/plugins/examples/ntc/plugin.json; src:sdk/plugins/examples/continuity/plugin.json; src:sdk/plugins/examples/continuity/continuity.c; src:sdk/plugins/examples/tubes/plugin.json; src:sdk/plugins/examples/map/plugin.json; src:sdk/plugins/examples/map/map.c; src:sdk/plugins/examples/mask/plugin.json; src:sdk/plugins/examples/mask/mask.c; src:sdk/plugins/examples/colour/plugin.json; src:sdk/plugins/examples/colour/colour.c; src:sdk/plugins/examples/cvbs/plugin.json; src:sdk/plugins/examples/cvbs/cvbs.c; src:sdk/plugins/examples/bars/plugin.json; src:sdk/plugins/examples/bars/bars.c; src:sdk/plugins/examples/harmonics/plugin.json; src:sdk/plugins/examples/harmonics/harmonics.c; src:src/application/instruments/plugins.cpp; src:include/openosc/acquisition/sample_plan.hpp; src:include/openosc/application/plugin_capture.hpp; src:src/generator/module_wave.cpp !#}
{#! open: The ten example plugins: none has been run on an instrument of ours. Their descriptions follow their source and the project's guide. !#}
The project gives ten examples. Each goes onto the instrument as in
{{ ref("plugins/run", "Put a plugin on the instrument and run it") }}. The names of their settings below are as the
panel shows them. **We have not tried any of them on an instrument.**

### For the multimeter

**PRESSURE.OPL**, for a pressure sensor whose voltage rises in equal steps with the pressure (a linear one).
Needs DC volts. Shows bar. Its four settings are the sensor's lowest and highest voltage and the pressure at each.

**NTC.OPL**, for an NTC **thermistor**: the kind whose resistance falls as it warms. Needs the resistance function, with the
part out of its circuit. Shows the temperature in °C. `R at 25C kohm` is the part's resistance at 25 °C, in thousands of
ohms; `Beta K` is the figure from its data sheet that says how steeply it changes; `Offset C` is added to the result.
With 10 and 3950, a reading of 10 kΩ gives 25.0 °C.

**CONTINUITY.OPL**, for testing wiring when you cannot hear the beep. Needs the continuity function, with the
circuit switched off and no voltage left in it: {{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}.
While the resistance is below `Threshold ohm`, the screen changes. `Signal 0-3` picks how: 0 not at all, 1 a yellow
screen, 2 a white screen, 3 a yellow band at the top. It follows the live resistance even under HOLD, and may come a little
after the beep.

**TUBES.OPL**, for looks. It draws the digits of the main reading as glowing wires, like old numbered lamps. `Glow %` sets
the glow and `Unlit wires %` how brightly the dark wires show. The instrument still draws the signs, the point and the
unit.

### For the oscilloscope

Get a steady trace first. Then choose and enable the plugin and choose {{ says("View") }}. The picture opens over the
panel, with up to two numbers and a line of text. {{ key("HOLD") }} freezes the capture. {{ key("F1") }} picks one of
the settings and the arrows change it. {{ key("F2") }} switches between {{ says("Full") }} and {{ says("Fit") }}.
{{ key("F3") }} is for plugins that use it. {{ key("F4") }} goes one step back, and {{ key("MENU") }} returns to the
panel. A **record** is one capture.

**MAP.OPL**, for seeing how a repeating signal drifts. It cuts a record into equal slices of time and draws each as a row.
`Row ms, 0 auto` and `Row plus us` set the time of a row; `Low V` and `High V, 0 all` the range of voltage shown;
`Records` set to 1 draws one row per capture, newest at the bottom; `Align trigger` set to 1 lines the rows up.

**MASK.OPL**, for checking that a signal stays like a good one. The first complete capture becomes the reference. It counts
PASS and FAIL; samples inside the allowed band are white, outside red. `Above codes` and `Below codes` widen the band up
and down, in the 256 steps the instrument measures voltage in; `Early columns` and `Late columns` widen it sideways.
`Use REF` set to 1 takes the {{ ref("scope-measure/xy-reference", "reference trace") }} on the screen instead. `Interval s`, `Stop at count` and `No signal s` set the pace, the end and the
alarm for a missing signal. `HOLD on fail`, `Log 1bad 2all`, `Save 1R 2C 3P` (RAW, CSV or PNG) and `Save limit` choose
what it does by itself, after {{ says("Allow actions") }}. {{ key("F3") }} learns a new reference.

**COLOUR.OPL**, for **composite video**: a whole picture sent down one wire, as old cameras and players do. Probe only
their video output socket, never a point inside a television or anything on the mains. It needs 6 to 36 million samples a
second; below about 9 (NTSC) or 11 (PAL) the picture is grey. Its `Capture` row offers two temporary settings,
`512K, 2 ms/div` for one picture and `512K, 500 us/div` for detail. Yours come back when you leave the plugin. If the
capture is held, press {{ key("HOLD") }} to let the change take place. The setting
for detail switches the other channel off and takes the probe to be at 1X, so set the probe's switch to 1X. When you
have left the plugin, take the probe off and set its switch to match the channel's {{ says("Probe") }} row again.
{{ key("F3") }} steps through grey, fast colour and high quality. Its settings choose that, the colour system (automatic,
PAL, NTSC, SECAM), brightness, contrast, colour, hue, NTSC's black level, a shift to the side, and which numbers are
shown. With `0No 1Log 2Hold` at 1 it logs every picture; at 2 it holds and logs a capture whose picture is lost. Both need
{{ says("Allow actions") }}.

**CVBS.OPL**, a simpler grey preview of composite video, on CH1 only. It needs 6 to 30 million samples a second and a
record of at least 22 ms, both at once. By the firmware's sums, these settings give about 10 million a second for 50 ms:
an {{ says("Edge") }} trigger, CH2 off, 5 ms per division, and in {{ menu("Analyze", "Acquisition") }},
{{ says("Record memory") }} at 512K and {{ says("Deep memory") }} at {{ says("Higher sample rate") }}. `H` is the line
rate. `V` is the **field rate**, about 50 or 60 a second. Most old video sends a picture in two halves, called fields:
every other line, then the lines between. That makes 25 or 30 whole pictures. `V` needs a record with two field starts,
and one of 41 ms always has them. `0Auto 1PAL 2NT` picks the television standard.

### For the generator

These two work out one repeat of a shape. Turn the generator's output **off**. In the panel, enable the plugin, highlight
{{ says("Send to generator") }} and press {{ key("MENU") }} on the instrument. The shape is loaded as
{{ says("Arbitrary") }} and the output stays off.
{% if board.id == "zt703s" %}
On a converted ZT-703S this row is called {{ says("Arbitrary") }} and only shows the number of points: that generator cannot
play the shape ({{ ref("mods/gd32", "Another processor: the GD32H737") }}).
{% endif +%}

The height follows `Level %` in BARS and `Amplitude %` in HARMONICS, not the generator's own level or amplitude. By our sums
100 % is about {% if board.id == "zt706s" %}7 V, and the 40 % of BARS about 2.8 V{% else %}2.5 V, and the 40 % of BARS about 1 V{% endif +%}
({{ ref("scope-measure/waveform-clone#how-high", "How high the output goes") }}). So measure first:

1. With no circuit connected, turn the output on and look at the height and the frequency on the oscilloscope.
2. Turn the output off. The 1 kHz reference{% if board.id == "zt706s" %}, nominally 3.0 V high,{% endif %} can then be on the terminal: for an input that takes
   less, switch it off too ({{ ref("generator/background", "The probe reference square wave") }}).
3. Connect the generator's ground lead to the circuit's common point, and its signal lead last, on a circuit that is switched on:
   {{ ref("generator/what-for#own-circuit", "On a circuit that is not one of ours") }}. Turn the output on.

**BARS.OPL** makes one repeating line of black-and-white video to test a video input or a decoder. `0PAL 1NTSC` picks the
standard; `Pattern 0..3` grey steps, a ramp, bursts or white; `Level %` the size; `NTSC setup IRE` NTSC's black level.
It has no colour and does not make a whole picture. A video input expects 1 V from the lowest to the highest point, and
loads the output with 75 Ω. We do not know how far that pulls this generator down. So set `Level %` for 1 V with nothing
connected, and look again with the input connected. If it is lower there, raise `Level %` until it is 1 V: output off, set
the number, send, output on.

**HARMONICS.OPL** makes a sine with one **harmonic** added: a second, weaker sine a whole number of times as fast.
`Harmonic` is that number, `Level %` its strength, `Amplitude %` the size of the whole and `Points` how finely the shape
is drawn. The instrument uses no more points than its generator takes.
