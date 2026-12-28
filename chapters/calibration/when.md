{#! sources: wiki:Calibration; zoyi:Baseline Calibration (ZT-703S manual, PDF p. 23; ZT-706S manual, PDF p. 23); src:include/openosc/calibration/scope_calibration.hpp; src:src/application/data_display.cpp; src:src/calibration/record.cpp; src:src/update/internal_flash.cpp; src:include/openosc/storage/layout.hpp; src:src/application/zero_calibration.cpp; src:src/calibration/gain_profile.cpp; src:src/instrument/zero_calibration.cpp; locales/en.json; screenshot troubleshooting-notice; src:include/openosc/calibration/zero_sampler.hpp; release:v0.23.15 !#}
The oscilloscope's readings can drift a little from the true value. A grounded input may not sit exactly on
its zero line (the height of its number, 1 or 2, at the left edge of the grid), the scale of a range may be slightly off, and the two channels may not agree on one signal.
The factory has corrected all of these. Calibration lets you make your own corrections on top of the factory
ones, for the readings you need to be right.

Calibration is for the oscilloscope. The multimeter is not affected by any of the rows in
{{ ref("settings/device/scope-calibration", "Scope calibration") }}.

### What calibration fixes

- **The zero.** With both inputs grounded, each trace should sit on its own zero line, wherever on the grid you
  have put that line. Hardware zero and Software
  zero move it there.
- **The scale.** A DC voltage that you know should read right: the height of the trace above its zero line, in
  divisions, times the volts per division. On 0.5 V per division, 1.5 V is three divisions. Gain corrects one range of
  one channel.
- **The match between channels.** Two channels that show one signal should agree. Match to other channel
  corrects the gain of one channel to the other.
- **Interleave.** Interleave CH1 samples CH1 with two converters in turn. Its offset is corrected separately.
  The ZT-703S also has a gain and timing correction for it.

{{ ref("calibration/how", "Running the calibrations") }} has the steps for the zero and the scale, and
{{ ref("calibration/match", "Matching the two channels, and the interleave offset") }} the others.

### When a result takes effect

{{ place("effect") }}Each correction is stored as a file in `/openosc/CALIBRATION` on the drive, and each kind is saved and
undone in its own way:

| Procedure | Saved and in use | To switch it off |
| --- | --- | --- |
| Hardware zero, Software zero | as soon as the run succeeds | {{ ref("settings/device/scope-calibration/use-factory-zero", "Use factory zero") }} (both) |
| Gain, Match to other channel | when you choose Save | {{ ref("settings/device/scope-calibration/gain/use-factory-gain", "Use factory gain") }} (both channels, every range) |
| Interleave offset, measured | as soon as the run succeeds | {% if board.id == "zt706s" %}{{ ref("settings/device/scope-calibration/interleave-offset/reset-to-factory", "Reset to factory") }}{% else %}no row: measure again{% endif %} |
{% if board.id == "zt706s" %}
| Interleave offset, typed | in use at once, saved by Save | Cancel (before Save), Reset to factory |
{% else %}
| Interleave gain & timing | saved by Save profile, used after a restart | no row: see {{ ref("settings/device/scope-calibration/interleave-gain-and-timing", "Interleave gain & timing") }} |
{% endif %}

A new result replaces the old one. Switching a correction off does not bring back an older value.

- Use factory zero and Use factory gain leave the measured values in the files.{% if board.id == "zt706s" %} Reset to factory
  does not: your interleave offset is replaced with the built-in one.{% endif +%}
- After Use factory gain, saving one new gain with Start measurement switches **all** the saved gain values back on,
  on both channels. Match to other channel refuses instead, when a save would bring other values back
  ({{ says("Factory gain selected: saved cells would return") }}).
- After you edit a calibration file on a computer, choose
  {{ ref("settings/device/scope-calibration/reload-calibration-json", "Reload calibration JSON") }}. It reads the
  zero, PWM, gain and interleave offset files again{% if board.id == "zt703s" %}, but not the gain and timing profile{% endif %}.

### What calibration cannot fix

- **It does not repair the instrument.** A damaged input, a broken probe, or a fault inside the instrument is
  not a calibration matter.
- **A bad reference gives a bad correction.** If an input is not really grounded, or the DC voltage you use is
  not the value you enter, the correction is wrong. Calibration cannot tell.
- **A correction that is too large is refused.** The instrument then keeps the correction it had before. A zero run that
  fails ends with the message "failed: input not stable / offset too large".
- **It needs the factory calibration.** The factory calibration is a record built into the instrument. If the
  record is missing or damaged, the instrument shows {{ says("Factory calibration unavailable") }} and the
  Scope runs on built-in defaults. The readings are then approximate, and no calibration can be run until the
  record is back.

{{ shot("troubleshooting-notice", "The notice that the factory calibration is unavailable, as the firmware's screen test draws it, here over a screen with no data.") }}

In this picture, a second message, about the settings file, shares the same box. It has its own cause.
See {{ ref("settings/files-and-usb/reload-settings-json", "Reload settings JSON") }}.

### The factory calibration is never changed

Calibration never changes the factory calibration. The firmware reads the factory record from the
instrument's flash memory. Its flash writer refuses any write below the start of the application code, and the
record lies below it. Calibration writes only the
files in `/openosc/CALIBRATION` on the drive. Those are the corrections described above.

### When to calibrate

- Before you rely on a precise voltage from the oscilloscope, and you have a DC reference you trust.
- When a grounded input does not sit on its zero line.
- When two channels show different heights of one signal, and the difference stays with the input when you exchange the
  probes ({{ ref("calibration/check#two-channels", "One channel against the other on one point") }}).
- When your zero or gain was measured with an OpenOSC earlier than v0.23.15. Since that release, Hardware zero,
  Software zero and the zero step of Gain sample faster than the converter's lowest specified rate in every run
  mode. Run those again to update what an earlier version saved.

Switch the instrument on and let it warm up for a few minutes first. The manufacturer's manual says the
instrument is factory-calibrated, and that a baseline offset can come from large changes in temperature or from
long periods without use. The factory firmware's baseline calibration is a different procedure from the rows here.
Check the probe settings before you calibrate: a wrong probe ratio looks like a calibration problem, and it is
not one.
{{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }} explains the ratio.
