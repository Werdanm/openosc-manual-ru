{#! sources: src:include/openosc/measurement/dmm/temperature.hpp; src:src/measurement/dmm/thermocouple.cpp; src:src/measurement/dmm/session.cpp; src:src/application/instruments/meter_keys.cpp; src:src/ui/editors/meter_properties.cpp; this manual: reference/specifications (the maker's resistance accuracy) !#}
{#! open: nobody on this manual has set the offset on an instrument, or compared a sensor with ice water. How much the meter's own test current warms a platinum sensor is not known. The accuracy figures are computed from the maker's resistance accuracy and were not measured. !#}
A temperature that always reads a degree too high or too low can be corrected. You put the sensor in ice water, whose
temperature you know, and tell the meter how far off it is. That number is the **offset**. We have not tried this on an
instrument.

**When you would use it.** Do it once for each sensor and set of leads, before a measurement in which one or two degrees
matter.

**You need:** the {{ board.label }} with the sensor connected and its temperature on the screen, as in
{{ ref("dmm-functions/temperature", "Temperature") }} or
{{ ref("dmm-functions/platinum", "Temperature with a platinum sensor") }}, a glass, crushed ice and water.

### The offset

{{ place("offset") }}{{ menu("Measurement", "Temperature", "Temp offset") }} adds a fixed number, from −10.0 °C to +10.0 °C, to every
temperature, from a platinum sensor or a thermocouple. It starts at 0.0 °C, and it is always in °C, even when the screen
shows °F.

First set what has a row of its own: the lead resistance of a platinum sensor, or the junction temperature of a
thermocouple. The offset is for what is left over then.

The ice water is not for every sensor:

- Put only a sealed sensor in water: water between bare wires changes the reading.
- A **type B** thermocouple cannot be checked this way. The meter converts it only from about 250 °C, and shows
  {{ says("OL") }} in ice water. Leave the offset at 0.0 °C for it, unless you have a known temperature above that.

With any other sealed sensor:

1. Pack a glass with crushed ice, top it up with water and stir it. It stays close to 0 °C while there is ice down to the
   bottom.
2. Put the sensor in the middle of the ice, not against the glass. Stir, and wait until the number stops moving.
3. Open {{ menu("Measurement", "Temperature") }}. The line under its title shows the temperature.
4. Go down to Temp offset, press {{ key("MENU") }}, and press {{ key("←") }} or {{ key("→") }} until that line reads
   0.0 °C (32.0 °F).
5. Press {{ key("MENU") }} to keep the value, or {{ key("F4") }} to return to the old one. Then press {{ key("F4") }} twice to
   close the list.

### Where the offset is right

An offset is right near the temperature at which you set it. In an oven the error is another one: the sensor's own error is
different there, and a platinum sensor's cable has more resistance when it is warm. To measure far from 0 °C, compare the sensor with a
thermometer you trust at about that temperature, and set the offset there.

The offset belongs to one sensor with its leads. Set it back to 0.0 °C when you connect another.

### How close is it?

For a platinum sensor we computed these figures from the maker's accuracy for resistance
({{ ref("reference/specifications", "Specifications") }}); nobody measured them. For the meter alone, at 0 °C:

- Pt100, 100.00 Ω: ±(0.5 % + 3 steps of 0.01 Ω) is ±0.53 Ω, about **±1.4 °C**.
- Pt1000, 1.0000 kΩ: ±(0.2 % + 3 steps of 0.1 Ω) is ±2.3 Ω, about **±0.6 °C**.

At 100 °C it is about ±1.9 °C and ±0.8 °C. The sensor's own error comes on top. So does the warming of the sensor by the meter's
own test current, which we have not measured: it is largest in still air and smallest in a stirred liquid, so an offset found in
ice water does not take it out for a sensor that hangs in air. Where you can choose, take a Pt1000: the leads and the meter's
error both count for less.

For a thermocouple no source gives a figure.

### What can go wrong {.checks}

- **The line under the title shows no temperature.** Another function is on the screen. Close the list, go back to the
  temperature, and open the page again.
- **The number keeps moving in the ice.** The ice has melted at the sensor, or the sensor lies in the water under the ice, which
  is warmer. Add ice and stir.
- **10.0 °C is not enough.** This is more than an offset is for. Look at the Sensor row, at the thermocouple's type and its
  junction, and at the clips.

::: {.callout .try}
Set the offset in ice water. Then dry the sensor, lay it beside a room thermometer, and wait until the number stops moving.
The difference between the two shows how well the offset holds at room temperature.
:::
