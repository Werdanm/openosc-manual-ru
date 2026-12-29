{#! sources: circuits/circuits.yml (pwm) and tools/circuits.py (pwm_facts: the PWM frequency and the ripple at half duty, from R1 and C1); course/firmware.yml (offset_pwm_start and offset_pwm_top from src/acquisition/frontend.cpp, gen_pwm_compare, gen_pwm_top and reference_hz from include/openosc/generator/waveform.hpp), worked by tools/course.py duty (duty-offset, duty-reference); this manual: practice/pwm (the build and its checks), generator/waveforms, scope-measure/readouts, dmm-tools/statistics (what resets the statistics: the readings taken before stay in the average until they are reset), bench/breadboard (clip leads), dmm-first/battery, inside/blocks (the block diagram); book citations are printed by book() from the manual's data !#}
{% set c = circuits["pwm"].facts %}
{% set o = ex("duty-offset") %}
{% set rf = ex("duty-reference") %}
{% set fw = ex("firmware") %}
A square wave is high for part of each cycle and low for the rest. The share of the cycle spent high is its duty.
A resistor and a capacitor average the pulses: the voltage on the capacitor settles at the low level plus the duty times
the gap between the high and the low level. So a train of pulses makes a steady voltage, and the duty sets where that
voltage sits.

The instrument's front end drives its offsets with pulse trains from a timer. That a resistor and a capacitor average them,
as this circuit does, is not in the firmware, and we have not traced it on the board.

{{ figure("pulses-duties", "Two square waves, each with three cycles: one with a short high part, one with a long one. A dashed line marks each one's average, the low level plus the duty times the gap between the levels.") }}

### The duties the firmware sets

The front end's offset PWM starts with a compare value of {{ o.compare }} in a period of {{ o.counts }} counts: {{ o.duty }} of
the period. So the pulses spend that share of each cycle at one level and the rest at the other, whichever polarity the pin
takes. The counter runs from zero to the top of the period, and the period is the top plus one.

We have not worked out the frequency of that PWM. It is the timer's clock over {{ o.counts }} counts, and we have not worked
that clock out.

{% if board.id == "zt703s" %}
On the ZT-703S the 1 kHz reference is a pulse train as well: its compare value is {{ rf.compare }} of {{ rf.counts }} counts, so its
duty is {{ rf.duty }}, at {{ fw.reference_hz }}.
{% endif %}

### Measure it

You need the breadboard, the generator, the resistor R1 and the capacitor C1 of the build, both probes, the meter's test leads,
and two clip leads ({{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }}). Build the circuit as
{{ ref("practice/pwm", "A voltage made from pulses") }} says, with its wiring and its checks, but leave the generator's signal
lead off until step 2 below. This section adds one thing to that build: the readings at two duties.

1. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With both leads lifted, select DC volts, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Clip the black lead on C1's minus leg, in the ground row, and the red
   lead on its plus leg, in the output row. They stay there for the whole measurement.
2. Clip the generator's signal lead on the input row, last of all. Hold {{ key("MODE") }} for the generator. Set a square wave at
   {{ c.pwm_hz }}, as {{ ref("generator/waveforms", "Waveform and frequency") }} shows, and a duty near one end of its range, but
   not at the very end. Switch the output on, and check that it reads {{ says("On") }}.
3. Tap {{ key("MODE") }} for the oscilloscope. Show channel 1 as {{ ref("practice/pwm", "Look at the pulses") }} says, on DC
   coupling. Read its low level, its high level and its duty with the readouts, as
   {{ ref("scope-measure/readouts", "Choose the readouts") }} explains, and write the three numbers down.
4. Press {{ key("MODE") }} for the meter. At least {{ c.five_tau }} must have passed since the last change of the duty, so that C1
   has settled. This is the steady level of {{ ref("practice/pwm", "Read the steady level") }}, and here the statistics average it.
   Turn them on, as {{ ref("dmm-tools/statistics", "Statistics") }} shows. With the leads on their clips, choose
   {{ menu("Measurement", "Statistics", "Reset statistics") }}, so that no reading from before counts. Read the average once it
   settles, and write it down.
5. Hold {{ key("MODE") }} for the generator, set the duty near the other end of its range, and repeat steps 3 and 4. Do not leave
   out the reset: a change of the duty does not clear the statistics, and until you reset them the average still holds the
   readings of the first duty.
6. Unclip the generator's signal lead first. Then take the meter's clips off. Write the two duties, the two averages and the two
   sets of levels down together.

**Check.** Each average is the low level plus the duty times the difference between the high and the low level you read on
channel 1, to within the ripple, about {{ c.ripple }} of that difference at half duty, and to within the scope's own step as
well: {{ ref("between/to-number", "A voltage becomes a number") }} explains that step. So set the volts per division so that
channel 1's two levels fill the screen, which makes the step as small as the scope gives. A reading outside that is a fault to
look for first in the duty setting and in the wiring.

### In the instrument

{% if board.inside is defined %}The front end is a block of {{ ref("inside/blocks", "How the parts work together") }}. It drives its offsets from two
pulse trains of one timer, TIM8, as that block diagram names them. The firmware gives the start value of the first, and its
duty is {{ o.duty }}, as above. That those pulses are averaged into a level, as the circuit above does, is not in the firmware,
and we have not traced it on the board. We have not worked out their frequency, as above.{% else %}We have not examined the board of the ZT-703S for its front end, so we do not say how its offsets are set.{% endif +%}

**Read more.** {{ book() }}.
