{#! sources: src:include/openosc/acquisition/probe_attenuation.hpp; src:include/openosc/acquisition/measurements.hpp; src:src/acquisition/measurements.cpp; src:include/openosc/acquisition/frame.hpp; src:include/openosc/ui/scope/display_scale.hpp; src:src/ui/scope/source.cpp; src:include/openosc/acquisition/spectrum_level.hpp; src:src/ui/screens/scope_status.cpp; src:src/application/instruments/scope_keys.cpp; src:src/data/csv.cpp; src:src/settings/instrument_json.cpp; src:src/application/bode.cpp; src:src/application/zero_calibration.cpp; src:src/instrument/zero_calibration.cpp; docs/SCPI_DESKTOP.md; docs/SCOPE_TRIGGERS.md; wiki:Oscilloscope; wiki:Calibration; release:v0.24.7; issue:387; issue:780 !#}
{#! open: We have not tried a current clamp on the oscilloscope. This section is described from the firmware's source and documentation. !#}
With a current clamp on a channel, set up as in
{{ ref("scope-measure/current-probe", "Current on the oscilloscope with a clamp") }}, the trace is a current. This section
shows how to catch a surge that comes once, which readouts to believe when the clamp has no zero control, and what else on
the instrument then reads in amperes. We have not tried this on an instrument with a clamp.

**When would I use it?** A small motor runs on 0.5 A, yet its fuse blows now and then as it starts. You want to see how
high the current goes, and for how long.

The safety box of that section holds here too: an insulated wire, a low-voltage circuit, the clamp's own limits, and no USB
cable.

### Catch the surge of a start

1. Set up the channel, zero the clamp and close it around the wire, as that section says. Leave the circuit **off**.
2. Work out the largest current to expect. For a motor or a filament lamp, divide the supply voltage by its resistance at
   rest ({{ ref("dmm-functions/resistance", "Resistance") }}), after
   {{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}. A 12 V motor of 2 Ω can take 6 A as it
   starts. The clamp must be made for that much.
3. Press {{ key("F1") }} until the Scale card is lit and names CH1. With {{ key("↑") }} or {{ key("↓") }}, choose the amperes
   per division at which that current takes about three divisions: 2 A here. Unless you moved it, the zero line is in the
   middle, with four divisions above it.
4. With {{ key("←") }} or {{ key("→") }}, set the time per division to 20 ms. The ten divisions then cover a fifth of a
   second.
5. If the {{ says("Trigger") }} card is not lit, press {{ key("F3") }} once. Check that its source is your channel and its
   edge is rising ({{ ref("scope-trigger/edge", "Set up an edge trigger") }}). With {{ key("↑") }} or {{ key("↓") }}, move
   the level to about a quarter of the current you expect: 1.5 A here. It must stand clear of the fuzz on the empty line.
6. Press {{ key("F3") }} until the card reads {{ says("SNGL") }}. Look at the top line. It must read
   {{ says("SGL WAIT") }}. If it reads {{ says("SINGLE") }} or {{ says("STOP") }}, press {{ key("HOLD") }} and look again.
7. Switch the circuit on. The top line changes to {{ says("SINGLE") }}, and the picture stays.
8. Read the surge: from where the trace rested to its highest point, in divisions, times the amperes per division. Its
   length is from the rise to where the trace levels out, times the time per division.
9. Switch the circuit off. To take another, press {{ key("HOLD") }}, wait for {{ says("SGL WAIT") }}, then switch on again.
10. When you finish, take the clamp off the wire and press {{ key("F3") }} until the card reads {{ says("AUTO") }}. If
    the top line reads {{ says("STOP") }}, press {{ key("HOLD") }}. The channel stays in amperes until you change it: {{ ref("scope-measure/current-probe", "Go back to volts") }}.

### Readouts, when the clamp has no zero control

Without a zero control, the trace may rest a little beside the zero line with the jaws empty. Say it rests
at 0.2 A. The readouts do not know that:

| Readout | What to do |
|:-----|:---------|
| {{ says("Avg") }}, {{ says("Max") }}, {{ says("Min") }}, {{ says("Top") }}, {{ says("Bot") }}, a level cursor | Take 0.2 A away |
| {{ says("Ipp") }}, {{ says("Amp") }}, {{ says("AC") }}, and {{ says("dI") }} between two cursors | Nothing: a shift of the whole trace does not change them |
| {{ says("RMS") }} | Do not take 0.2 A away: the result would be wrong. Work it out as below |

The RMS current follows from two other readouts: the average, with the rest taken away, and {{ says("AC") }}
({{ says("AC RMS") }} in the list of measurements):

$$I_{\mathrm{RMS}} = \sqrt{I_{\mathrm{Avg}}^2 + I_{\mathrm{AC}}^2}$$

If {{ says("Avg") }} reads 0.3 A, the true average is 0.1 A. With 0.5 A on {{ says("AC") }}, the RMS current is 0.51 A.

When you are done, close the jaws on nothing once more and look where the trace rests: it can drift. How to choose the
readouts is in {{ ref("scope-measure/readouts", "Automatic measurements") }}.

### What reads in amperes

On a channel set to {{ says("Current") }}:

- The scale per division and the trigger level.
- The readouts of a level or a height, such as {{ says("Max") }} and {{ says("RMS") }}. Peak to peak is named {{ says("Ipp") }}, not {{ says("Vpp") }}.
- Level cursors. Their difference is named {{ says("dI") }}.
- The {{ ref("scope-measure/fft-levels", "FFT") }} on its {{ says("Linear") }} scale. {{ says("dBV") }} and
  {{ says("dBu") }} are levels of volts: with either chosen, the plot reads {{ says("dBFS") }}.
- {{ ref("scope-measure/math-functions", "MATH") }}: a current and a voltage can be multiplied, which gives watts, or
  divided. They cannot be added or subtracted.
- The {{ ref("scope-decode/what-decoding", "protocol decoder") }}'s thresholds.
- A saved CSV file: its column is named `ch1_amperes`, or `ch2_amperes`.
- Replies to a {{ ref("computer/remote-scope", "computer's commands") }}.

### The wrong scale on a stopped trace

Change {{ says("Probe") }}. The trace stays where it is, and its scale, readings and cursors, and files saved from it,
follow at once, also while Normal or Single waits for a trigger. After a finished
Single the change also arms the oscilloscope again, and the next trigger replaces the trace: note or save what you need
first. A change of {{ says("Type") }} applies only to the next capture.

### What refuses a current clamp

The Bode analyzer, the gain calibration and the channel match measure volts. Each refuses with
{{ says("Not for a current probe: set Type to Voltage") }}:

- {{ ref("scope-bode/run", "Bode") }}, when you choose Run sweep, if either channel is set to current.
- {{ ref("calibration/how#gain", "Gain calibration") }}, if the channel being calibrated is.
- {{ ref("calibration/match", "Match the two channels") }}, if either is.

### What can go wrong {.checks}

- **The top line stays at {{ says("SGL WAIT") }}.** The current never reached the level: lower it. Or the clamp's arrow
  points against the current, so the trace goes down: switch the circuit off and turn the clamp round.
- **It fires before you switch on.** The level stands in the fuzz of the empty line. Raise it.
- **The top of the surge is cut off.** At the edge of the grid, choose more amperes per division and take it again. Flat
  below the edge of the grid, the clamp itself has probably reached its limit: use one made for more current.
- **The trace does not level out.** The start takes longer than the screen shows. Choose more time per division.
- **OpenOSC Panel shows V.** This browser program (we read version 0.58.1) does not ask the instrument for
  {{ says("Type") }}. It labels the channel in V although the numbers are amperes: 2 V there is 2 A. Check
  {{ says("Type") }} on the instrument. Before you connect it by USB cable, read
  {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
