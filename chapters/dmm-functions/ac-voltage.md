{#! sources: board:observed.ac_volts_leads_open; board:manual.caution_ac; wiki:Multimeter; src:src/measurement/dmm/ranges.cpp; src:src/measurement/dmm/function.cpp; src:include/openosc/measurement/dmm/function.hpp; src:src/ui/components/meter_summary.cpp; release:v0.23.11; src:src/ui/screens/meter_screen.cpp; src:src/measurement/dmm/decoder.cpp; zoyi:specifications (ZT-706S manual, PDF pp35-36; ZT-703S manual, PDF pp35-36); zoyi:voltage; zoyi:measurement; docs/DMM_CURRENT_CLAMP.md; wiki:USB-and-Remote-Mode; screenshots dmm-ac-volts !#}
**AC voltage** measures a voltage that keeps changing direction, many times every second. The mains supply in a
house is AC, and so is the output of many transformers and adapters. "AC" is short for alternating current.

**You need:** the {{ board.label }}, the red and the black test lead, and a low-voltage AC source whose voltage is
written on its label.

::: {.callout .safety}
Do not measure mains, or anything connected to mains. This manual teaches on low-voltage sources only. Read
{{ ref("safety/mains", "Mains electricity") }} and {{ ref("safety/limits", "What the inputs can take") }} before you
connect the leads to anything. Keep your fingers behind the protective collar of the test probe.
:::

### When you would use it

Use AC voltage to check a low-voltage AC source, such as the output of a small transformer.

::: {.callout .safety}
Use only an AC source that you know is isolated from mains, with an undamaged case and cable. Its label says what the output
is meant to give; it does not show that the output is separated from mains. Take a plain transformer, whose output has the mains
frequency, 50 Hz or 60 Hz, and whose label says 12 V AC or less. A supply for 12 V lamps is often
electronic instead: its output changes too fast for this meter. The label gives the voltage at full load. With only the meter connected, a small transformer gives more, so one marked 24 V can
pass {{ board.manual.caution_ac }}, the caution level in {{ ref("safety/mains", "Mains electricity") }}; one marked 12 V would have to give more than twice its label. If you do not know that the source is isolated,
skip the exercise at the end of this section.
:::

### RMS: the number you read

An AC voltage keeps going up and down, so it has no single steady value. The number the meter shows is the
**RMS** value (root mean square): the steady DC voltage that would heat the same resistor just as much. It is a size, so it is never
negative.
The word {{ says("RMS") }} in the line of small text marks a true RMS reading: the meter works it out from
the wave itself, so the wave need not be a smooth curve. The manufacturer's manual lists True RMS among the features (page 31)
and gives the AC voltage frequency response as 40 Hz to 1 kHz (page 32).

A wave with high peaks compared with its RMS value, or with parts above that band, can read less
accurately than a plain sine wave; the manufacturer gives no figure for it. By its definition, the RMS value of a wave
with a steady DC part includes that part; whether this meter's AC reading does is not established yet.

### How to measure

1. Switch the instrument on. If the screen shows a grid with waveforms, press {{ key("MODE") }} once to get the
   multimeter.
2. Plug the black lead into the jack marked **COM**, and the red lead into the **V** jack. The screen shows
   {{ says("COM+V") }} at the top.
3. Press {{ key("F1") }} until the top left of the screen shows {{ says("AC") }}, the unit beside the number is V, and the hint at the
   top reads {{ says("COM+V") }}. AC alone is not enough: the current functions show it too. If the unit is A, mA or kA although the red lead is in the V jack, a current clamp
   scale is set, and no press of a key brings back the volts: set {{ row_path("panel/meter/measurement/meter-current-clamp") }} to {{ says("Off") }}
   ({{ ref("dmm-functions/clamp", "Current with a clamp") }}).
4. Is a USB cable plugged into the instrument? Unplug it now, while the leads touch nothing: the USB port is not isolated from the
   inputs ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).
5. Connect the black probe to one point of the source first, then touch the red probe to the other. An AC source has no
   polarity, so either way round gives the same size of reading.
6. Read the large number. Its unit is at the top right. Then take the red probe off the source first, and the black one after it.

{{ shot("dmm-ac-volts", "AC volts: the top left reads AC, and the reading is about 20 V in this picture, with its level in dBm under the digits. Your reading is what your source gives.") }}

