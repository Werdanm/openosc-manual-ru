{#! sources: docs/DMM_CURRENT_LOOP.md; src:src/ui/editors/meter_current_loop_properties.cpp; src:src/application/instruments/meter_current_loop.cpp; docs/SCPI_DESKTOP.md (SYST:DMM:CONT rows); docs/DMM_SESSION_LOGGING.md; screenshot dmm-current-loop-panel !#}
{#! open: The rows are described from the firmware's documentation and its source. We have not set them for a real transmitter. !#}
The meter measures milliamps. These settings tell it what 4 mA and 20 mA stand for, so that it can show °C, bar or a
percentage as well. The measurement itself is in {{ ref("dmm-functions/current-loop", "A 4-20 mA current loop") }}.

**When you would use it.** Set the rows before you open the loop. The transmitter's label or data sheet gives its range, for
example 0 to 16 bar: that is the 4 mA value, the 20 mA value and the unit.

### Open the settings

1. Press {{ key("MENU") }} briefly, go down past {{ says("More ↓") }} to {{ menu("Measurement", "4-20 mA loop") }}, and press
   {{ key("MENU") }}. The row is there while F4 4-20 mA is on ({{ ref("dmm-tools/function-keys", "What F2 and F4 offer") }}). On the
   0-20 mA input its name begins with 0-20.
2. Go to a row with {{ key("↑") }} {{ key("↓") }} and press {{ key("MENU") }}. Pick a choice with {{ key("↑") }} {{ key("↓") }}, or
   set a number with {{ key("←") }} {{ key("→") }} (fine) and {{ key("↑") }} {{ key("↓") }} (coarse). {{ key("MENU") }} keeps it,
   {{ key("F4") }} leaves the old one.
3. Press {{ key("F4") }} twice: once back to the Measurement list, once to close it. The settings stay after you switch off.

{{ shot("dmm-current-loop-panel", "The 4-20 mA LOOP page, page 1 of 3: Preset Custom, the 4 mA value, the 20 mA value and Unit Auto, with More at the foot.") }}

### What each row does

- **Preset** sets the 4 mA value, the 20 mA value, the unit and the resolution in one step. The choices are
  {{ choices("panel/meter/current-loop/preset") }}. The row shows Custom when no preset matches your settings.
- **4 mA value** (or **0 mA value** on the 0-20 mA input) is the value at the bottom of the span. **20 mA value** is the
  value at the top. A 4 mA value above the 20 mA value gives an inverse loop.
- **Unit** is the unit after the value: {{ choices("panel/meter/current-loop/current-loop-unit") }}. Auto shows % for 0 to
  100, and no unit otherwise.
- **Resolution** is {{ choices("panel/meter/current-loop/current-loop-resolution") }}: one decimal, or whole units for wide spans.
- **Input span** is {{ choices("panel/meter/current-loop/current-loop-input") }}: the current at the bottom of the span.
- **Transfer** is {{ choices("panel/meter/current-loop/current-loop-transfer") }}. Keep Linear for a pressure, a temperature
  or a level. Square root is for reading a **flow** from the pressure drop across a narrow place in a pipe, which
  grows with the square of the flow: at 8 mA on a 4–20 mA input the pressure is at 25 % of its span, the flow at
  50 %. Where the transmitter already takes the root, keep Linear.
- **NAMUR NE43** turns on the {{ says("FAULT LO") }} and {{ says("FAULT HI") }} tags, listed in
  {{ ref("dmm-functions/current-loop", "The screen") }}. By this recommendation of the process industry, a transmitter
  that finds a fault in itself sends a current well outside the span. Turn the row on when its data sheet names NE43.
  It applies to the 4-20 mA span only.
- **Large digits** chooses {{ choices("panel/meter/current-loop/current-loop-readout") }} for the large digits.
- **Reset to 0-100%** restores the default linear 4–20 mA scale, with 0 to 100 % and NAMUR off, and mA in the large digits.

The lowest, highest and average values follow the current, and the bar graph and the analog dial cover 0 to 100 % of the span.

### The CSV columns

A per-packet CSV file, described in {{ ref("dmm-tools/logging", "Logging to a file") }}, has four columns that are filled only
while the 4-20 mA mode shows: `loop_percent`, the percentage after the transfer; `loop_value`, the mapped value; `loop_unit`; and
`loop_state`, one of `in_span`, `low`, `high`, `open`, `fault_low`, `fault_high` or `overload`. With the loop open, only
`loop_state` is filled. The remote commands that begin `SYST:DMM:CONT`
({{ ref("computer/remote-commands", "The commands, and the programs that use them") }}) read and set the same settings. Before a
USB cable goes in, see {{ ref("safety/usb-not-isolated#before-cable", "What to do") }}.

::: {.callout .try}
No loop is needed for this. Choose the preset **0..16 bar**, and look at the rows below it: the 4 mA value is 0.0 bar
and the 20 mA value 16.0 bar. Then go down to Reset to 0-100% and press {{ key("MENU") }}: they read 0.0% and 100.0%. This
clears whatever you had set before.
:::
