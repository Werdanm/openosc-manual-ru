{#! sources: wiki:Oscilloscope; wiki:Controls; docs/SCOPE_MATH.md; src:src/ui/screens/scope_status.cpp; src:include/openosc/acquisition/measurements.hpp; src:include/openosc/acquisition/readouts.hpp; src:src/acquisition/measurements.cpp; src:src/ui/components/readout_text.cpp; src:src/ui/components/footer_pages.cpp; src:src/ui/components/scope_footer.cpp (the page of scales); src:include/openosc/ui/scope/options.hpp (it is on, with no row to switch it); src:include/openosc/ui/editors/measurement_editor.hpp; locales/en.json; screenshot trig-edge-crossing !#}
Counting divisions works, but the oscilloscope can do the arithmetic. **Readouts** are numbers
computed from the picture and shown above the grid, in the colour of their channel. Use them when
you want the frequency or size of a signal without estimating.

{{ shot("trig-edge-crossing", "The readout boxes above the grid, channel 1 on the left and channel 2 on the right, each with its frequency and its peak to peak voltage. Made-up signals from the firmware's screen test.") }}

At first each channel shows its frequency ({{ says("f") }}) and its peak to peak voltage
({{ says("Vpp") }}). Press {{ key("REL") }} to turn the page: with both channels on, the next page
shows two more per channel, {{ says("RMS") }} and {{ says("Duty") }}. With one channel on, all four
fit on one page. While {{ ref("scope-measure/cursors", "cursors") }} are on, {{ key("REL") }} also passes one page with the
value at each cursor.

After the readouts comes one more page, with the **scales**: for each channel its coupling, its probe ratio and its volts per
division. The next press of {{ key("REL") }} brings the first page back. If the readouts are gone and you see this page, press
{{ key("REL") }}. If it stays, every readout is {{ says("Off") }}: choose one as below.

On a channel set up for a current clamp
({{ ref("scope-measure/current-probe", "Current on the oscilloscope with a clamp") }}), the voltage readouts are in amperes,
and {{ says("Vpp") }} is named {{ says("Ipp") }}.

### Choose the readouts

1. Press {{ key("F4") }} to open {{ says("ANALYZE") }}. If {{ ref("scope-measure/cursors", "cursors") }} are on, {{ key("F4") }} selects
   the {{ says("Cursor") }} card instead; then press {{ key("MENU") }}.
2. Choose {{ says("Measurements") }} and press {{ key("MENU") }}. The {{ says("Channel") }} row says which channel the readout rows below it edit.
3. Choose a row such as {{ says("CH1 readout 1") }} and press {{ key("MENU") }}.
4. Pick a measurement and press {{ key("MENU") }}. Choose {{ says("Off") }} to leave a place empty.
5. Press {{ key("F4") }} until the waveform is back.

### What each one means

| Name in the list | On screen | What it is |
|---|---|---|
| Frequency | f | Repeats per second |
| Period | T | Time of one repeat |
| Peak to peak | Vpp | Highest point minus lowest point |
| Maximum, Minimum | Max, Min | The highest and lowest point |
| Mean | Avg | The average voltage |
| RMS | RMS | The effective voltage, offset included |
| AC RMS | AC | The same with the average taken out |
| Duty | Duty | Share of each repeat the signal is high |
| Pulses (rising edges) | n | Rising edges counted in the picture |
| Hardware frequency / FCNT | FC | The {{ ref("scope-measure/counter", "frequency counter") }} |
| Amplitude (Top - Bottom) | Amp | Top minus bottom. For a sine, many books call half of this the amplitude |
| Top (robust high), Bottom (robust low) | Top, Bot | Highest and lowest level, ignoring a stray spike |

::: {.callout .jargon}
**RMS** (root mean square) is the steady voltage that would heat the same resistor just as much as your wiggly one. It is a size, never negative.
:::

A cramped box may use shorter names. {{ says("Amp") }} leaves out a stray spike that
{{ says("Vpp") }} includes. If the two differ a lot, look for one on the trace.

{{ says("Measure over") }} chooses what is measured: {{ says("Screen (visible window, fast)") }},
the starting setting, or {{ says("Full record (every point)") }}, which takes longer.

{{ says("Short window f/T") }}, in the same list, is for a picture with too few repeats to give {{ says("f") }} and
{{ says("T") }}. On {{ says("From the counter") }}, with fewer than four repeats in what is measured, both come from the
{{ ref("scope-measure/counter", "frequency counter") }} instead of reading {{ says("--") }}. It starts at {{ says("Off") }}.

### When a readout lies

| You see | It means | Try |
|---|---|---|
| {{ says("--") }} | It cannot be measured | Show a few whole repeats |
| {{ says("~") }} in front of the number | An estimate. With under eight points per repeat, frequency comes from the spectrum | Use a faster time per division |
| {{ says("~") }}, with {{ says("Short window f/T") }} on {{ says("From the counter") }} | Less than one whole repeat is in view, or the count is old or not confirmed | Use a slower time per division |
| {{ says(">") }} or {{ says("<") }} after the name | The signal goes off the instrument's range, so the true value is beyond this | Use more volts per division |
| {{ says("?") }} after the name | As above, for average and RMS values | Use more volts per division |

Four more traps give believable but wrong numbers:

- **The probe ratio.** Every voltage is multiplied by it. A new instrument starts at 1:1; if your
  probe switch is at X10, set the ratio to 10:1. See {{ ref("scope-first/probe", "The probe") }}.
- **Only what is visible.** With the screen setting, zooming or moving the picture changes the numbers.
- **An old picture.** When the top line reads {{ says("STOP") }}, {{ says("SINGLE") }}, {{ says("WAIT") }} or
  {{ says("SGL WAIT") }}, the numbers belong to the picture that is kept, not to what the probe touches now.
- **Something taken away.** AC coupling removes the steady level, and with it the true {{ says("Avg") }},
  {{ says("Max") }}, {{ says("Min") }} and {{ says("RMS") }}. A {{ says("Filter") }} set on the channel can hide the steady
  level or the spikes from these readouts ({{ ref("scope-controls/filter", "Filter a channel") }}).

::: {.callout .try}
Count the divisions of one repeat of the test signal, work out the period, and compare it with the
{{ says("T") }} readout. Choose {{ says("Period") }} for one place first.
:::
