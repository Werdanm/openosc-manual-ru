{#! sources: course/examples.yml (q-current-4k7, q-power-4k7, q-series, q-parallel, ohm-loop, tol-10k), worked by tools/course.py; this manual: the sections of this chapter !#}
{% set a = ex("q-current-4k7") %}{% set b = ex("q-power-4k7") %}{% set s = ex("q-series") %}{% set p = ex("q-parallel") %}
{% set t = ex("tol-10k") %}
Work these out on paper first, then try the ones that need the instrument. Write down your answer and how you got it
before you look at {{ ref("answers/electricity", "Answers: Electricity") }}. Each question names the section to read
again.

### Work it out

1. A meter reads {{ t.value }} on a resistor marked {{ t.value }}, 1 %. Between which two readings would it still be
   within its tolerance? ({{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }})
2. A resistor of {{ a.ohms }} is joined across the {{ a.volts }} battery. What current flows through it?
   ({{ ref("electricity/resistance", "Resistance and Ohm's law") }})
3. How much power does that resistor turn into heat, and what share of its rating of {{ b.rating }} is that?
   ({{ ref("electricity/power", "Power and heat") }})
4. Resistors of {{ s.r1 }} and {{ s.r2 }} are in series across the {{ s.volts }} battery. What is their total
   resistance, what current flows, and what is the voltage across each?
   ({{ ref("electricity/series-parallel", "Series and parallel") }})
5. Two resistors of {{ p.r1 }} are in parallel across the same battery. What is their combined resistance, and what
   current does the battery give? ({{ ref("electricity/series-parallel", "Series and parallel") }})
6. Question 4's chain is on the breadboard with a fault in it. A meter on DC volts reads close to the battery's whole
   voltage across the {{ s.r1 }} resistor and close to 0 V across the {{ s.r2 }} one. Which two faults would give these
   readings, and how do you find out which of them it is? ({{ ref("electricity/short-open", "A short circuit and an open circuit") }})
7. The red lead is on a point of a circuit and the black lead on its common, and the reading has a minus sign. What
   does the sign tell you? ({{ ref("electricity/voltage", "Voltage: a difference between two points") }})

### Try it

8. Build question 4's chain on the breadboard and measure the voltage across each resistor, with nothing taken out
   ({{ ref("electricity/resistance", "The voltage across one part") }}). Do the two add up to the battery's reading?
9. Measure question 5's pair on resistance, out of any circuit. Is the reading less than either resistor alone?
10. Cut two strips of the same size from one sheet of paper and lay them on a plastic ruler, apart from each other. Wet one with tap water, and the
    other with tap water in which you have dissolved a pinch of salt. With the meter on resistance, touch the tips to the
    two ends of the first strip, then of the second. Which reads lower, and why? Wipe the tips dry afterwards.
    ({{ ref("electricity/materials", "Conductors and insulators") }})
