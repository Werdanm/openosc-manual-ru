{#! sources: docs/SCOPE_MATH.md; src:include/openosc/ui/scope/options.hpp; src:src/ui/scope/source.cpp; src:src/ui/scope/control_groups.cpp; src:src/ui/scope/control_properties.cpp; src:src/ui/scope/markers.cpp; src:src/ui/screens/scope_screen.cpp; locales/en.json; screenshot scope-math-lowpass; screenshot display-math-average-1 !#}
{#! open: The MATH operations beyond sum and difference have not been tried on an instrument; the text follows the firmware's source. !#}
MATH can do more than add and subtract ({{ ref("scope-measure/math-fft", "MATH and FFT") }}). It can multiply or divide
the two channels, or work on one: add it up over time, take its slope, filter or average it. One operation runs at a time.

**What it is for.** To see a quantity that no probe can touch, such as the power a load takes, or to clean a trace.

**When would I use it?** You want that power as a curve, or what is under the noise or mains hum on a signal.

We have not tried these operations: this is what the firmware does. To see it on your instrument, start with the test
signal ({{ ref("scope-first/first-signal", "Put a signal on the screen") }}), whose shape you know: {{ says("Low-pass") }} rounds
its corners, and {{ says("Derivative") }} shows a spike at each edge.

::: {.callout .safety}
The ground clips of the two probes are joined inside the instrument.
Put **both ground clips on the circuit's one common point**. If you do not know which point that is, or that the circuit is
separated from mains, stop. See
{{ ref("safety/usb-not-isolated#what-to-do", "What to do") }}.
:::

### Choose an operation

1. Get the signal on screen in the {{ says("Y-T") }} view. Multiply and divide need both channels on; the others need one.
2. Press {{ key("F4") }} (with {{ ref("scope-measure/cursors", "cursors") }} on, then also {{ key("MENU") }}). Choose
   {{ says("Display") }}, then {{ says("MATH") }}.
3. On the {{ says("MATH") }} row, choose the operation. Rows appear where they apply: {{ says("Input") }} (the channel, for
   a one-channel operation), {{ says("Cutoff") }} (the two filters) and {{ says("Points") }} (the average).
4. {{ says("MATH coupling") }}: {{ says("DC") }} draws the result as it is; {{ says("Remove DC") }} takes out the average
   of what is on screen.
5. Press {{ key("F4") }} until you are back on the waveform.
6. To size the trace, press {{ key("F1") }} until the card reads {{ says("Scale MATH") }}, then {{ key("↑") }} or
   {{ key("↓") }}. {{ key("MENU") }} then opens its page again. With a long unit such as V/s, the time per division moves
   to the second card.

{{ shot("meas-math-panel", "The MATH page set to Average. The rows on it change with the operation. From the firmware's own screen test.") }}

MATH works on the input without the channel's own filter ({{ ref("scope-controls/filter", "Filter a channel") }}).

### What each operation gives

| {{ says("MATH") }} | The trace shows | Unit |
| --- | --- | --- |
| {{ says("CH1×CH2") }} | The two voltages multiplied | V² |
| {{ says("CH1÷CH2") }} | How many times CH2 goes into CH1 | none |
| {{ says("Integral") }} | The area under the input, from the left edge of the screen | V·s |
| {{ says("Derivative") }} | How fast the input rises or falls | V/s |
| {{ says("Low-pass") }} | The slow part; fast noise is weakened | V |
| {{ says("High-pass") }} | The fast part; the steady level is taken out and slow drift is weakened | V |
| {{ says("Notch 50 Hz") }}, {{ says("Notch 60 Hz") }} | The input with mains hum taken off | V |
| {{ says("Average") }} | The mean of the {{ says("Points") }} samples around each point | V |

On a channel set up for a current clamp
({{ ref("scope-measure/current-probe", "Current on the oscilloscope with a clamp") }}) the input is in amperes, and so are
the results: A, A·s or A/s, and A² for two currents multiplied. With a voltage on one channel and a current on the other,
{{ says("CH1×CH2") }} is power in watts, and {{ says("CH1÷CH2") }} is in ohms (voltage divided by current) or in siemens, S
(current divided by voltage). The ohms are the load's resistance only where the current follows the voltage in proportion, as
in a resistor. With a capacitor, a coil or a motor the number changes from moment to moment, and runs off the screen where
the current passes zero. {{ says("CH1+CH2") }} and {{ says("CH1-CH2") }} need the same {{ says("Type") }} on both channels:
otherwise they show {{ says("MATH N/A") }}.

A channel without a calibration gives counts (cnt), not volts. The tag at the trace's zero, on the left edge, shows M with
a mark for the operation.

{{ shot("meas-math-lowpass", "Low-pass on a noisy sine: CH1 is the yellow trace, the MATH result the green one. It is smooth, and it runs a little late. A made-up signal from the firmware's screen test.") }}

### Power, charge and slope

A voltage probe cannot read a current, but a small resistor $R$ in the load's negative lead turns the current $I$ into a
voltage, $I \cdot R$. Choose it for the largest current the load can draw, switching on included. The load loses that
voltage, so keep it small, a fiftieth of the supply, say. The resistor turns $I^2 \cdot R$ into heat: take one rated for at
least twice that. At 0.1 A, 1 Ω drops 0.1 V and heats with 0.01 W, which any resistor takes. At 2 A it would drop 2 V and
heat with 4 W, which burns a small one; 0.1 Ω drops 0.2 V and heats with 0.4 W: take a 1 W type.

1. Switch the circuit's supply off and go through {{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}.
   Put the resistor in the load's negative lead.
2. Put both ground clips on the resistor's end at the supply's negative, the CH2 tip on its other end, and the CH1 tip on
   the positive end of the load. For CH2's small voltage, use X1 and {{ says("1:1") }}.
3. Set {{ says("Coupling") }} of both channels, and {{ says("MATH coupling") }}, to {{ says("DC") }}. Switch the supply on.

With $R$ in ohms:

$$P = \frac{V_{\mathrm{CH1}} \cdot V_{\mathrm{CH2}}}{R}$$

The {{ says("CH1×CH2") }} reading divided by $R$ is the power in watts, the resistor's own small share included. The MATH trace
has no readout: count the divisions it stands above its zero tag, and multiply by the scale on the
{{ says("Scale MATH") }} card.

{{ says("Integral") }} of CH2 then gives the charge since the left edge, in coulombs (amperes times seconds):

$$Q = \frac{1}{R} \int V_{\mathrm{CH2}} \, dt$$

{{ says("Derivative") }} gives the slope $\frac{\Delta V}{\Delta t}$, and from it the current into a capacitor $C$:

$$I = C \cdot \frac{\Delta V}{\Delta t}$$

A 1 µF capacitor whose voltage rises at 2000 V/s takes 2 mA.

### The limits of each

- **Integral.** It starts from zero at the left edge, so moving the picture sideways changes it.
- **Derivative.** It takes the change across about one screen column. Noise stands out more when you zoom in.
- **Low-pass and High-pass.** {{ says("Cutoff") }}, from 10 Hz to 1 MHz, is where a sine comes out at about 71 % of its
  size. After {{ says("Low-pass") }} a wave runs late against the input, after {{ says("High-pass") }} a sine runs ahead of
  it. Near the start of a capture the filter may still be settling.
- **Notch.** It estimates the hum, and its second and third harmonics, from what is on screen, and takes off only that.
- **Average.** {{ says("Points") }} goes from 2 to 1024, doubling each time. More points also flatten short pulses.

### What can go wrong {.checks}

When there is no trace, the plot shows a message instead. A narrow plot uses the shorter form.

| Message | What to do |
| --- | --- |
| {{ says("MATH N/A") }} | Switch on the channel, or both channels, that the operation needs. Without a calibration, give both the same volts per division and probe row |
| {{ says("MATH: cutoff above half the sample rate") }}, or {{ says("MATH: cutoff too high") }} | Choose a lower {{ says("Cutoff") }}, or shorten the time per division, which samples faster. A notch shows this too when the time per division is very long: shorten it |
| {{ says("MATH: needs one mains period on screen") }}, or {{ says("MATH: lengthen the time/div") }} | Lengthen the time per division until the screen covers at least 20 ms (50 Hz) or 16.7 ms (60 Hz) |

With a trace on the screen:

- **The power is ten times out.** A probe row does not match the switch on its probe. See
  {{ ref("scope-first/probe", "The probe") }}.
- **The integral climbs or falls all the time.** With a steady current that is right: the charge adds up. Switch the circuit
  off and look again: what still climbs is an offset of the instrument or the clamp. Take that slope off your reading. AC
  coupling would also remove the steady current whose charge you count.
- **The divided trace runs off the screen.** CH2 is nearly zero there, within half a step of the converter.
- **Some hum remains after a notch.** The mains frequency has drifted from 50 or 60 Hz.
