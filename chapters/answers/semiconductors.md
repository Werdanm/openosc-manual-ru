{#! sources: course/examples.yml (ds-1n5817, q-base, ds-2n3904, ds-2n7000, ds-1n4733a), circuits.yml (led); this manual: the chapter Semiconductors !#}
{% set s = ex("ds-1n5817") %}{% set b = ex("q-base") %}{% set t = ex("ds-2n3904") %}
{% set f = ex("ds-2n7000") %}{% set z = ex("ds-1n4733a") %}{% set led = circuits["led"].facts %}{% set h = ex("q-vih") %}
The questions are in {{ ref("semiconductors/try", "Things to try and to work out") }}.

### Work it out

1. **The 1N5817.** Both diodes are silicon, but the junction of the 1N5817 lies {{ s.junction }}, not between
   p-type and n-type silicon as in the 1N4148. At the same current it drops less, so less of the supply is lost across
   it, and less heat is made in it.
2. **{{ led.current }}.** The battery's voltage less the LED's drop, divided by the resistor: Ohm's law for what is
   left across the resistor.
3. **{{ b.ib }}.** The collector current divided by the least gain, {{ b.hfe }}. More gain only means the transistor
   needs less. The answer holds for the condition of that gain, {{ t.hfe_condition }}, with the transistor part of the
   way on. A switch is to be fully on, and it is given far more base current: the sheet states its
   {{ t.vce_sat }} from collector to emitter for {{ t.vce_sat_condition }}.
4. **Yes.** {{ h.supply }} is above the highest threshold the sheet gives, so every 2N7000 of that sheet starts to
   conduct. How far on is another matter: the sheet states its on-resistance only for {{ f.rds_on_condition }}.
5. **{{ z.vz }}.** The Zener is in reverse breakdown, and the resistor takes the rest of the supply. The sheet gives
   this voltage for {{ z.iz }}, its test current (page {{ z.iz_page }}). With less current the Zener's voltage is
   somewhat lower, and with more it is somewhat higher.

### Try it

These are what the parts' figures and the instrument's data lead us to expect, not readings of ours, unless an
answer says we read it.

6. Base to emitter and base to collector should give a number, each about a diode's drop. The other way round, and
   between collector and emitter either way, the meter should show {{ says("OL") }}. That is the two diodes of an NPN
   transistor.
7. It should: the 1N5817 should read the lower number, and each should read {{ says("OL") }} the other way round.
