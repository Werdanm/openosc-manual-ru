{#! sources: wiki:Multimeter; src:src/measurement/dmm/ranges.cpp; src:src/application/instruments/meter_keys.cpp; zoyi:specifications (ZT-706S manual, PDF p36; ZT-703S manual, PDF p36); zoyi:voltage; docs/DMM_CURRENT_CLAMP.md; wiki:USB-and-Remote-Mode; screenshots dmm-millivolts !#}
**Millivolts** is the same voltage measurement on a finer scale. A millivolt is a thousandth of a volt, written
mV. A small signal, such as the output of a sensor or the voltage from a thermocouple wire, is often a few
millivolts or a few tens of millivolts. On a volt range the same signal shows with fewer digits. On the millivolt
range it shows more of them.

**You need:** the {{ board.label }}, the red and the black test lead, and a small voltage source. A battery is the
place to start, with two resistors, 10 kΩ and 100 Ω, added as the exercise at the end describes.

### Why a separate function

The meter shows a reading in steps, and each step is the smallest change it can show. The millivolt range has
finer steps than the volt range, so a small signal keeps its digits. The manufacturer's manual gives the steps for
each range: {% if board.id == "zt706s" %}on the ZT-706S the smallest step is 0.001 mV on the 66.000 mV range, and 0.01 mV
on the 660.00 mV range (manufacturer's manual, page 32){% else %}on the ZT-703S the smallest step is 0.001 mV on the 25.000 mV range,
and 0.01 mV on the 250.00 mV range (manufacturer's manual, page 32){% endif %}. You do not need these figures to use the
function: the meter chooses the range for you.

### When you would use it

Use millivolts when a reading on the volt range is too small to read well. Sensors, small signals and the output
of a thermocouple are common examples. The thermocouple is also a way to measure temperature. That is why the
temperature function sits on the same key, as described in {{ ref("dmm-functions/temperature", "Temperature") }}.

### How to measure

1. Switch the instrument on. If the screen shows a grid with waveforms, press {{ key("MODE") }} once to get the
   multimeter.
2. Plug the black lead into the jack marked **COM**, and the red lead into the **V** jack. The screen shows
   {{ says("COM+V") }} at the top.
3. Press {{ key("F1") }} for voltage: on a current function, {{ key("F4") }} would select milliamps. Then press {{ key("F4") }} until
   three things are right: the top left reads {{ says("DC") }}, the unit beside the number is mV, and the hint at the top reads
   {{ says("COM+V") }}. Each press moves to the next function of the group. DC alone is not enough: the current functions show it too. If the unit is A, mA or kA although the red lead is in the V jack, a current clamp
   scale is set, and no press of a key brings back the millivolts: set {{ row_path("panel/meter/measurement/meter-current-clamp") }} to {{ says("Off") }}
   ({{ ref("dmm-functions/clamp", "Current with a clamp") }}).
4. Is a USB cable plugged into the instrument? Unplug it now, while the leads touch nothing: the USB port is not isolated from the
   inputs ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).
5. Connect the black probe to the negative or ground point of the signal first, then touch the red probe to the positive point.
6. Read the large number. Its unit is at the top right: mV. Then take the red probe off the signal first, and the black one after it.

{{ shot("dmm-millivolts", "DC millivolts: the reading is 123.42 mV. The mV function is highlighted at the bottom right, and the label beside AUTO shows the top of the range in use.") }}

The lowest, highest and average values appear under the reading, as for other voltage functions. They are useful
here: a small signal often wobbles, and the {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }} show how far.

### The two ranges

On the {{ board.label }} the millivolt ranges are:

{% if board.id == "zt706s" %}
66.000 mV and 660.00 mV (manufacturer's manual, page 32).
{% else %}
25.000 mV and 250.00 mV (manufacturer's manual, page 32).
{% endif %}

The meter chooses between them. If the signal grows past the top of the range it is on, the meter moves to the
next one.

### AC millivolts

From DC millivolts, press {{ key("F4") }} again to go to AC millivolts. The top left then shows {{ says("AC") }}, and the reading
is the RMS value of the AC signal, as explained in {{ ref("dmm-functions/ac-voltage", "AC voltage") }}. Use this
function only for small AC signals. Mains and anything connected to it are covered in the safety chapter, and are
not for this function.

### The third press

{{ place("third") }}From AC millivolts, the next press of {{ key("F4") }}, the third in the group's own order, goes to the temperature, but only while the F4 Temperature row is on
(see {{ ref("dmm-tools/function-keys", "What F2 and F4 offer") }}) and, with a thermocouple, the junction is set. With a
platinum sensor chosen, no junction is needed ({{ ref("dmm-functions/platinum", "Temperature with a platinum sensor") }}). The temperature uses the junction set in the
Temperature page, which holds the manual junction in its own row. The temperature section explains the junction and the probe.

::: {.callout .jargon}
**Volt** is the unit of voltage. **Milli** means one thousandth: 1 V is 1000 mV, and 0.1234 V is 123.4 mV.
:::

### What can go wrong {.checks}

- **The digits move about.** A millivolt range shows small changes, so a loose probe, a nearby motor or a cable
  picking up interference can make them move. Hold the probes still, and move the cable away from anything
  electrical.
- **The reading is zero but the signal should be there.** Check that the signal is connected to the probes and
  that the function is millivolts, not a current function. The top left and the jack hint tell you which. The badge must read
  {{ says("LIVE") }} and nothing more: a held or a relative reading can stand at zero. DC millivolts also shows an alternating signal as
  nearly nothing: read it on AC millivolts too.
- **{{ says("OL") }} on the screen.** The signal is bigger than the range you are on can show. Take the red probe off first, then the
  black one. In {{ says("AUTO") }} the meter has already tried its larger range: measure the signal on the volt function instead, as in {{ ref("dmm-functions/dc-voltage", "DC voltage") }}.

::: {.callout .try}
If the meter is showing another function, select DC volts. Measure the battery first, with the three checks in
{{ ref("dmm-first/battery#check", "Measure a battery") }}. Then lift both probes, disconnect the battery, put a 10 kΩ resistor and a 100 Ω resistor in series
across its terminals, and connect the battery again last. With both probes still lifted, select millivolts with the three checks of step
3, connect the black lead first and then the red across the 100 Ω resistor only, and read it. That is a small share of the battery's voltage. The second reading is a small fraction of the first, and the
millivolt range shows its digits. Write down which function you used for each reading.
:::

For the rest of the voltage functions, see {{ ref("dmm-functions/dc-voltage", "DC voltage") }} and
{{ ref("dmm-functions/ac-voltage", "AC voltage") }}.
