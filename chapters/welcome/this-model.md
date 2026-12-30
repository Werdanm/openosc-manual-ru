{#! sources: wiki:Supported-Devices; zoyi:Overview (ZT-703S manual, PDF p. 5); boards/zt703s.yml; boards/zt706s.yml; src:include/openosc/board/capabilities.hpp; src:src/ui/settings/properties.cpp; wiki:Mod-ESP32-C3-Wireless-Module; release:v0.24.7 !#}
OpenOSC runs on two instruments, the ZT-703S and the ZT-706S. They share the screen, the keys, the
storage and most of the hardware. They differ in the details in the table below. If you have a manual
or a video about the other model, the table tells you which parts of it apply to yours.

| | ZT-703S | ZT-706S |
| --- | --- | --- |
| Test status | The main development and test device of OpenOSC. | Runs on users' units. Many features are untested on this model. |
| Oscilloscope | 2 channels. CH1 interleave: Off, On or Auto. OpenOSC's documentation calls it experimental on this model. | 2 channels. CH1 interleave: Off, On or Auto. |
| Multimeter scale | 25,000 counts | 66,000 counts |
| Signal generator | Built-in DAC output, with sweeps and bursts. Square waves also by PWM. | A generator module of its own inside the case, separate from the processor, up to 10 MHz for sine waves. |
| Generator level | DAC level profiles (Dedicated, Low, High and Custom) and a Full scale setting for the volts | Amplitude in volts, from the lowest to the highest point of the wave, in 0.1 V steps |
| File names | Contain `ZT703S` | Contain `ZT706S` |
| Optional Wireless Module | See the chip list below | See the chip list below |

Each model's manual leaves out the sections that do not apply to it. A sentence that applies to one model
only says which model it is.

**Test status of the {{ board.label }}.** {{ board.status }}

**What the project reports for the Wireless Module**, model by model and chip by chip:

- **ZT-703S with ESP32-C3:** the release note for v{{ version }} reports a test.
- **ZT-703S with ESP32-S3, and ZT-706S with either chip:** the project's list of supported devices names them, and the module's wiki
  page says that they work. The release note says that these files were checked without hardware.

The module itself is described in {{ ref("settings/wireless-module", "Wireless Module") }}.

### What the OpenOSC maintainer tested

The maintainer's release note for v{{ version }} says: "I tested v{{ version }} on a ZT703S with ESP32-C3 and ran
offline checks for both models and both Wireless Module packages." That is the project's own check of the release. It is separate from anything we did.

{% if board.observed is defined %}
### What we saw on one ZT-706S

These are readings from one ZT-706S, taken as described in each row. They are not a specification, and the notice at the
front of this manual says what was checked in general.

| What was done | What was read |
| --- | --- |
| Signal generator, sine, set to {{ board.observed.generator_sine.setting }}, measured on a second ZT-706S | {{ board.observed.generator_sine.peak_to_peak }} peak to peak, {{ board.observed.generator_sine.frequency }} |
| Probe reference square wave at the signal terminal, generator output off, probe at {{ board.observed.probe_reference.probe_switch }} and the channel at {{ board.observed.probe_reference.channel_setting }} (first reading) | {{ board.observed.probe_reference.peak_to_peak }}, {{ board.observed.probe_reference.frequency }}. The screen read {{ board.observed.probe_reference.screen_read }}, a tenth of the voltage at the tip. We did not record which readout it was, so do not compare it with the next row. |
| Probe reference square wave, probe at X10 and the channel at 10:1, 500 µs/div (second reading) | {{ board.observed.probe_reference.readout_peak_to_peak }} peak to peak, the spikes on the edges included, {{ board.observed.probe_reference.readout_frequency }}, RMS {{ board.observed.probe_reference.readout_rms }}, duty {{ board.observed.probe_reference.readout_duty }} |
| Settings, Device, Performance, Interleave CH1 set to Auto, at 500 µs/div | run mode {{ says(board.observed.performance_page.run_mode) }}; Interleave CH1 {{ board.observed.performance_page.interleave_ch1 }}; record memory {{ says(board.observed.performance_page.record_memory) }} |
| Settings, Device, Scope calibration, Interleave offset | offset {{ says(board.observed.interleave_offset_page.offset) }}; in force {{ says(board.observed.interleave_offset_page.in_force) }}; saved {{ says(board.observed.interleave_offset_page.saved) }}; Start measurement refused with {{ says("Needs CH1 alone at 10/25 ns, no Roll/GEN") }} |
| Settings, Device, Scope calibration, Interleave offset: Start measurement run a little later, at 10 ns/div | before {{ says(board.observed.interleave_offset_measured.before) }}; offset {{ says(board.observed.interleave_offset_measured.offset) }}; in force {{ says(board.observed.interleave_offset_measured.in_force) }}; saved {{ says(board.observed.interleave_offset_measured.saved) }} |
{% endif %}

::: {.callout .tip}
If a feature in this manual does not behave the way the text says on your {{ board.label }}, the
OpenOSC maintainers want to know. The steps to take first, and how to report the problem, are in
{{ ref("troubleshooting/symptoms", "Symptoms and fixes") }}.
:::