{% if board.id == "zt706s" %}
{{ photo("instrument-ac-volts-leads-open", "AC volts on one ZT-706S running OpenOSC " ~ board.observed.on_firmware ~ ", a screenshot the instrument saved itself, with both leads in their jacks and their tips touching nothing: " ~ board.observed.ac_volts_leads_open.reading ~ ", " ~ board.observed.ac_volts_leads_open.frequency_line ~ " and " ~ board.observed.ac_volts_leads_open.dbm_line ~ ". The picture above was made on a computer and shows a reading of about 20 V.") }}
{% endif +%}

### The frequency of the signal

With a true RMS reading, the meter also shows the frequency of the AC signal, in Hz or kHz. In the digital view it stands under the digits,
in the analog view under the jacks at the top right.

{% if board.observed is defined and board.observed.ac_volts_leads_open is defined %}On one {{ board.label }} running OpenOSC {{ board.observed.on_firmware }}, with both leads in their jacks and their tips touching nothing, the meter showed {{ says(board.observed.ac_volts_leads_open.word_after_ac) }} after AC, {{ says(board.observed.ac_volts_leads_open.frequency_line) }} under the digits, {{ says(board.observed.ac_volts_leads_open.dbm_line) }} at the right, and {{ board.observed.ac_volts_leads_open.reading }} on the {{ says(board.observed.ac_volts_leads_open.range) }} range. That was seen once, and it is not a limit.{% endif +%}

### The level in dBm

{{ place("dbm") }}For an AC voltage the meter can also show the level in dBm, for a reference resistance of 50 Ω on a new
instrument; {{ ref("dmm-functions/dbm", "dBm and its reference") }} tells you how to choose another. It stands beside the
frequency. It is not shown for DC readings, or while {{ key("REL") }} holds a reference.
dBm is the power that the measured RMS voltage would give across the reference, compared with one milliwatt. It is worked out from the
voltage: the meter does not measure a power.

### The measuring range

On the {{ board.label }} the AC voltage ranges are:

{% if board.id == "zt706s" %}
6.6000 V, 66.000 V, 660.00 V and 750.0 V (manufacturer's manual, page 32).
{% else %}
2.5000 V, 25.000 V, 250.00 V and 750.0 V (manufacturer's manual, page 32).
{% endif %}

The meter picks one for you; {{ ref("dmm-tools/ranges", "Auto and manual range") }} explains when to choose one yourself.

{% if board.id == "zt706s" %}
### AC anti-interference (ZT-706S only)

The ZT-706S has a third position on {{ key("F1") }}, reached by pressing it once more after AC voltage. The
manufacturer's manual calls it the VFC measurement, for AC anti-interference voltage, and says no more than to place the probes on the
circuit and read the voltage. The meter marks the reading with VFC. It is still an AC voltage reading, so every warning in this section
applies.
{% else %}
On the ZT-703S there is no anti-interference position on {{ key("F1") }}: the manufacturer's manual describes F1 as DC
and AC only (page 23).
{% endif %}

### What can go wrong {.checks}

- **The reading is higher than the label says.** That is usual for a transformer with only the meter connected: the label
  gives the voltage at full load.
- **The reading is much lower than the label says.** Check that the output is AC and that the probes are on the
  two points you meant. An electronic lamp supply changes far faster than the band given above, so its reading is not to be trusted, and some give
  nothing until their lamp is connected.
- **The number jumps about.** The source is noisy. Read the average and the minimum and maximum below it.
- **{{ says("OL") }} on the screen.** The voltage is more than the range you are on can show. On a range you chose by hand, the
  meter may measure it on a higher range: take the red probe off the circuit first, then the black one, and see
  {{ ref("dmm-tools/ranges", "When the range is overloaded") }} before you change range. Check the limits in
  {{ ref("safety/limits", "What the inputs can take") }} before you measure again.

::: {.callout .try}
Read the caution above before you start. Unplug the instrument's USB cable first. If the oscilloscope is showing, press
{{ key("MODE") }} for the multimeter. Select AC volts, as in {{ ref("dmm-functions/ac-voltage", "How to measure") }}, and
check the three things in it. Use a source that you know is isolated, a plain transformer whose label says 12 V AC or less. Connect the black lead to one
terminal first, then the red lead to the other, either way round, and read the voltage. Then lift both leads, the red one first. Compare the reading with the label, and write the two numbers
down next to each other: the reading may well be the higher one, as above. Never use the mains side.
:::

For DC voltage, see {{ ref("dmm-functions/dc-voltage", "DC voltage") }}. For small voltages, below the top of the millivolt range, see
{{ ref("dmm-functions/millivolts", "Millivolts") }}.
