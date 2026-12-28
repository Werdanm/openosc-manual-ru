{#! sources: wiki:Multimeter; wiki:Controls; src:include/openosc/measurement/dmm/terminals.hpp; src:src/application/instruments/meter_keys.cpp; zoyi:jacks (ZT-703S manual, PDF p28); zoyi:measurement (ZT-703S manual, PDF p27); screenshots dmm-vdc, safety-current-a !#}
Every measurement on the multimeter needs two things: a **function**, which is what the meter measures, and
a **jack**, which is the socket the red lead goes into. The black lead always goes into **COM**. This page puts both in
one table, so you can check them before you touch a circuit.

**You need:** the {{ board.label }} and the two test leads.

### The table

The function keys are {{ key("F1") }} to {{ key("F4") }} under the screen. Each key has a group of functions, and each
press moves on to the next function in its group. Press the key until the function you want shows; do not count presses,
because the count depends on the function you were using before and on the settings in
{{ ref("dmm-tools/function-keys", "What F2 and F4 offer") }}. On a current function, {{ key("F4") }} selects
milliamps rather than millivolts, so press {{ key("F1") }} first to get back to a voltage group.

| What you measure | Press until it shows | Red lead in | Hint at the top of the screen |
| --- | --- | --- | --- |
| DC voltage | {{ key("F1") }} until {{ says("DC") }} shows at the top left, with the unit V | V | {{ says("COM+V") }} |
| AC voltage | {{ key("F1") }} until {{ says("AC") }} shows at the top left, with the unit V | V | {{ says("COM+V") }} |
| Resistance | {{ key("F2") }} until the zigzag resistor symbol shows | V | {{ says("COM+V") }} |
| Continuity | {{ key("F2") }} until the speaker symbol shows | V | {{ says("COM+V") }} |
| Diode | {{ key("F2") }} until the diode symbol shows | V | {{ says("COM+V") }} |
| Capacitance | {{ key("F2") }} until the capacitor symbol shows | V | {{ says("COM+V") }} |
| DC millivolts | {{ key("F4") }} until the unit reads mV and {{ says("DC") }} shows | V | {{ says("COM+V") }} |
| AC millivolts | {{ key("F4") }} until the unit reads mV and {{ says("AC") }} shows | V | {{ says("COM+V") }} |
| Temperature (thermocouple or platinum sensor) | {{ key("F4") }} past AC millivolts, with F4 Temperature on (a thermocouple also needs the junction set) | V | {{ says("COM+V") }} |
| DC current | {{ key("F3") }} until {{ says("DC") }} shows | 10A | {{ says("COM+10A") }} |
| AC current | {{ key("F3") }} until {{ says("AC") }} shows | 10A | {{ says("COM+10A") }} |
| DC milliamps | {{ key("F3") }}, then {{ key("F4") }} until {{ says("DC") }} shows with the unit mA | mA | {{ says("COM+mA") }} |
| AC milliamps | {{ key("F3") }}, then {{ key("F4") }} until {{ says("AC") }} shows with the unit mA | mA | {{ says("COM+mA") }} |

The **V** jack is the one for voltage, resistance, continuity, diode, capacitance and temperature; on the case it is
marked VΩHz (manufacturer's manual, page 24). The current jacks are marked **10A** and **mA**. If a voltage row shows the
unit A or mA with the hint {{ says("COM+V") }}, a {{ ref("dmm-functions/clamp", "current clamp scale") }} is set: turn it
off, or a voltage reads as a current. On AC volts, frequency is a second readout beside the
reading, when it is available.
{% if board.id == "zt706s" %}
On the ZT-706S, {{ key("F1") }} has a third position: the AC anti-interference measurement (VFC). The manufacturer's
manual describes it for this model only, and it is reached with one more press of {{ key("F1") }} after AC voltage.
{% else %}
On the ZT-703S, {{ key("F1") }} goes DC then AC only, as the manufacturer's manual describes it (page 23).
{% endif %}

A thermocouple needs the junction set: without it, the next press of {{ key("F4") }} from AC millivolts goes back to DC millivolts. With F4 4-20 mA on, one more press of {{ key("F4") }} after mA AC gives the 4-20 mA loop, described in {{ ref("dmm-functions/current-loop", "A 4-20 mA current loop") }}.
{{ ref("dmm-functions/temperature", "Temperature") }} explains the probe and the junction setting, and
{{ ref("dmm-functions/platinum", "Temperature with a platinum sensor") }} the other kind of probe, which has no junction.

{{ shot("dmm-vdc", "Voltage: the hint at the top reads COM+V, so the red lead goes in the V jack.") }}

{{ shot("safety-current-a", "Direct current: the hint reads COM+10A, so the red lead goes in the 10A jack.") }}

### Read the hint before you connect anything

The line at the top of the multimeter screen names the jacks that the current function uses. The red lead
goes in the jack named after the plus sign: {{ says("COM+V") }}, or on the current functions {{ says("COM+10A") }} or
{{ says("COM+mA") }}.

Keep both probes off the circuit while you set the meter. Begin with what you want to measure: find its row in the
table, press the keys until its function, unit and hint
show, and then put the red lead in the jack of that row. That the hint and the lead agree is not enough: DC current
and the **10A** jack agree with each other, and on a battery whose voltage you wanted they short it.

::: {.callout .safety}
Read {{ ref("safety/current-jacks", "The current jacks") }} before you measure current, and
{{ ref("safety/limits", "What the inputs can take") }} for every input.
:::

### The habit: red back to V

End every current measurement in this order: switch the circuit off, take both probes off it, and move the red lead back to
the V jack before you do anything else. The reason is in {{ ref("safety/current-jacks", "The current jacks") }}.

### What can go wrong

- **The reading is in the wrong unit or makes no sense.** Check the function first: the line under the badge at the top
  left begins with the kind of measurement (a large AC or DC, a zigzag for resistance, a speaker for continuity).
- **The hint shows a jack you do not have the lead in.** On a current measurement, switch the circuit off first. Take both
  probes off the circuit. Then set the function for what you want to measure, and put the lead in the jack that its hint
  names. For continuity, resistance, diode or
  capacitance, also disconnect the supply, and go through
  {{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }} before the probes touch the circuit again.
- **{{ says("OL") }} on the screen.** What it means depends on the function:
  - Voltage: the input is more than the range can show. Take the red probe off first, then see
    {{ ref("dmm-tools/ranges", "When the range is overloaded") }}.
  - Current: switch the circuit off before you move a lead. Compare the current you expect with what is printed beside the
    jack, and only then think of the range. A higher range never raises what a jack can take.
  - Resistance: the tips touch nothing, the path is broken, or its resistance is above the range.
  - Continuity: see {{ ref("dmm-first/continuity", "What open looks like on screen") }}.
  - Diode: one OL proves nothing. A good diode shows it with the probes the wrong way round. OL both ways round, on a diode
    out of its circuit, means a poor contact, a diode that is open, or one that needs more voltage than the test gives, as
    some LEDs do: see {{ ref("dmm-functions/continuity-diode", "The diode test") }}.

::: {.callout .try}
Put the red lead in the V jack and press {{ key("F1") }} until DC shows with the unit V and the hint reads {{ says("COM+V") }}.
Then press {{ key("F1") }} again and watch the top left change to AC. Press {{ key("F4") }} until the unit reads mV. The hint still reads {{ says("COM+V") }}: the lead stays where it is.
:::

For each function in detail, see {{ ref("dmm-functions", "Every multimeter function") }}.
