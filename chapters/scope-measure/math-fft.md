{#! sources: src:src/acquisition/spectrum.cpp; wiki:Oscilloscope; wiki:USB-and-Remote-Mode; zoyi:safety instructions (PDF p6); release:v0.23.11; src:include/openosc/acquisition/spectrum_thd.hpp; src:src/acquisition/spectrum_thd.cpp; src:src/ui/scope/control_properties.cpp; src:src/ui/scope/control_groups.cpp; src:src/application/instruments/analyze_keys.cpp; src:src/ui/components/scope_footer.cpp; src:src/ui/scope/spectrum_drawing.cpp; locales/en.json; screenshots meas-fft, meas-ytfft !#}
**MATH** draws a third trace, made from one channel or from both. **FFT** turns a waveform around: it
shows which frequencies are in it.

### Add or subtract two channels

Use it to see the difference between two points of a circuit, or the sum of two signals.

::: {.callout .safety}
To look at the difference between two points of a circuit, put **both ground clips on the circuit's
ground**, and the two probe **tips** on the two points. If you do not know which point is the circuit's ground, stop. **Never** put a ground clip on either of the
two points: the two clips are joined inside the instrument, so that can short the circuit. See
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
:::

1. Switch on both channels. See {{ ref("scope-controls/vertical", "Volts per division") }}.
2. Press {{ key("F4") }}. {{ says("ANALYZE") }} opens. (With {{ ref("scope-measure/cursors", "cursors") }} on,
   {{ key("F4") }} selects the {{ says("Cursor") }} card instead: press {{ key("MENU") }} as well.) Choose
   {{ says("Display") }}, then {{ says("MATH") }}.
3. On that page, set {{ says("MATH") }} to {{ says("CH1+CH2") }} or {{ says("CH1-CH2") }}.
4. Press {{ key("F4") }} until you are back on the waveform.

The other choices on that row, which multiply, integrate, filter and more, are in
{{ ref("scope-measure/math-functions", "MATH: multiply, integrate and filter") }}.

A third trace appears, or {{ says("MATH N/A") }} if one channel is off. To change its size, press {{ key("F1") }} until the
MATH trace is selected, then {{ key("↑") }} or {{ key("↓") }}. {{ says("MATH coupling") }} on the
same page removes its steady offset with {{ says("Remove DC") }}. The difference is made from two inputs that share one
ground. Count the farthest each input gets from zero, either way, spikes included, as in
{{ ref("safety/limits", "What the inputs can take") }}, and keep it within that input's limit, even when the difference on the
screen is small.

### What a spectrum is

A waveform shows voltage against time. A **spectrum** shows strength against frequency. A pure tone
(a sine wave) is one tall spike at its own frequency. A square wave that is high for half of each cycle (a 50 % duty
cycle) has a spike at its frequency and smaller ones at three, five, seven times that frequency, and none at even
multiples. A noisy signal fills the bottom with grass.

::: {.callout .jargon}
**FFT** (fast Fourier transform) is the calculation that finds the frequencies in a waveform.
**dBFS** is a scale of strength measured downwards from the largest signal the instrument can record,
which is 0.
:::

### Look at one

Use the instrument's own test signal ({{ ref("scope-first/first-signal", "Put a signal on the screen") }}).

1. Get the square wave on screen.
2. Open {{ says("ANALYZE") }} with {{ key("F4") }} (cursors on: then {{ key("MENU") }}), choose {{ says("FFT spectrum") }}
   and press {{ key("MENU") }}. The screen switches to the FFT view and the FFT settings open.
3. Check that {{ says("FFT source") }} names the channel with the signal. Press {{ key("F4") }} to close the settings,
   and again until you are back on the picture.

{{ shot("meas-fft", "The spectrum of a 1 kHz square wave at 5 ms per division. The tall spikes stand at 1, 3, 5 kHz and so on up to 15 kHz, each lower than the one before. The three low ones, near 10, 12 and 14 kHz, stand where even multiples would, but they are 31, 29 and 27 kHz from beyond the right edge, folded back (A line in the wrong place, below). A made-up signal from the firmware's screen test.") }}

The top line names the channel, window and number of points. The first page of the boxes above shows {{ says("Pk") }}, the frequency of the tallest
spike, on the dB scales with its level, and the frequency covered by one division. {{ key("REL") }} turns to the readouts page: frequency and peak to peak voltage. While cursors are on, a page with the value at each cursor comes first ({{ ref("scope-measure/cursors", "Cursors") }}), and {{ key("REL") }} turns from it to {{ says("Pk") }}.

To count the spikes, make the time per division 5 ms, as in the picture: if the F1 card is not lit, press {{ key("F1") }}
once, then {{ key("←") }} or {{ key("→") }} until the card reads `5ms`. On a good square wave the spikes sit at
odd multiples of the first one.

The FFT settings are:

| Row | Choices, with the starting setting first |
|---|---|
| {{ says("FFT window") }} | {{ says("Hann") }}, {{ says("Rectangular") }}, {{ says("Hamming") }}, {{ says("Blackman") }} |
| {{ says("FFT scale") }} | {{ says("dBFS") }}, {{ says("dBV") }}, {{ says("dBu") }} or {{ says("Linear") }} |
| {{ says("FFT remove DC") }} | On or off. On takes out the steady part of the signal |
| {{ says("FFT full rate") }} | Off covers the whole capture; on uses one short stretch of it, for a wider range of frequencies |
| {{ says("FFT averages") }} | {{ says("Off") }}, 4, 16 or 64 pictures averaged |
| {{ says("THD") }} | {{ says("Off") }}, {{ says("THD") }}, {{ says("THD+N") }} or {{ says("SINAD") }}: how clean the tallest tone is |

The spectrum is worked out from $N = 2048$ points; the top line shows it. A capture usually holds more. With
{{ says("FFT full rate") }} off, every $d$ points of the capture are combined into one: $d$ is the number of captured points
divided by $N$, rounded down. With it on, $N$ neighbouring points are used as they are, and $d$ is 1.

What {{ says("dBV") }} and {{ says("dBu") }} measure, and how to read the distortion, is in
{{ ref("scope-measure/fft-levels", "Levels and distortion in a spectrum") }}.

To see waveform and spectrum at once, open {{ says("ANALYZE") }} the same way, choose {{ says("Display") }}, then
{{ says("View") }}, and set it to {{ says("Y-T+FFT") }}.

{{ shot("meas-ytfft", "Waveform and spectrum together: a 2 kHz sine in yellow, and its spectrum in green along the bottom, with one tall spike near the left edge. A made-up signal from the firmware's screen test.") }}
To leave the FFT, set
{{ says("FFT source") }} to {{ says("Off") }} or {{ says("View") }} to {{ says("Y-T") }}. {{ says("View") }} also offers {{ says("Waterfall") }}: {{ ref("scope-measure/waterfall", "The FFT waterfall") }}.

### If the spectrum looks odd

- **A tall spike at the far left.** That is the steady part of the signal. A wave that goes from a low level to a high one has one
  too. Its mean is $\text{low} + \text{duty} \cdot (\text{high} - \text{low})$: with the low at 0 V and 25 % duty, a quarter of the high level. Check that {{ says("FFT remove DC") }} is on.
- **Even multiples of the frequency.** On a square wave they often point to a duty cycle that is not 50 %. Look at the
  waveform and read {{ says("Duty") }} ({{ ref("scope-measure/readouts", "Automatic measurements") }}). At 25 % duty, on the
  {{ says("Linear") }} scale of {{ says("FFT scale") }}, the second spike is about 71 % as tall as the first, and the fourth
  is missing. To set the duty, see {{ ref("generator/waveforms", "Set the duty of a square wave") }}. If it reads 50 %, look
  for rising and falling edges of different steepness, a top or bottom cut off, or a second signal.
- **A line in the wrong place.** Frequencies above half the sample rate cannot be shown: what is left of them folds back
  into the spectrum at a lower frequency. When $d$ is above 1, take the sample rate divided by $d$ instead. The picture then
  ends at three eighths of that: beyond it, folded lines could not be told apart. The sample rate stands at
  {{ row_path("panel/scope/acquisition/counter-sample-rate") }}; less time per division raises it.
- **No more detail after zooming.** Zooming a stopped trace adds no samples. The step from one line of the spectrum to the
  next is the sample rate divided by $d \cdot N$. With {{ says("FFT full rate") }} off, that is about one divided by the time
  the capture lasts: a capture of 10 ms has lines about 100 Hz apart. For finer lines, take a longer capture: choose more time
  per division.
- **Nothing at the frequency you expect.** The screen covers a limited range; change the time per division
  and look again.
