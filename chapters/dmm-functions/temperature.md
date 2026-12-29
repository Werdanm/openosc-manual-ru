{#! sources: wiki:Multimeter; src:include/openosc/measurement/dmm/temperature.hpp; src:src/measurement/dmm/thermocouple.cpp; src:src/ui/editors/meter_properties.cpp; src:src/application/instruments/meter_keys.cpp; src:src/measurement/dmm/session.cpp; screenshots dmm-tc-menu, dmm-tc-manual, dmm-tc-mcu, dmm-tc-warning !#}
The multimeter can read temperature with a **thermocouple**: a probe made of two different metal wires joined at one
tip. Where the tip is hot or cold, a small voltage appears across the two wires, and the meter turns that voltage into
a temperature. The manufacturer's manual does not
describe a thermocouple, so the steps below follow the OpenOSC firmware. For the other kind of sensor, a platinum one, see
{{ ref("dmm-functions/platinum", "Temperature with a platinum sensor") }}.

**You need:** the {{ board.label }}, a thermocouple probe, and the Measurement panel of the multimeter. The probe's plug goes into the
instrument, not across a circuit: you measure at the tip.

::: {.callout .safety}
**The probe must touch nothing that carries a voltage.** Its tip is bare metal, joined to both wires, and a metal sheath may be
joined to them too. A voltage there gets into the meter's input. Switch off and unplug the thing you are measuring, an oven
for example, before you fix a probe on it or inside it, and fix the probe so that it cannot slip onto a heating wire or a
terminal. On metal that may carry a low voltage, such as the cooling tab of a transistor, put a thin insulating film, as sold for
heat sinks, between the metal and the tip.
:::

::: {.callout .jargon}
**Cold junction** is the place where the probe's wires meet the instrument's own terminals. That point is also a
junction of two metals, and it has a temperature too. The meter adds its effect to the probe's voltage before it
converts the sum into a temperature. That is why the panel asks for a junction temperature: the meter needs to know it.
:::

### When you would use it

Use a thermocouple to measure something you cannot touch with a thermometer, such as a hot surface or the inside of a
small oven. Choose a probe whose tip, cable and plug are each made for the temperature they will meet: the supplier's data
says so, and names the type.

### How to measure

1. Switch the instrument on, and press {{ key("MODE") }} once if the screen shows a waveform grid.
2. Plug the thermocouple into **COM** and the **V** jack. The probe's own label shows which wire is positive: that wire goes to
   the V side, and the other wire to COM.
3. Press {{ key("MENU") }} briefly to open the Measurement list. Go down to {{ menu("Measurement", "Temperature") }}. This row
   appears only while the F4 Temperature row is on (see {{ ref("dmm-tools/function-keys", "What F2 and F4 offer") }}). Press
   {{ key("MENU") }} to open it. The first row, {{ menu("Measurement", "Temperature", "Sensor") }}, must read
   **Thermocouple**, as on a new instrument; its other choices are platinum sensors. In
   {{ menu("Measurement", "Temperature", "Thermocouple type") }}, the row below, choose the type that matches your probe. The types are {{ choices("panel/meter/measurement/meter-thermocouple-type") }}.
4. Go down to {{ menu("Measurement", "Temperature", "Junction source") }}, the {{ row_number("panel/meter/measurement/meter-junction-source") }} row of the page, and choose it. The default is **Manual**, with a manual junction of 25.0 °C, which is set in the row below it.
   Set it to the temperature where the probe's wires meet the instrument's leads, between −50.0 °C and 100.0 °C. The
   other two choices, **MCU at startup** and **MCU live**, use the temperature inside the instrument's processor instead.
5. Press {{ key("F4") }} twice: once back to the Measurement list, once to close it. Then press {{ key("F1") }} for the
   voltage group: the hint reads {{ says("COM+V") }}. Press {{ key("F4") }} until the thermometer symbol appears: it comes after
   DC and AC millivolts, as in {{ ref("dmm-functions/millivolts#third", "The third press") }}, and only
   once the junction is set. The unit is set in {{ menu("Measurement", "Temperature", "Temp units") }}, the
   {{ row_number("panel/meter/measurement/meter-temperature-units") }} row of the page: {{ choices("panel/meter/measurement/meter-temperature-units") }}.
6. Touch the tip of the probe to the place you want to measure, and read the number. Then lift the tip away from it.

With a thermocouple the Temperature page has six rows, on two screens: below the four in the pictures, past
{{ says("More ↓") }}, are {{ menu("Measurement", "Temperature", "Temp offset") }} and Temp units. With a temperature on the screen, the line
under the title reads Temperature and the number.

{{ shot("dmm-tc-menu", "The Temperature page: Sensor Thermocouple, Thermocouple type K, Junction source Manual and Manual junction 25.0 °C, with More at the foot. The line under the title gives the reading, 23.4 °C.") }}

{{ shot("dmm-tc-manual", "The Temperature page with Manual junction selected. It reads 25.0 °C, as on a new instrument.") }}

With Junction source set to **MCU live**, the Junction source row shows the processor's temperature. The meter then uses that
value, not the one in the Manual junction row below it:

{{ shot("dmm-tc-mcu", "Junction source set to MCU live: its row reads Live 31.4 °C. The Manual junction row still shows its 25.0 °C, for when you choose Manual again.") }}

If the junction is outside the window of the type you chose, the page shows a note at its foot:

{{ shot("dmm-tc-warning", "Type B with a manual junction of -10.0 °C, which is outside its window: the row shows the window beside the value, B 0..100, the note at the foot repeats it, and the badge at the top left reads NO VALUE.") }}

### What the number is

The reading is the temperature at the tip, by the standard thermocouple tables for the type you chose. The **MCU** sources
use the temperature inside the processor as the junction's: **MCU live** updates about once a second, and **MCU at startup** keeps
the value the instrument had when it started. The processor's temperature can differ from the temperature at the
terminals while the instrument warms up.

The {{ ref("dmm-tools/statistics", "statistics") }} (the lowest, highest and average values), the trend, {{ key("HOLD") }} and {{ key("REL") }} work with temperature as they do with other readings.
Changing the unit, the junction, the sensor or the offset starts a new period: the hold, the reference set with {{ key("REL") }}, and the statistics start again.

{{ menu("Measurement", "Temperature", "Temp offset") }} adds a fixed number of degrees, from −10.0 °C to +10.0 °C, to
every reading; it starts at 0.0 °C. {{ ref("dmm-functions/temperature-offset", "The temperature offset, and how close a reading is") }}
tells you how to set it against ice water.

### The thermocouple types

Each type is a pair of metals with its own voltage curve. The cold junction must be inside the window for the type you
chose, or the meter refuses to convert and shows a note with the window. The windows are:

- type B: 0 °C to 100 °C;
- types E, J, N, R, S and T: −40 °C to 100 °C;
- type K: the manual junction setting covers −50 °C to 100 °C.

Type B is made for very high temperatures. The meter converts it only from about 250 °C, and shows {{ says("OL") }} below
that, so a type B probe cannot be tried on your skin, at room temperature or in ice water.

The types are not interchangeable. A reading with the wrong type is wrong, and the meter cannot tell which probe is
connected.

### What can go wrong {.checks}

- **The reading is far from what you expect.** The type in the panel does not match the probe, or the junction value is
  not the temperature at the instrument's terminals. Check both, and that Temp offset reads 0.0 °C unless you set it.
- **A note about the junction window.** The cold junction temperature is outside the window for the type. Do not change the
  type to clear the note: the type must match the probe. Measure the temperature at the instrument's terminals with a thermometer
  you trust, and type it in as the manual junction. Or use a probe whose type has a window that includes that temperature.
- **A broken probe.** The meter does not detect an open thermocouple in this mode, so a broken probe may still give a
  reading. With the probe disconnected from any circuit, check its wires with a continuity test. A beep means the resistance
  between the two tips is below the meter's threshold, as in {{ ref("dmm-first/continuity#beep", "What the beep means") }}; it does not
  by itself show that the probe is sound.
- **The reading moves when you touch the probe.** The probe or its plug is warming in your hand. Measure with the probe
  held still.

::: {.callout .try}
With a thermocouple of any type but B selected, as in step 5, touch the probe tip to your own skin, then to a cold drink
can, and compare the two readings. Then change the unit to
°F, and check that the reading converts to the same temperature in the other unit.
:::

For the millivolt reading that the probe produces before conversion, see {{ ref("dmm-functions/millivolts", "Millivolts") }}.
For a quick check of the probe's wires, see {{ ref("dmm-first/continuity", "Find a broken wire") }}.
