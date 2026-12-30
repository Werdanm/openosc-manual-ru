{#! sources: course/examples.yml (fault-ok, fault-top, bands-1m, ds-sn63pb37, ds-sac305); circuits/circuits.yml (led) and tools/circuits.py (led_facts); course/datasheets.yml (ds-1n4148: vr; ds-tlhg540: vr_max); this manual: the chapter Building for real !#}
{% set ok = ex("fault-ok") %}{% set top = ex("fault-top") %}{% set big = ex("bands-1m") %}
{% set tin = ex("ds-sn63pb37") %}{% set free = ex("ds-sac305") %}{% set c = circuits["led"].facts %}{% set sd = ex("ds-1n4148") %}{% set led = ex("ds-tlhg540") %}
The questions are in {{ ref("building/try", "Things to try and to work out") }}.

### Work it out

1. **Sn63Pb37 at {{ tin.melting }}, SAC305 at {{ free.melting }},** by each maker's sheet (page {{ tin.melting_page }}
   and page {{ free.melting_page }}).
2. **{{ ok.top_volts }} across each,** half of {{ ok.volts }}, since the two resistors are equal and the same current
   passes through both.
3. **Across the {{ top.top_ohms }} resistor, {{ top.top_volts }};** the other reads {{ top.out_volts }}. The larger
   resistance takes the larger share of the supply.
4. **{{ big.bands }}.**

### Try it

This is what the circuit's figures lead us to expect, not a reading of ours.

5. **Nearly the whole battery, {{ c.battery }}, across the diode, and nearly none across the resistor.** Turned round,
   the diode passes almost no current. So the resistor shows almost nothing, though it is sound, and the supply stands across
   the part that does not conduct. A diode that is open, or one with a leg that is not joined, gives the same two readings. To
   tell them apart, disconnect the battery and turn the diode the right way round: a sound one then shows its small forward drop.

   The 1N4148 can take the battery in reverse: its sheet allows {{ sd.vr }} (page {{ sd.vr_page }}). An LED cannot: one maker's
   sheet allows {{ led.vr_max }} (page {{ led.vr_max_page }}).
