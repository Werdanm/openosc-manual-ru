{#! fingerprint: a943d6e171509eef !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/settings/run_mode.hpp; src:src/application/run_mode_actions.cpp; src:src/application/remote/backend.cpp; wiki:Performance-Profiles; wiki:USB-and-Remote-Mode; wiki:Settings-Menu !#}
Run mode sets the processor clock, and the clock also sets the highest sample rate the oscilloscope can use. A
sample is one measurement of the signal, and the sample rate is how many of them are taken each second.

This manual names each profile the way the Settings choices do: the processor clock first, then the
highest sample rate of a channel that uses its own converter. **200/100** means a 200 MHz clock and 100 MS/s, which is
100 million samples a second. With channel 1 on alone, {{ ref("settings/device/performance/interleave-ch1", "Interleave CH1") }}
can put both converters on it, and its highest rate is then twice the second number.

**When to change it.** Keep the default, 200/100, for everyday work. Choose **250/125** or **280/140** when a fast
signal needs more samples. The **360/90** profile runs the processor above its rated clock. The instrument says so
when you choose it. Use it only for experiments, and at your own risk. USB data works in every profile.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Performance", "Run mode") }} and press {{ key("MENU") }}. The four
   profiles open as a list, in the order of their clocks: {{ choices("settings/device/performance/run-mode") }}.
   Each entry gives the processor clock, then that sample rate in MS/s.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the profile you want.
4. Press {{ key("MENU") }} to choose it. The clock changes at once. No restart is needed.

While the clock changes, a computer connected over USB is disconnected once, and the instrument connects again by
itself. You may have to open the connection again in your program. A program on the computer can change the profile
too, with `SYST:CLOC:MODE` and the clock in MHz, for example `SYST:CLOC:MODE 250`. That profile is kept as your
setting, like one you choose here.

The row shows the profile that is running, for example `200 MHz`. If that is not the profile you
saved, the row shows both, for example `280 MHz (saved 200)`, the second number being the saved clock in MHz.

To go back, choose 200/100 again in the same way.

::: {.callout .jargon}
**Sample rate.** The number of samples taken each second. MS/s is millions of samples a second.
:::

**What can go wrong.**

- If an operation is running, the change is refused and the screen says
  {{ says("Run mode busy: finish the current operation") }}. Finish the operation, then try again.
- If the new clock does not lock, the screen says
  {{ says("Clock did not lock; previous mode restored") }}, and the old profile runs again.
- Some results end with the clock that runs now, after a colon: an outcome, then a colon and the clock, for example
  `: 200 MHz`.
- If a start at 360/90 is not confirmed, the next start uses 200/100 on its own and shows a message.
