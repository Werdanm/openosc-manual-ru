{#! sources: src:include/openosc/measurement/dmm/dbm_reference.hpp; src:src/measurement/dmm/function.cpp; src:src/ui/components/meter_summary.cpp; src:src/ui/screens/meter_screen.cpp; src:src/ui/components/analog_dial.cpp; src:src/application/instruments/meter_keys.cpp; src:src/ui/editors/meter_properties.cpp; screenshots dmm-dbm-reference, dmm-dbm-reference-analog, dmm-dbm-reference-row, dmm-dbm-reference-choices, dmm-dbm-custom-row !#}
{#! open: nobody on this manual has chosen a reference on an instrument, or compared a dBm figure with another instrument. Where each preset resistance is met is general knowledge, not from the firmware. !#}
**dBm** writes the strength of a signal as a power, compared with one milliwatt. You meet it in the data of audio,
radio and test equipment. The multimeter measures volts, not power. It works the dBm figure out from the AC voltage and
a resistance that you choose, called the **reference**. We have not tried the reference rows on an instrument.

::: {.callout .jargon}
A **decibel** (dB) writes how many times one power is larger than another. +10 dB is ten times the power, +3 dB about
twice, 0 dB the same, and −10 dB a tenth. **dBm** is a figure in decibels against 1 milliwatt (0.001 W): 0 dBm is 1 mW,
and 10 dBm is 10 mW.
:::

### From volts to dBm

A voltage across a resistance turns into heat at a certain rate, the **power**, $P = V^2 / R$. Here $V$ is the RMS voltage
({{ ref("dmm-functions/ac-voltage", "AC voltage") }}) and $R$ the reference. The meter compares that power with 1 mW:

$$L_{\mathrm{dBm}} = 10 \log_{10} \frac{V^2}{R \times 0.001\,\mathrm{W}}$$

$\log_{10}$ of a number says how many times 10 is multiplied by itself to give it: $\log_{10} 10 = 1$ and
$\log_{10} 100 = 2$.

- 0.7746 V across 600 Ω: $\frac{0.7746^2}{600} = 0.001$ W. That is 1 mW, so **0 dBm**.
- 0.2236 V across 50 Ω: $\frac{0.2236^2}{50} = 0.001$ W. Also **0 dBm**.
- The first voltage, 0.7746 V, referred to 50 Ω: $\frac{0.7746^2}{50} = 0.012$ W, that is 12 mW, so **10.79 dBm**.

So a dBm figure worked out from a voltage means nothing without the resistance it was worked out for, and the screen
writes both. After the figure, **@600Ω**
means: worked out for 600 Ω.

The reference is only a number in the sum. The meter connects no resistor to your circuit, and choosing a reference does
not load it. The figure is the power the signal really gives only where the load is a resistor of that value and the
signal has no steady DC part. Such a part heats the load too, and whether the meter's AC reading includes it is not
established ({{ ref("dmm-functions/ac-voltage", "AC voltage") }}).

### Choose the reference

1. Press {{ key("MENU") }} briefly to open the Measurement list.
2. Go down past {{ says("More ↓") }} to {{ menu("Measurement", "dBm reference") }} and press {{ key("MENU") }}.
3. Choose with {{ key("↑") }} {{ key("↓") }} and press {{ key("MENU") }}. {{ key("F4") }} cancels.
4. Press {{ key("F4") }} to close the list.

::: {.shots}
{{ shot("dmm-dbm-reference-row", "The dBm reference row in the Measurement list. The values were set to draw the picture.") }}

{{ shot("dmm-dbm-reference-choices", "The end of the list of choices, with Custom last.") }}
:::

The choices are {{ choices("panel/meter/measurement/meter-dbm-reference") }}. A new instrument starts at 50 Ω. Take the
one that matches the load your signal is meant to drive:

| Nominal value | Where you meet it |
|:--|:----------|
| 4, 8, 16 Ω | loudspeakers |
| 32 Ω | many headphones |
| 50 Ω | radio and laboratory equipment |
| 75 Ω | television and video cable |
| 110 Ω | digital audio cable (the AES3 standard) |
| 300 Ω | flat two-wire aerial cable |
| 600 Ω | telephone lines and older studio audio lines |

The list also has 150 Ω, for equipment whose data names that value.

A **nominal** value is the one that equipment is named by. A loudspeaker marked 8 Ω has another resistance to AC at each
frequency, and the 50 Ω or 75 Ω of a cable does not say what is connected at its end. So with a loudspeaker the figure compares
levels; for the power itself, switch the amplifier off and put a resistor of the chosen value in the loudspeaker's place, one that is
made for that power.

The meter's AC reading is specified from 40 Hz to 1 kHz ({{ ref("reference/specifications", "Specifications") }}). A
radio, video or digital audio signal is far above that, so the meter cannot give its level. With 50 Ω, 75 Ω, 110 Ω or
300 Ω, the figure is good only for a test tone between those two frequencies.

### Your own value

1. In the Measurement list, go down to {{ menu("Measurement", "Custom dBm ref.") }} and press {{ key("MENU") }}.
2. Set the number with {{ key("←") }} {{ key("→") }} (fine) and {{ key("↑") }} {{ key("↓") }} (coarse). Press
   {{ key("MENU") }} to keep it, or {{ key("F4") }} to keep the old one.

The row takes 1 Ω to 9999 Ω; a new instrument holds 100 Ω. Entering a number also makes it the reference in use.

{{ shot("dmm-dbm-custom-row", "The row Custom dBm ref., set here to 9999 Ω, the largest it takes.") }}

### Read the level

1. Put the black lead in **COM** and the red lead in the **V** jack.
2. Press {{ key("F1") }} until the top left reads {{ says("AC") }}. Read the checks in
   {{ ref("dmm-functions/ac-voltage", "AC voltage") }} before the leads touch anything.
3. Put the leads across the signal. The dBm figure is under the digits, to the right of the frequency.

The figure appears on AC volts and AC millivolts by itself; no row switches it on. On the dial display it stands in the
middle of the dial, under the range.

::: {.shots}
{{ shot("dmm-dbm-reference", "A reading made on a computer, with the reference at 9999 Ω: 0.100 mV is -90.00 dBm.") }}

{{ shot("dmm-dbm-reference-analog", "The same on the dial display.") }}
:::

### What can go wrong {.checks}

- **No dBm figure.** The function is not AC volts or AC millivolts; {{ key("REL") }} holds a reference, so the reading is
  a difference; a current clamp is chosen ({{ ref("dmm-functions/clamp", "Current with a clamp") }}), so the reading is a current; or the reading
  is zero, {{ says("OL") }} or missing.
- **The figure differs from a data sheet.** Compare the reference after the @ sign. Check that the sheet means dBm
  and not dBV or dBu, which are compared with a voltage
  ({{ ref("scope-measure/fft-levels", "Levels and distortion in a spectrum") }}). At 600 Ω, dBm and dBu give nearly
  the same number.

::: {.callout .try}
With an AC reading on the screen from a source you used in {{ ref("dmm-functions/ac-voltage", "AC voltage") }}, change the
reference from 50 Ω to 600 Ω. The volts stay, and the dBm figure drops by 10.79.
:::
