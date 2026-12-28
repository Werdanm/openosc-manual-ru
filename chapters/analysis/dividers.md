{#! sources: physics: in series the same current passes through each resistor, so the voltage across each is its share of the total resistance; in parallel the same voltage is across each resistor, so the current through each is inversely proportional to its resistance; this manual: practice/divider (the voltage divider and its figure, which states no rule), electricity/series-parallel (the worked series and parallel pairs), electricity/resistance ("The voltage across one part"); examples series-1k-10k and parallel-1k-10k (course/examples.yml); circuits/parts.yml (the kit's 1 kΩ and 10 kΩ resistors) !#}
{% set s = ex("series-1k-10k") %}
{% set p = ex("parallel-1k-10k") %}
A voltage divider shares the voltage of a source between two resistors in series. A current divider shares the current of a source between two resistors in parallel. Each is one rule, and each is worked out from the two resistances.

### The voltage divider

In series, the same current passes through both resistors, so each has a voltage across it that is set by its own resistance. The voltage across one resistor is the source's voltage times its resistance, divided by the sum of the two. The larger resistor takes the larger share. {{ ref("practice/divider", "A voltage divider") }} builds this pair and measures the middle point; the rule is the part it does not state.

{{ figure("series-pair", "A battery and two resistors in one loop, the same current through each. Worked out, not measured.") }}

With the battery of the example, a {{ s.r1 }} and a {{ s.r2 }} in series take {{ s.v1 }} and {{ s.v2 }}. The first takes {{ s.share1 }} of the voltage and the second {{ s.share2 }}. These are worked out from the parts, not measured.

### The current divider

In parallel, both resistors have the same voltage across them, so the current through each follows its own resistance. The smaller resistor takes the larger current. The two currents add up to the total current the source supplies, and each is that total times the other resistor over the sum: with the total current I and the resistors R1 and R2, the current through R1 is:

$$I_1 = I \cdot \frac{R_2}{R_1 + R_2}$$

and the current through R2 is:

$$I_2 = I \cdot \frac{R_1}{R_1 + R_2}$$

{{ figure("parallel-pair", "A battery across two resistors side by side, each with its own current. Worked out, not measured.") }}

With the same battery across the {{ p.r1 }} and the {{ p.r2 }}, the {{ p.r1 }} takes {{ p.i1 }} and the {{ p.r2 }} takes {{ p.i2 }}, which together make {{ p.current }}. The ratio of the currents is the inverse of the ratio of the resistances.

### Measure it

You need the {{ s.r1 }} and the {{ s.r2 }} resistors of the kit, the battery, the meter with its test leads and a breadboard. Build each pair with the supply disconnected, and connect the battery last, as {{ ref("bench/supply", "The order") }} says.

1. Series. Push the {{ s.r1 }} in from one row, the plus row, to a second row, the middle row, and the {{ s.r2 }} from the middle row to a third row, the ground row. Connect the battery last: its red wire to the plus row, its black wire to the ground row. Lift both leads. Plug the black lead into COM and the red lead into VΩHz, select DC volts, and check the three things: {{ says("DC") }} at the top left, {{ says("V") }} beside the number, and {{ says("COM+V") }} in the hint.
2. Touch the black lead to the battery's minus and the red lead to its plus. Read the voltage across the whole pair, which is the battery's. Lift both leads.
3. Touch the black lead to the end of the {{ s.r1 }} nearer the battery's minus, and the red lead to its other end. This is the voltage across one part, as {{ ref("electricity/resistance", "The voltage across one part") }} explains. Read it. Lift both leads.
4. Repeat step 3 across the {{ s.r2 }}. Read it. Lift both leads.
5. Check: the two voltages of steps 3 and 4 add up to the battery's voltage from step 2, within the meter's accuracy. The smaller voltage must belong to the smaller resistor.
6. Parallel. Disconnect the battery, and check for 0 V as in {{ ref("bench/safe", "Stay safe while you build") }}. Move the two resistors so that they stand side by side: one leg of each in the plus row, the other leg of each in the ground row. Connect the battery last.
7. Read the voltage across each resistor, with the leads on its own two legs, as in steps 3 and 4. Both must read the battery's voltage. A resistor with a leg that makes no contact in its row reads close to 0 V. The current through each is the voltage divided by the resistance, with no wire opened.
8. Check: worked out that way, the current through the {{ p.r2 }} is about one tenth of the current through the {{ p.r1 }}, which is the inverse ratio of the resistances.

**Read more.** {{ book() }}.
