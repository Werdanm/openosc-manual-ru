{#! sources: wiki:Performance-Profiles; wiki:Supported-Devices; wiki:Oscilloscope; src:include/openosc/board/capabilities.hpp; src:src/ui/settings/properties.cpp; board:observed.performance_page (one ZT-706S); locales/en.json; wiki:USB-and-Remote-Mode; src:include/openosc/settings/run_mode.hpp; src:include/openosc/usb/clock_policy.hpp; src:src/application/run_mode_actions.cpp; src:src/application/remote/mode.cpp; src:src/application/remote/backend.cpp !#}
The instrument has four performance profiles. Each one sets how fast the processor runs and how many readings
per second the oscilloscope takes from each channel. The 280/140 profile takes the most readings, so a fast edge
has more points on it. The default is 200/100. USB data works in all four. You choose the profile in Settings, and
the choice applies at once.

**What it is for.** Choosing how fast the oscilloscope samples and how fast the processor runs.

**When would I use it?** A fast edge has too few points on it: a profile with a higher sample rate helps. The highest is
in 280/140, not in the profile with the fastest processor. An edge that looks rounded although it has many points is
rounded by the signal, the probe, the input or a filter, and no profile changes that.

::: {.callout .jargon}
**MS/s** means millions of samples per second.
:::

The **sample rate** is the number of readings the oscilloscope takes each second from one channel, written as
samples per second (S/s). It is explained in {{ ref("scope-controls/horizontal", "Time per division") }}. A faster
sample rate puts more points on each fast edge.

### The four profiles

| Profile | Processor clock | Sample rate per channel |
| --- | --- | --- |
| **200/100** (default) | 200 MHz | 100 MS/s |
| **250/125** | 250 MHz | 125 MS/s |
| **280/140** | 280 MHz | 140 MS/s |
| **360/90** | 360 MHz | 90 MS/s |

The sample rate shown is the highest one. A slower time per division uses a slower sample rate, as usual.

::: {.callout .safety}
The 360/90 profile runs the processor beyond its rated clock, and it samples slowest of the four. It is offered for
experiments. Use it at your own risk.
:::

This manual calls each profile by its two numbers. Its entry in the list reads as the processor clock, then the capture
rate: the 280/140 profile is {{ says("CPU 280 MHz  ADC 140") }}, and the 200/100 profile is {{ says("CPU 200 MHz  ADC 100") }}. The Run mode row shows
the processor clock alone.{% if board.observed is defined and board.observed.performance_page is defined %} On one
ZT-706S, with the 280/140 profile chosen, the row read {{ says(board.observed.performance_page.run_mode) }}.{% endif +%}

### Change the profile

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Settings", "Device", "Performance", "Run mode") }} and give {{ key("MENU") }} a short press to open the list.
3. Choose the profile, and give {{ key("MENU") }} a short press to keep it.
4. Press {{ key("F4") }} until you are back on the picture.

The change takes effect at once and does not need a restart. Changing the profile keeps your Interleave CH1 setting and restarts
the capture. A computer connected over USB loses the instrument once and finds it again: open the connection again
in your program.

::: {.callout}
USB data, for SCPI and {{ ref("computer/remote", "USB Remote") }} mode, works in every profile. Opening USB Remote
keeps the profile that runs. A program on the computer can change the profile with the command `SYST:CLOC:MODE`
and the clock in MHz, for example `SYST:CLOC:MODE 250`. The instrument keeps that profile as your setting, like one
you chose in the menu. The project says it tested this on a ZT703S; we have not tried it on an instrument. How to
connect is in {{ ref("computer/usb-modes", "USB modes") }}.
:::

If the instrument cannot confirm a start at 360/90, the next start uses 200/100 by itself and shows a message.

{% if board.id == "zt703s" %}
While the generator streams from its DAC, the highest sample rate of the oscilloscope is halved, in every profile.
See {{ ref("generator/background", "Keeping the output on") }}.
{% endif %}

### Interleave CH1

Interleave CH1 is a second way to get a faster sample rate on channel 1. It samples channel 1 with both converters in
turn, so the rate doubles. It works only when channel 1 is the only channel on. Choosing Interleave does not switch channel 2 off for you. The same row is also on the Analyze screen, under Acquisition.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Settings", "Device", "Performance", "Interleave CH1") }} and give {{ key("MENU") }} a short press to open the list.
3. Choose the setting, and give {{ key("MENU") }} a short press to keep it. The choices are {{ says("Off") }},
   {{ says("On: CH1 alone") }} and the automatic setting.
4. Press {{ key("F4") }} until you are back on the picture.

The fastest rates with interleave are 200 MS/s in 200/100, 250 MS/s in 250/125, 280 MS/s in 280/140, and 180 MS/s
in 360/90.

{% if board.id == "zt706s" %}
On this model the automatic choice is {{ says("Auto: factory rules") }}, and it is the default. The firmware's rule is to
use interleave on channel 1 alone at 10 or 25 nanoseconds per division, in the 280 MHz profile. The maintainer has not
measured that rule on a ZT-706S.
{% endif %}

{% if board.id == "zt703s" %}
On this model the automatic choice is {{ says("Auto: CH1, 10/25 ns") }}. It uses interleave on channel 1 alone at 10
or 25 nanoseconds per division, in the 200, 250 and 280 MHz profiles. The default is Off. Interleave on the ZT-703S is experimental.
The offset corrections for it are measured in {{ ref("calibration", "Calibration") }}.
{% endif %}

The row on the Performance page shows what is in force. It reads {{ says("On, active") }} or {{ says("Auto, active") }}, as you chose, when interleave runs. When
interleave waits for a condition, the row names the reason, such as {{ says("CH2 on") }}, {{ ref("scope-controls/roll", "Roll") }} or {{ says("run mode") }}. The
automatic setting waits during Roll.{% if board.id == "zt703s" %} On the ZT-703S it also waits while the generator
streams from its DAC.
{% endif %}


### When it goes wrong

- **The sample rate is lower than the table says.** A slower time per division uses a slower sample rate, as usual.
{% if board.id == "zt703s" %}  While the generator streams from its DAC, the rate is halved.
{% endif %}- **Interleave does not work.** It needs channel 2 off, and the row shows what it is waiting for.

::: {.callout .try}
Look at the Run mode row, then open its list and choose the second entry, the 250/125 profile. The row now reads
`250 MHz`. Choose 200/100 again in the same way before you finish.
:::
