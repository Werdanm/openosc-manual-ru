{#! sources: docs/SCOPE_MATH.md; src:include/openosc/ui/scope/channel_filter.hpp; src:src/ui/scope/source.cpp; src:include/openosc/acquisition/sample_plan.hpp; src:src/ui/scope/traces.cpp; src:src/ui/scope/projection.cpp; src:src/ui/scope/phosphor.cpp; src:src/ui/editors/cutoff_keypad.cpp; src:src/application/instruments/scope_editor_keys.cpp; release:v0.24.5; locales/en.json; screenshots scope-channel-filter, channel-filter-2, channel-filter-keypad, scope-channel-filter-cutoff !#}
{#! open: We have not tried the channel filters or the cutoff keypad on an instrument. !#}
A **filter** takes one part of a signal out of the picture: the fast part, the slow part, or the hum of the mains. CH1 and
CH2 each have their own. A filter changes what is drawn, not what reaches the input. We have not tried the filters on an
instrument: this section comes from the firmware's guide and source.

**What it is for.** Seeing one thing in a signal that has two things mixed together.

| {{ says("Filter") }} | What it does | Use it when |
|---|---|------|
| {{ says("Low-pass") }} | Keeps what is slower than the cutoff and weakens what is faster | Fuzz or sharp spikes cover a slow signal |
| {{ says("High-pass") }} | Keeps what is faster than the cutoff, weakens slow drift, and takes out the steady level | A small fast ripple sits on a level that wanders |
| {{ says("Notch 50 Hz") }}, {{ says("Notch 60 Hz") }} | Takes out mains hum at 50 or 60 Hz, and at two and three times that | A long lead picks up hum from the wiring around you |

{{ says("Off") }} is the starting setting. Choose the notch that matches the mains where you are.

::: {.callout .jargon}
The **cutoff** is the frequency where a filter starts to bite: a sine at exactly the cutoff comes out at about 71 % of its
height. **Mains hum** is a wave at the frequency of the wall power, which a lead picks up from wiring nearby.
:::

The same filters can also draw a third trace and leave the channel as it is:
{{ ref("scope-measure/math-functions", "MATH: multiply, integrate and filter") }}.

### A worked case

**When would I use it?** A sensor gives a 1 kHz sine, and fuzz at about 50 kHz covers it. To see the sine, you
choose {{ says("Low-pass") }} with a cutoff of 5 kHz. For a sine of frequency $f$ and a cutoff $f_c$, this filter keeps
the following fraction of the height:

$$\frac{1}{\sqrt{1 + (f / f_c)^4}}$$

At 1 kHz that is 0.999: the sine is all there. At 50 kHz it is 0.010: the fuzz shrinks to a hundredth. The filtered sine
also runs a little late, about 46 µs here. A cutoff several times the signal's frequency is a sensible first try. A lower
one removes more noise, and also begins to shrink and delay the signal.

This holds only while the instrument takes more than two samples in each wave of the fuzz: here above 100 kS/s
(thousand samples per second). At a lower rate a fast wave looks like a slow one: this is **aliasing**.
Sampled at 51 kS/s, 50 kHz looks like 1 kHz, the filter cannot tell it from your sine, and no tag warns you. With a few
waves of the sine on screen the rate is far higher; a long time per division brings it down. Read it at
{{ row_path("panel/scope/acquisition/counter-sample-rate") }}.

### Set a filter

1. Get the signal on screen in the {{ says("Y-T") }} view.
2. Press {{ key("F1") }} until the card reads {{ says("Scale CH1") }} (or CH2), then press {{ key("MENU") }}. The Channel
   panel opens.
3. Check that the {{ says("Channel") }} row names your channel.
4. Move to {{ says("Filter") }} with {{ key("↓") }} and press {{ key("MENU") }}. Pick a filter with {{ key("↑") }} or
   {{ key("↓") }} and press {{ key("MENU") }}. {{ key("F4") }} instead leaves it as it was. While
   {{ says("Filter") }} or {{ says("Cutoff") }} is selected, a line above the rows says what the filter reaches:
   {{ says("Changes the trace and its Screen measurements. Trigger, FFT, MATH and saved records use the unfiltered input.") }}
5. For {{ says("Low-pass") }} or {{ says("High-pass") }}, a {{ says("Cutoff") }} row appears under {{ says("Filter") }}.
   Move to it and press {{ key("MENU") }}. A keypad titled {{ says("CH1 cutoff frequency") }} opens (CH2 for channel 2).
   It shows the cutoff in force, which is 1 kHz until you change it.
6. Type the number. The arrows move the frame, and {{ key("MENU") }} presses the framed key. Your first digit replaces
   what is shown. The keypad's `<-` key, or {{ key("F2") }}, deletes the last character.
7. Choose the unit: the {{ says("Hz") }}, {{ says("kHz") }} or {{ says("MHz") }} key on the keypad, or {{ key("F1") }} until
   it shows.
8. Press {{ says("Enter") }} on the keypad, or {{ key("F3") }}. The keypad closes. {{ key("F4") }} instead goes back
   without changing the cutoff.
9. Press {{ key("F4") }} until you are back on the picture, and look for the tag at the bottom left.

The cutoff is kept to four significant digits. Outside its range the keypad stays open and says
{{ says("Cutoff: 10 Hz to 50 MHz") }}.

::: {.shots}
{{ shot("filter-menu", "The Channel panel with a low-pass on CH1: the Cutoff row stands under Filter. From the firmware's own screen test.") }}

{{ shot("filter-keypad", "The keypad for the cutoff. The keys under the screen read Unit, Delete, Enter and Back.") }}
:::

### Read the tag

Each filtered channel whose trace is on has a tag at the bottom left of the plot, in its colour, CH1 above CH2. It appears
in the {{ says("Y-T") }} and {{ says("Y-T+FFT") }} views. A tag such as `CH1 Low-pass 5kHz` means that the filter is
applied.

For a less busy plot, switch off {{ says("Show filter details") }} at
{{ row_path("panel/scope/display/controls-filter-details") }}. The tag then shrinks to a mark, as on a narrow plot: `LPF`, `HPF`, `N50` or
`N60`, the last two for the notches. The filter keeps working, and the reason for an unfiltered trace still
shows in words.

::: {.shots}
{{ shot("filter-lowpass", "A filter applied: the CH1 sine is smooth, and the tag names the filter and its cutoff. A made-up signal from the firmware's screen test.") }}

{{ shot("filter-refused", "A filter that could not be applied: the trace is still noisy, and the tag on a coloured background gives the reason.") }}
:::

### What the filter reaches

| Uses the filtered trace | Uses the input as it arrives |
|---|---|
| The drawn trace, averaging, persistence and peak hold | The trigger and the frequency counter, with every readout that comes from it: `FC`, and `f` and `T` when {{ says("Short window f/T") }} takes them {{ says("From the counter") }} |
| Other readouts with {{ says("Measure over") }} set to {{ says("Screen (visible window, fast)") }} | Readouts set to {{ says("Full record (every point)") }} |
| A reference captured from the trace | MATH, FFT, waterfall, X-Y and the eye diagram |
| | Protocol decoders, remote measurements, saved records and the waveform clone |

What this means for you:

- The trigger still sees the noise that you took out of the picture.
- A notch cannot tell hum from a signal of your own at the same frequencies. On 50 Hz mains it also takes out the
  100 Hz ripple of a power supply. Look at the trace without the filter before you conclude anything.
- Low-pass and high-pass shift a wave in time, so a filtered edge can sit beside the trigger marker.
- A filtered channel draws its ordinary trace in place of the Phosphor modes.
- The {{ says("CLIP") }} mark still follows the input: a filter does not hide a signal that is too large for the range.
- Readouts of a filtered trace are worked out from values rounded to the converter's steps.

### What can go wrong {.checks}

| What you see | What to do |
|------|------|
| {{ says("CH1 unfiltered: sample rate too low") }}, on a coloured background. The trace is unfiltered | Half the sample rate must be above the cutoff or the notch frequency. Shorten the time per division, which raises the sample rate, or lower the cutoff. A stopped picture keeps the rate it was taken with: press {{ key("HOLD") }} to run again |
| {{ says("CH1 unfiltered: notch needs one mains period") }}, or {{ says("CH1 unfiltered: lengthen the time/div") }} | Lengthen the time per division until the screen covers at least 20 ms (50 Hz) or 16.7 ms (60 Hz). If you zoomed in, zoom out |
| `CH1 RAW` | The plot is too narrow for the reason. It is one of the two above |
| No tag at all | {{ says("Filter") }} is {{ says("Off") }}, the channel is not shown, or the view is X-Y, FFT only, waterfall or eye |
| A trace that is smoother than you expect | A filter is still set. It stays after a restart, and {{ key("AUTO") }} does not take it off. Set {{ says("Filter") }} to {{ says("Off") }} |
| The cutoff is back at 1 kHz after a restart | The cutoff is saved only while {{ says("Low-pass") }} or {{ says("High-pass") }} is chosen. With {{ says("Off") }} or a notch it is lost when you switch off: type it again |
| A spike that you expected is missing | A low-pass can take it out. Switch the filter off and look again before you decide that a circuit has no spikes |
| The picture updates slowly | On long records, filtering both channels, above all with two notches, can slow the screen |

::: {.callout .try}
Put the test signal on CH1 ({{ ref("scope-first/first-signal", "Put a signal on the screen") }}) and set
{{ says("Low-pass") }} with a cutoff of 5 kHz: the corners of the square wave round off. Try 500 Hz: the wave shrinks. Then
set {{ says("Filter") }} to {{ says("Off") }} again.
:::
