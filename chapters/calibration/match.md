{#! sources: wiki:Calibration; locales/en.json; src:src/application/gain_match.cpp; src:include/openosc/calibration/channel_match.hpp; src:src/calibration/channel_match.cpp; src:src/ui/editors/gain_match_progress.cpp; src:src/instrument/zero_calibration.cpp; src:src/calibration/scope_scale.cpp; src:include/openosc/acquisition/record_depths.hpp; src:include/openosc/generator/waveform.hpp (the 1 kHz reference: nominally 3.0 V on the ZT-706S); src:src/application/interleave_calibration.cpp; src:src/ui/settings/calibration_rows.cpp; release:v0.23.12; release:v0.23.15; board:observed.interleave_offset_measured !#}
Two corrections make parts of the instrument agree with each other, not with a voltage that you know. The first matches
the gain of the two channels. The second matches the two converters that take turns on channel 1 when
{{ ref("settings/device/performance/interleave-ch1", "Interleave CH1") }} is on. Do the first when both channels show one
signal at different heights, and the second when the trace of an interleaved CH1 shows a fine comb.

Both start in {{ menu("Settings", "Device", "Scope calibration") }}. First follow
{{ ref("calibration/how", "Before you start") }}: the warm-up, the generator's lead, {{ says("Swap CH1/CH2") }} on
{{ says("Off") }}. {{ ref("calibration/when", "When a result takes effect") }} says how each result is undone.

### Match the two channels

Match to other channel corrects the gain of one channel so that it reads the same as the other. It does not check
either against a known voltage: for that, use {{ ref("calibration/how#gain", "Gain") }}.

**The source** is one steady square wave for both probes. {% if board.id == "zt703s" %}The 1 kHz reference on the
generator output, the oscilloscope's probe calibration signal, is one.{% else %}The 1 kHz reference has been seen at the GEN port of a
ZT-706S, but its use for this match has not been tested.{% endif %} With a source of your own, know three
things first: which point is its ground, that it is separated from mains, and that the most it can give is within
{{ ref("safety/limits", "What the inputs can take") }}. Otherwise leave it unconnected.

**One range at a time.** The match corrects the range that both channels are set to, and the wave must fit that range:
three to six divisions high. The least it accepts is 60 codes (steps of the converter), about two and a quarter
divisions. The 1 kHz reference has one height, so it fits only a few ranges: start with 1 V per division on the screen.
For the others, use the generator's square wave and set its Amplitude to fit
({{ ref("generator/level-module" if board.id == "zt706s" else "generator/level-dac", "Output level") }}). A range that no
source of yours fits stays as it is.

1. Turn both channels on, with DC coupling and the same probe ratio, and set {{ says("Type") }} to {{ says("Voltage") }} on
   both. With the probes at X10, compensate both first ({{ ref("scope-first/probe", "Compensate the probe") }}).
2. Set both channels to the V/div you want to correct, and for a 1 kHz wave 500 µs per division. Leave
   {{ says("Record memory") }} at 64K, the default ({{ ref("scope-controls/horizontal", "Time per division") }}), Roll off and
   the oscilloscope running.
3. Join both probe ground clips to the source's ground, one and the same point. Then fix both probe tips to its signal with
   clip leads, so that your hands are free.
4. Look at the wave. If it reaches over an edge of the screen, move the channels' 0 V marks up or down. If its height does
   not fit, change the wave, not the range: the match page says {{ says("Under 60 codes: lower V/div") }} or
   {{ says("Input at the ADC limit: raise V/div") }}, but another V/div corrects another range.
5. Open the {{ ref("settings/device/scope-calibration/gain", "Gain") }} page, and set Channel to the channel to correct.
6. Select {{ ref("settings/device/scope-calibration/gain/match-to-other-channel", "Match to other channel") }}, on the
   {{ row_page("settings/device/scope-calibration/gain/match-to-other-channel") }} page of the Gain list, and press
   {{ key("MENU") }}. The usual refusals are {{ says("Select Scope first") }}, {{ says("Enable RUN and finish other operations") }},
   {{ says("Not for a current probe: set Type to Voltage") }} and {{ says("Both channels on, same V/div, DC") }}, which Roll
   causes too.
7. Choose {{ says("Measure") }}. The review shows the correction, the resolution and {{ says("Edge delta CH1/CH2") }}, a hint
   about the probe compensation. A correction outside 0.8 to 1.25 is refused:
   {{ says("Correction outside 0.8..1.25: check probes") }}.
8. The correction still contains the difference between the two probes. With equal probe ratios you can take it out: choose
   {{ says("Swap probes") }}, and the screen waits. Take both tips off the signal, exchange the two probes' **plugs** at the
   inputs, and put both tips back. Exchanging only the tips changes nothing: both touch the same point. Then choose
   {{ says("Probes swapped") }} and press {{ key("MENU") }}. The two results together leave only the channels' difference.
9. Choose {{ says("Save") }}. The correction applies to the current range. Then take both tips off the signal, and the
   ground clips last. For another range, start again at step 2.

{{ key("MENU") }} takes the highlighted row, and {{ key("F4") }} or {{ key("MODE") }} cancels. Nothing is saved before you
choose Save.

{% if board.id == "zt703s" %}
### Interleave offset and gain and timing (ZT-703S)

Interleave CH1 is experimental on this model. Its offset is measured on its own.

1. Turn on {{ ref("settings/device/performance/interleave-ch1", "Interleave CH1") }} for the run mode you use.
   Switch the generator's output off. Run the oscilloscope with CH1 on, CH2 off, the trigger on Auto and Roll off, at 10 or
   25 ns/div: with Interleave CH1 on Auto, the measurement starts only there.
2. Take the CH1 probe off any circuit, the tip first, and connect its tip to its own ground clip.
3. Open {{ ref("settings/device/scope-calibration/interleave-offset", "Interleave offset") }} and press
   {{ key("MENU") }}. Confirm {{ says("GROUND CH1?") }}. The row shows {{ says("Measuring...") }}, then the value.
4. Repeat for each run mode you use. Until a run mode has a value, its row shows {{ says("Not measured") }}.

Gain and timing is a separate, experimental measurement,
{{ ref("settings/device/scope-calibration/interleave-gain-and-timing", "Interleave gain & timing") }}, which needs
clean sine waves of 2, 12 and 24 MHz from an external signal generator: the instrument's own sine stops far lower
(see {{ ref("reference/specifications", "Specifications") }}). Connect only a generator whose output ground you know
and that you know is separated from mains. Its saved profile is read only at start, so restart the instrument to use it.
{% endif %}

{% if board.id == "zt706s" %}
### Interleave offset (ZT-706S)

The offset of the interleaved CH1 can be measured or set by hand. The project reports neither as tested on a
ZT-706S; we saw one measurement save a value on one instrument, as
{{ ref("settings/device/scope-calibration/interleave-offset/start-measurement", "Start measurement") }} says.

**Measure it.**

1. Take the CH1 probe off any circuit, the tip first. Then connect its tip to its own ground clip.
2. Choose run mode 280/140 (`CPU 280 MHz  ADC 140` in the list), switch channel 2 off, set the trigger to Auto and Roll off,
   and keep the oscilloscope running. With Interleave CH1 on Auto, set 10 or 25 ns/div. Before you go on, the
   {{ ref("settings/device/performance/interleave-ch1", "Interleave CH1") }} row must read {{ says("Auto, active") }} (or
   {{ says("On, active") }}).
3. Open {{ ref("settings/device/scope-calibration/interleave-offset/start-measurement", "Start measurement") }},
   press {{ key("MENU") }} and confirm {{ says("GROUND CH1?") }}. The value is measured and saved. That page lists
   the messages if it refuses.

**Or set it by hand.**

1. Open {{ ref("settings/device/scope-calibration/interleave-offset", "Interleave offset") }}.
2. Select {{ ref("settings/device/scope-calibration/interleave-offset/offset", "Offset") }} and set it with the arrows.
   Press {{ key("MENU") }} to finish the edit. It applies to new captures at once, as a preview.
3. Choose {{ ref("settings/device/scope-calibration/interleave-offset/save", "Save") }} to keep the value.
   {{ ref("settings/device/scope-calibration/interleave-offset/cancel", "Cancel") }} goes back to the saved value,
   and {{ ref("settings/device/scope-calibration/interleave-offset/reset-to-factory", "Reset to factory") }} to the built-in one.
   These three rows are on the {{ row_page("settings/device/scope-calibration/interleave-offset/save") }} page of the list.
{% endif %}
