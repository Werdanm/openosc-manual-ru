{#! fingerprint: 81d139bfc0f4483f !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/calibration_rows.cpp; src:src/application/zero_calibration.cpp; src:src/application/controller.cpp (Swap CH1/CH2: the Scope view only); wiki:Calibration !#}
Channel chooses the input that the other Gain rows work on: CH1 or CH2. It is the first row of the Gain
page, and it sets which channel the reference, the measurement and the match use. CH1 here is always the input marked
CH1, also when {{ menu("Keys & tips", "Scope shortcuts", "Swap CH1/CH2") }} is On and the oscilloscope screen calls that
input CH2.

::: {.callout .jargon}
**Gain.** How the instrument turns the converter's numbers into volts. A gain correction makes one range read a
known voltage correctly.
:::

**When to change it.** Set it before you start a gain measurement or a match, so the measurement is made
on the channel you mean. The default is CH1.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Gain", "Channel") }} and press {{ key("MENU") }}. The two
   channels open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach CH1 or CH2.
4. Press {{ key("MENU") }} to choose it.

**What can go wrong.** Changing the channel does not change any calibration. It only changes which
channel the next measurement uses. The rows below it show the values for the channel you chose.

For the whole procedure, see {{ ref("calibration/how#gain", "Running the calibrations") }}.
