{#! sources: wiki:Calibration; zoyi:Safety Instructions (PDF p. 6); locales/en.json; src:src/application/zero_calibration.cpp; src:src/application/settings/actions.cpp; src:src/application/confirmation.cpp; src:src/application/controller.cpp (Swap CH1/CH2: the Scope view only); src:include/openosc/calibration/gain_calibration.hpp; src:src/calibration/gain_calibration.cpp; src:src/ui/settings/calibration_rows.cpp; src:src/calibration/scope_scale.cpp !#}
Each procedure starts from a row in {{ ref("settings/device/scope-calibration", "Scope calibration") }}
({{ menu("Settings", "Device", "Scope calibration") }}, on the {{ row_page("settings/device/scope-calibration") }} page of
Device). Each row's own page explains its controls. A Settings list shows four rows at a time: where a row is further down,
press {{ key("↓") }} until it shows.

This section corrects the zero and the gain. {{ ref("calibration/match", "Matching the two channels, and the interleave offset") }}
has the other procedures. How each result is saved and undone stands in {{ ref("calibration/when", "When a result takes effect") }}.

### Before you start

- Take the generator's signal lead off any circuit. A zero or gain run switches the generator off. Afterwards the output
  stays off, but with the oscilloscope in use the 1 kHz reference can come back on it, unless
  {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off.
- Switch the instrument on and let it warm up for a few minutes. Be on the oscilloscope: from the multimeter,
  these rows answer {{ says("Select Scope first") }}.
- Set {{ ref("settings/keys-and-tips/scope-shortcuts/swap-ch1-ch2", "Swap CH1/CH2") }} to {{ says("Off") }}. By CH1 these rows
  always mean the input marked CH1; with the swap on, the oscilloscope screen calls that input CH2.
- Every procedure asks you to confirm first. The question opens with {{ says("Cancel") }} selected. Press
  {{ key("↓") }} to select the action, then press {{ key("MENU") }}.
- While a procedure runs, the status bar shows {{ says("CALIBRATING") }}. {{ key("F4") }} or {{ key("MODE") }} cancels it.
  So does {{ key("MENU") }} in a zero run; in a gain run it takes the highlighted row. A result is saved only when the
  whole procedure succeeds.

::: {.callout .jargon}
A **code** is one step of the number the instrument's converter makes from a voltage.
:::

### Hardware zero (PWM)

{{ place("hardware-zero") }}Hardware zero moves the analog offset of both channels, with a signal called PWM, until a grounded input reads
as close to zero as its steps allow. Use it in most cases.

1. Take both probes off any circuit, the tips first. Ground both inputs: join each probe tip to its ground clip with a
   short wire or a clip lead, so that the inputs stay grounded without a hand on them.
2. Open {{ ref("settings/device/scope-calibration/hardware-zero-pwm", "Hardware zero (PWM)") }} and press
   {{ key("MENU") }}.
3. The screen asks {{ says("GROUND BOTH SCOPE INPUTS?") }}. Press {{ key("↓") }}, then {{ key("MENU") }}.
4. Leave both inputs grounded until the progress screen finishes.

If an input is not really grounded, the run fails or stores a wrong zero: ground both and run it again. A new run
measures afresh and replaces the old correction; the two do not add up.

### Software zero

Software zero corrects the zero in the measured data, not the analog offset. Use it for a small drift.

1. Take both probes off any circuit, then unplug them from the inputs.
2. Open {{ ref("settings/device/scope-calibration/software-zero", "Software zero") }} and press {{ key("MENU") }}.
3. The screen asks {{ says("DISCONNECT SCOPE INPUTS?") }}. Press {{ key("↓") }}, then {{ key("MENU") }}.

Use one of the two zeros, not both. While Hardware zero is in force, Software zero is refused
({{ says("Hardware zero in force: use factory zero first") }}). To change over, choose
{{ ref("settings/device/scope-calibration/use-factory-zero", "Use factory zero") }} first.

### Gain

{{ place("gain") }}Gain corrects the scale of one range of one channel. You need a steady DC voltage that you know, such as a
regulated 3.3 V or 5 V supply, and a multimeter to measure it. The channel's {{ says("Type") }} must be
{{ says("Voltage") }}: on a channel set to {{ says("Current") }} the measurement answers
{{ says("Not for a current probe: set Type to Voltage") }}.

**The source.** You must know its **return**, the side its voltage is counted from; that it is separated from mains, which
a label or battery operation does not show; and, from its label or documents and not from a meter reading, that the most
it can give is within the limits in {{ ref("safety/limits", "What the inputs can take") }}. Without all three, do not
connect it: see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.

**The probe.** Measure with the probe's switch at X1 and the channel at 1:1. At X1 the probe passes a DC voltage almost
unchanged, so the result is the channel's own, whichever probe you use later. At X10 a probe divides by ten only nearly,
and its error goes into the result, which then fits that channel with that one probe only.

**Measure it first.** Keep both tips lifted until the jack and the function are right.

- *With this instrument's own meter:* the black lead goes in **COM**, the red lead in the jack marked **VΩHz**. If the
  oscilloscope is showing, press {{ key("MODE") }} for the multimeter. Check the three things in
  {{ ref("dmm-first/battery#check", "Measure a battery") }}, and that the badge reads {{ says("LIVE") }}.
- *With another meter:* the black lead goes in its COM jack, the red lead in its voltage jack, not in one marked A or
  mA. Then select DC volts, on a range above the most the source can give.

Put the black lead on the return, then the red lead on the output. Write down the reading with its sign, and lift both
leads, the red one first. If you used this instrument's meter, press {{ key("MODE") }} to go back to the oscilloscope.

**A worked example: a positive voltage.**

1. Take the probe off any circuit. Set its switch and the channel's ratio
   ({{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}).
2. Open the {{ ref("settings/device/scope-calibration/gain", "Gain") }} page.
3. Set {{ ref("settings/device/scope-calibration/gain/channel", "Channel") }} to the channel you are correcting. The
   {{ ref("settings/device/scope-calibration/gain/probe", "Probe") }} row is read-only: check that it shows your ratio.
4. Set {{ ref("settings/device/scope-calibration/gain/vdiv", "V/div") }} to the range to correct. This is the
   input range, before the probe ratio: with a 10:1 probe the screen shows ten times this value.
5. Enter the voltage you measured, a positive figure, in
   {{ ref("settings/device/scope-calibration/gain/reference-at-tip", "Reference at tip") }}.
6. Check {{ ref("settings/device/scope-calibration/gain/expected-span", "Expected span") }}. It must be from 40 to
   110 codes, counted without the sign: about 1.5 to 4 divisions, so 3.3 V at X1 fits the 1 V/div range. Otherwise
   {{ says("Expected span must be 40..110 codes") }} and the measurement cannot start. Choose another V/div, or apply a
   different voltage, measure it again and enter what you measured. Never change only the number: the gain is computed from it.
7. Clip the probe's ground clip to the source's return, and leave it there. Hook the tip onto the ground clip too, so
   that it stays there while you press the keys.
8. Select {{ ref("settings/device/scope-calibration/gain/start-measurement#steps", "Start measurement") }}, on the
   {{ row_page("settings/device/scope-calibration/gain/start-measurement") }} page of the Gain list, and press
   {{ key("MENU") }}. The screen asks, for your channel, {{ says("CONNECT CH1 TIP TO GND") }}: it is there
   already. Press {{ key("↓") }}, then {{ key("MENU") }}. The zero is measured at once: leave the tip where it is.
9. The screen asks you to apply the reference, and waits five minutes. Move only the tip: off the ground clip, then onto
   the output you measured. When it sits firmly, choose {{ says("Reference applied") }} and press {{ key("MENU") }}.
10. The review shows the measured span, the correction and the gain in force. Choose {{ says("Save") }} to keep
   the result, or {{ says("Cancel") }} to discard it. The Gain page then shows again. A correction must be between 0.8 and 1.25.
11. Take the tip off the output, then the ground clip off the return. For later work at X10, set the probe's switch and the
   channel's ratio back.

A new gain applies to new captures, not to a held one. Before you rely on it, measure a second voltage that you know on
the same V/div. For another range, start again at step 4, with a voltage that gives 40 to 110 codes there.

**A negative voltage.** A gain can also be measured with a voltage below zero, if your source has an output
that is negative against the same return, as one side of a split supply is.

1. Measure that output as before, with the black lead on the return. The meter shows a minus sign.
2. Do steps 1 to 4. In place of step 5, enter the figure **with its minus sign** in Reference at tip.
3. Do steps 6 to 11. Expected span is negative too. In step 9 the tip goes to the negative output.

The ground clip stays on the return, as before: it is joined to the instrument's ground, so do not make a negative voltage
by exchanging the clip and the tip. If the screen answers *failed: reference of the wrong sign*, the sign you entered and
the voltage on the tip do not agree.
