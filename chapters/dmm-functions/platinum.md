{#! sources: src:include/openosc/measurement/dmm/rtd.hpp; src:include/openosc/measurement/dmm/temperature.hpp; src:include/openosc/measurement/dmm/sensor_switch.hpp; src:src/measurement/dmm/session.cpp; src:src/application/instruments/meter_keys.cpp; src:src/ui/editors/meter_menu.cpp; src:src/ui/editors/meter_properties.cpp; screenshots dmm-rtd-sensor, dmm-rtd-lead !#}
{#! open: nobody on this manual has tried a platinum sensor on an instrument: the reading, the lead resistance and the offset are described from the firmware's source and from pictures made on a computer. How much the meter's own test current warms a sensor is not known. The accuracy figures are computed from the maker's resistance accuracy and were not measured. !#}
A **platinum sensor**, also called an RTD (resistance temperature detector), is a small piece of platinum whose
resistance rises as it gets warmer. The meter measures that resistance and works out the temperature from it. We have
not tried this on an instrument.

The name says what the sensor reads at 0 °C: a **Pt100** has 100 Ω there, a **Pt1000** has 1000 Ω. The meter also
knows Pt200, Pt500 and Pt2000. Take the name from the sensor or its data sheet. The meter follows the standard curve
for platinum sensors (IEC 60751) from −200 °C to 850 °C. Your sensor and its cable may be made for far less: follow its
data sheet. Check there too that the sensor is made to IEC 60751, which some sheets write as 0.00385 or 3850 ppm/°C: a platinum
sensor made to another curve agrees with the meter at 0 °C, and less and less as it warms.

### When you would use it

A platinum sensor needs no cold junction, so there is no second temperature to set. Use it for a steady temperature
that you want to know closely, such as an oven or a heat sink. A thermocouple
({{ ref("dmm-functions/temperature", "Temperature") }}) is the better choice for a very small spot, a temperature that
changes quickly, or a very high one.

::: {.callout .safety}
The sensor and its wires must touch nothing that carries a voltage. The meter measures resistance here, and a voltage
on the sensor gets into the meter's input. Do not assume that a metal sheath is insulated from the wires. Switch off
and unplug the thing you are measuring before you fix a sensor inside it.
:::

### The resistance of the leads

The meter reads over two wires. Everything in those wires counts as if it were part of the sensor: the test leads, the
clips and the sensor's own cable. This is the **lead resistance**, and it makes the temperature read too high.

How much it matters depends on the sensor. Near room temperature a Pt100 changes by about 0.39 Ω for each degree, and a
Pt1000 by about 3.9 Ω. So 1 Ω of wire that the meter does not know about reads as:

- Pt100: $\frac{1\,\Omega}{0.39\,\Omega/{}^\circ\mathrm{C}} = 2.6\,{}^\circ\mathrm{C}$, **2.6 °C** too high;
- Pt1000: $\frac{1\,\Omega}{3.9\,\Omega/{}^\circ\mathrm{C}} = 0.26\,{}^\circ\mathrm{C}$, **0.26 °C** too high.

Find the resistance of your leads first:

1. Put the black lead in **COM** and the red lead in the **V** jack. Press {{ key("MODE") }} once if the screen shows a
   waveform grid.
2. Press {{ key("F2") }} until the top left shows the zigzag of a resistor. With the leads apart, the screen shows
   {{ says("OL") }}. If the status word at the top ends with {{ says("REL") }}, a reference is set and the leads would read
   zero: give {{ key("REL") }} a short press to clear it.
3. Hold the two ends of the leads firmly together, with the clips you will use. Wait until the number settles, and write
   it down. Do not press {{ key("REL") }}.

This does not include the sensor's own cable, which you cannot reach at its far end. Its data sheet may give the
resistance for each metre; add the two wires together. The meter takes off 2.55 Ω at most. If yours comes to more, use shorter or
thicker leads and better clips, or a Pt1000, where each ohm counts for a tenth as much.

What is left over you can correct near one temperature with
{{ ref("dmm-functions/temperature-offset", "The temperature offset, and how close a reading is") }}.

### Choose the sensor and enter the number

1. Press {{ key("MENU") }} briefly, go down past {{ says("More ↓") }} to {{ menu("Measurement", "Temperature") }}, and
   press {{ key("MENU") }}. The row appears only while F4 Temperature is on (see
   {{ ref("dmm-tools/function-keys", "What F2 and F4 offer") }}).
2. On {{ menu("Measurement", "Temperature", "Sensor") }}, the first row, press {{ key("MENU") }}, choose yours with
   {{ key("↑") }} {{ key("↓") }}, and press {{ key("MENU") }}. The choices are
   {{ choices("panel/meter/measurement/meter-temperature-sensor") }}.
3. Go down to {{ menu("Measurement", "Temperature", "Lead resistance") }} and press {{ key("MENU") }}. Set your number with
   {{ key("←") }} {{ key("→") }} (fine) and {{ key("↑") }} {{ key("↓") }} (coarse), and press {{ key("MENU") }} to keep it.
   The row takes 0.00 Ω to 2.55 Ω.
4. Press {{ key("F4") }} twice: once back to the Measurement list, once to close it.

While a platinum sensor is chosen, the thermocouple's rows are not in the list.

::: {.shots}
{{ shot("dmm-rtd-sensor", "The Temperature page with Pt1000 chosen in the Sensor row.") }}

{{ shot("dmm-rtd-lead", "Lead resistance set to 0.35 Ω.") }}
:::

### Measure

1. With the black lead in **COM** and the red lead in the **V** jack, join the sensor's two wires to the two leads with
   clips. Either way round is right.
2. Press {{ key("F1") }} for the voltage group. Then press {{ key("F4") }} until the thermometer symbol shows: DC
   millivolts, AC millivolts, then temperature.
3. Put the sensor where you want to measure, wait until the number stops moving, and read it.

The screen shows the temperature in the unit set in the last row of the Temperature page, with the thermometer symbol
and {{ says("COM+V") }}. It does not name the sensor: look at the Sensor row. The meter chooses the range by
itself. {{ key("HOLD") }}, {{ key("REL") }} and the {{ ref("dmm-tools/statistics", "statistics") }} work as on other
readings. Changing the sensor, the lead resistance, the offset or the unit starts them again.
{{ ref("dmm-functions/temperature-offset", "How close is it?") }} says how far off the number can be.

### What can go wrong {.checks}

- **OL, and {{ says("OVERLOAD") }} at the top.** The resistance is outside what the chosen sensor can have: a broken
  wire or a loose clip, the two wires touching, or the wrong Pt number. Read the sensor's resistance (press
  {{ key("F2") }} until the zigzag shows): at 20 °C a Pt100 has about 108 Ω and a Pt1000 about 1078 Ω, which the screen writes as 1.078 kΩ.
- **A temperature far from the truth, but no OL.** The Sensor row may name another Pt number, such as Pt200 for a Pt100.
- **Always a little high or low.** Check Lead resistance and
  {{ ref("dmm-functions/temperature-offset#offset", "Temp offset") }}.
- **A sensor with three or four wires.** Wires of the same colour usually go to the same end of the element. Use one
  from each end; the data sheet shows which is which.
- **{{ key("F4") }} skips temperature.** F4 Temperature is off.

::: {.callout .try}
With the sensor lying on the table, read its resistance (press {{ key("F2") }} until the zigzag shows), then press {{ key("F4") }} until the thermometer shows its temperature.
A Pt1000 that reads near 1.078 kΩ should show about 20 °C.
:::
