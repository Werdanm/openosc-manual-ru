{#! sources: wiki:Bode-Analyzer; circuits/circuits.yml (rc-lowpass); src:src/application/bode.cpp; src:src/application/data_display.cpp; src:src/application/bode_csv_file.cpp; src:include/openosc/settings/bode_preferences.hpp; src:include/openosc/acquisition/bode.hpp; src:src/acquisition/bode.cpp (the gain from the volts at the probe tips; no CH1 reference); src:src/acquisition/bode_analysis.cpp (the −3 dB points from the highest gain); src:src/ui/components/bode_view.cpp; screenshot bode-results; screenshot bode-table; locales/en.json !#}
{% set c = circuits["rc-lowpass"].facts %}
A **sweep** is one run of the analyzer. It plays a sine wave at each frequency in turn, measures the
circuit at each one, and draws the result.

::: {.callout .safety}
First go through {{ ref("scope-bode/wire", "Wire the circuit and check the level") }}. It says which circuits you may
connect, compares the sine with what the circuit's input can take, and puts the generator's signal lead on last. The steps
below begin with all of that done.
:::

### Open the analyzer

1. On the oscilloscope screen, press {{ key("F4") }} when the label above it reads {{ says("Analyze") }}. If it reads
   {{ says("Cursor") }}, press {{ key("F4") }} and then {{ key("MENU") }}.
2. Choose {{ says("Bode (FRA)") }} and press {{ key("MENU") }}. The setup rows open.

If they do not, a message says why:

- {{ says("Press RUN first: Bode needs a running capture") }}: the top line says {{ says("STOP") }}. Press {{ key("HOLD") }}.
- {{ says("Enable CH1 and CH2 for Bode") }}: switch both channels on.
- {{ says("Turn Interleave CH1 off for Bode") }}: the analyzer checks the record, not the setting. Press {{ key("HOLD") }} to
  stop, and again to run, so that a new record is taken. If the message comes again, set the
  {{ ref("settings/device/performance/interleave-ch1", "Interleave CH1 row") }} to {{ says("Off") }} and take one more.

While a sweep runs, the instrument sets both channels to AC coupling, and it puts your coupling back when the
sweep ends.

### The setup rows

The setup rows keep their values when you switch off. {{ says("Drive") }} and {{ says("Sampling") }} are pages of their own: press {{ key("MENU") }} on the row to open one, and {{ key("F4") }} to come back.

| Row | What it sets | Default |
| --- | --- | --- |
| {{ says("Start") }}, {{ says("Stop") }} | The lowest and highest frequency, from the steps 1, 2 and 5 times a power of ten (for example 10 kHz, 20 kHz or 50 kHz). The top is limited by the highest frequency the generator can play. | 100 Hz, 100 kHz |
| {{ says("Points/decade") }} | How many points are measured in each factor of ten: 5, 10, 20 or 50. | 10 |
| {{ says("Settle") }} | On the {{ says("Sampling") }} page: how long to wait after each frequency change before measuring: 0, 20, 50, 100, 200, 500, 1000 or 2000 ms. Give slow circuits more time. | 50 ms |
| {{ says("Averages") }} | On the {{ says("Sampling") }} page: how many records are averaged at each point: 1, 3 or 10. | 1 |
| {{ says("Drive") }} | A page with the level of the sine wave. The first choice is the generator's own level, shown as GEN with that level. | GEN |
{% if board.id == "zt703s" %}
| {{ says("Custom low code") }}, {{ says("Custom high code") }} | Shown only when Drive is Custom. DAC codes from 0 to 4095. | 0 and 1600 |
{% endif %}

{% if board.id == "zt706s" %}
On the ZT-706S the sweep plays the amplitude of the generator screen. To change it, take the signal lead off the circuit
first, and check the new one as you checked the first.
{% else %}
On the ZT-703S, GEN is the level of the generator screen. The other choices of Drive are Dedicated, Low, High and Custom
({{ ref("generator/level-dac", "Output level") }}). Before you use one, take the signal lead off the circuit, set the same
level on the generator screen, and check it as you checked the first.
{% endif %}

### Run the sweep

1. Choose {{ says("Run sweep") }}. The value beside it is the level that will play: it must be the one you checked.
   Press {{ key("MENU") }}. The sweep starts.
2. Wait. At low frequencies one capture can take several seconds.
3. To stop early, press {{ key("F1") }}. The points measured so far stay on the plot and in the table. A file is written
   only when you save one ({{ ref("scope-bode/run#save", "Save the sweep") }}).

When the sweep ends, the plot is on the screen. {{ key("F2") }} goes back to the setup rows. Three more now stand at their
end: {{ says("Show plot") }}, {{ says("Results") }} and {{ says("Save CSV") }}. Press {{ key("↓") }} past the rows above them;
{{ says("More ↓") }} at the foot of a page says that there is more.

### Read the plot

On the Bode screen the keys do this:

| Key | What it does |
| --- | --- |
| {{ key("F1") }} | Runs the sweep, or stops it while it runs. |
| {{ key("F2") }} | Opens the setup rows. It does nothing while a sweep runs. |
| {{ key("F3") }} | Changes the view. The label above it names the view it goes to: Gain, Phase, Table or Plot. |
| {{ key("F4") }} | Leaves the Bode screen. The oscilloscope comes back as it was. |
| {{ key("MENU") }} | Switches the active cursor between A and B. |
| {{ key("←") }} and {{ key("→") }} | Move the active cursor from one point to the next. |
| {{ key("↑") }} and {{ key("↓") }} | Jump between the markers on the plot. In the table they turn the page. |
| {{ key("MODE") }} | Leaves the Bode screen, as {{ key("F4") }} does. |

The cursors A and B mark points. The top line gives the frequency, gain and phase at the active cursor, and
Δ B−A gives the difference between them.

{{ shot("bode-table", "The first page of the table, with its point numbers, frequencies, gain in dB and phase in degrees.") }}

### Read the table and the results

The table has one row for each point, with its frequency, gain in dB and phase in degrees. A point marked
{{ says("low CH2") }} has too small a response on CH2 to report a phase. A point marked {{ says("part avg") }} has fewer good records than you asked for in {{ says("Averages") }}.

Unusable points show a message, such as {{ says("CH1 clipped") }} or
{{ says("CH2 clipped") }}. Clipped means the signal is bigger than the range the channel shows. Use a larger
V/div on that channel, so the whole wave fits, and run the sweep again.

To open the Results page, press {{ key("F2") }}, choose {{ says("Results") }} and press {{ key("MENU") }}. It
lists the peak gain, the points where the gain is 3 dB down, the bandwidth between them, and the gain and phase
margins.

{{ shot("bode-results", "The rows of the Results page. This picture has nothing measured, so every value shows two dashes.") }}

A result can stay blank without a fault: all of them are worked out from the points of your sweep only.

- **The −3 dB points** lie 3 dB below the highest gain in the sweep (for a notch filter, the highest gain on each side of
  the notch). The bandwidth is the distance between the two.
    - A band-pass filter has its peak in the middle, and gives both if the sweep reaches far enough to each side.
    - A low-pass filter of one resistor and one capacitor only falls: it gives one point, and the bandwidth stays blank.
      Start its sweep well below the cutoff, where the curve is flat.
    - A low-pass with a coil or an amplifier in it can rise to a peak just below its cutoff. The figures are then counted
      from that peak, and there can be two points and a bandwidth.
- **The gain margin** is how far below 0 dB the gain is at the frequency where the phase crosses −180°. **The phase margin** is
  180° plus the phase at the frequency where the gain crosses 0 dB. Each stays blank if its crossing is not inside the
  sweep. They speak of stability only when the sweep measured the loop gain of a feedback loop.

The closer the sweep's points, the better the −3 dB points: at 10 points per decade each point is about 26 % above the one
before it, at 50 about 4.7 %. For a narrow peak, set {{ says("Points/decade") }} to 50, set
{{ says("Start") }} and {{ says("Stop") }} close around the peak, for example 10 kHz and 20 kHz for one at 16 kHz, and run the
sweep again.

### A finished example

Your own sweep of {{ ref("practice/rc-lowpass", "the low-pass practice circuit") }} should show this shape: the gain falls to about −3 dB at the cutoff, {{ c.cutoff }}, where the phase lags by about {{ c.lag_cutoff }}. For such a filter, people call the cutoff itself its bandwidth.

{{ shot("bode-lowpass", "A finished sweep calculated by the firmware's screen test for the low-pass filter of the practice circuit, 1 kΩ and 100 nF. It is calculated, not measured.") }}

{% if board.id == "zt706s" %}{{ shot("bode-lowpass-results-706", "The Results page of that calculated sweep. Bandwidth and both margins are dashes: the peak is at the bottom of the sweep, so only one -3 dB point exists, and neither margin has a crossing inside the sweep.") }}{% else %}{{ shot("bode-lowpass-results-703", "The Results page of that calculated sweep. Bandwidth and both margins are dashes: the peak is at the bottom of the sweep, so only one -3 dB point exists, and neither margin has a crossing inside the sweep.") }}{% endif +%}

### Save the sweep

{{ place("save") }}Press {{ key("F2") }}, choose {{ says("Save CSV") }}, the last of the setup rows, and press {{ key("MENU") }}. The file
goes to `/openosc/FRA`, one row for each point measured, named FRA with five digits and ending in .CSV. It holds the
points of the last sweep, finished or stopped early. Save before you start another: a new sweep clears them. Before you
plug in a USB cable to copy the file, take every lead off the circuit:
{{ ref("safety/usb-not-isolated#before-cable", "What to do") }}.

### What can go wrong {.checks}

- **{{ says("Not for a current probe: set Type to Voltage") }}**: a channel is set up for a current clamp. See
  {{ ref("scope-measure/current-probe", "Current on the oscilloscope with a clamp") }}.
- **{{ says("Bode: Stop must be above Start") }}**: the two frequencies are the wrong way round.
- **{{ says("Bode stopped: generator refused the frequency") }}**: the generator could not play one of the
  frequencies. Check its amplitude and frequency on its screen.
- **{{ says("Bode: GEN amplitude is 0 V") }}**: the generator is set to zero, so there is nothing to measure.
- **A flat plot** may mean that the sweep does not reach the circuit's cutoff. Change {{ says("Start") }} and
  {{ says("Stop") }} in the setup rows. At 0 dB all the way, look whether both probe tips sit on the same point.
- **The whole curve lies 20 dB too high or too low**, and its shape looks right: one channel's {{ says("Probe") }} row does not
  match the switch on its probe. To test it, sweep with both tips on the circuit's input: about 0 dB and 0° at every point.
- **{{ says("no CH1 reference") }}** in the table: the signal on CH1 is missing or very small. Check that the generator's
  signal lead and the tip of the channel 1 probe both sit on the circuit's input, and that the level is not close to zero.
  A 1 kHz square on CH1 while no sweep runs is the 1 kHz reference, not your signal.

::: {.callout .try}
Change {{ says("Points/decade") }} to 5 and run the sweep again. The table gets shorter.
:::
