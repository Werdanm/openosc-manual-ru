{#! sources: course/examples.yml (q-current-4k7, q-power-4k7, q-series, q-parallel, tol-10k), worked by tools/course.py; this manual: the chapter Electricity !#}
{% set a = ex("q-current-4k7") %}{% set b = ex("q-power-4k7") %}{% set s = ex("q-series") %}{% set p = ex("q-parallel") %}
{% set t = ex("tol-10k") %}
The questions are in {{ ref("electricity/try", "Things to try and to work out") }}.

### Work it out

1. **From {{ t.low }} to {{ t.high }}.** One per cent of {{ t.value }} either way. The meter's own accuracy widens the
   band a little more.
2. **{{ a.current }}.** The current is the voltage divided by the resistance.
3. **{{ b.power }}, {{ b.share }} of its rating.** The power is the voltage times the current.
4. **{{ s.total }}; {{ s.current }}; {{ s.v1 }} across the {{ s.r1 }} and {{ s.v2 }} across the {{ s.r2 }}.** In series
   the resistances add, the one current is the voltage over the total, and each voltage is that current times its
   resistance. The two add up to {{ s.volts }}.
5. **{{ p.total }}, and {{ p.current }}.** Two equal resistors in parallel make half of one. Each carries {{ p.i1 }},
   and the battery gives the two added together.
6. **The {{ s.r1 }} resistor is open, or the {{ s.r2 }} one is shorted.** If the first is open, no current flows round the
   loop, so the other has no voltage across it, and the whole voltage stands across the break. If the second is shorted, a
   current does flow, but the short takes no voltage, and the first resistor takes it all. A resistor may be sound and its
   place wrong: a leg that is not in its row is an open circuit, and two legs in one row are a short. To tell which, take
   the battery off and check for 0 V. Look at the rows, then take both resistors out and read each on resistance: a sound
   one reads its marking, an open one {{ says("OL") }}, a shorted one close to 0 Ω. A resistor of
   the wrong value, much too large where the {{ s.r1 }} one belongs or much too small where the {{ s.r2 }} one belongs, gives nearly
   the same voltages, and its reading in ohms shows that too.
7. **The point is lower than the common.** The size of the reading is the voltage between the two points; the sign
   says which of them is the higher.

### Try it

These are what the parts' figures and the instrument's data lead us to expect, not readings of ours, unless an
answer says we read it.

8. They should, to within the accuracy of the three readings: that is the second law of {{ ref("analysis/kirchhoff", "Kirchhoff's two laws") }},
   met here before its chapter.
9. It should: two resistors in parallel always make less than the smaller of them. Two equal ones make half.
10. The strip with the salted water should read lower. Water conducts by the salts dissolved in it: tap water has a little,
    and more salt means more charge that can move. Neither figure stays steady: the paper dries, the water spreads, and the meter's
    own current changes the water at the tips. Damp skin conducts in the same way, so the fingers stay off the tips when a resistance is read.
