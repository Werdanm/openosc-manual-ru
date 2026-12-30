{#! sources: physics: a gain is the output divided by the input; with an emitter resistor the gain of a common-emitter stage is set by the ratio of the collector and emitter resistors, nearly independent of the transistor's own current gain; a transistor amplifies only while it is between fully on and fully off (the standard relations; no published figure copied); circuits/circuits.yml (amplifier) through tools/circuits.py (amplifier_facts: a design estimate that assumes a fixed base-emitter drop and ignores base current, and gives the test sine, the peak-to-peak height to set on channel 1, the expected output and the clipping limit); course/datasheets.yml (ds-2n3904: the transistor in the circuit, pins, page 1); physics: a conducting junction's own resistance is kT/q over its current (THERMAL_VOLTAGE, tools/circuits.py), in series with the emitter resistor; course/examples.yml (amp-gain: the resistors' ratio, the gain worked with the emitter's own resistance, both in decibels, and its band from the resistors' 1 % tolerance, circuits/parts.yml's resistor pack note, the transistor's least current gain, ds-2n3904 hfe_1ma, and the probe's load at X1); this manual: practice/amplifier (the circuit, its build and its measurements, and the generator's connection), scope-bode/run (the Bode plot, in which the gain is read over frequency), scope-measure/readouts (the peak-to-peak readout) !#}
{% set c = circuits["amplifier"].facts %}
{% set q = ex("ds-2n3904") %}
{% set g = ex("amp-gain") %}
A gain is an output divided by an input. A small wave goes in, a bigger copy comes out, and the gain is how many times
bigger. It has no unit, because both are voltages. Engineers often write it in decibels, which is twenty times the
logarithm of the ratio; {{ ref("scope-bode/run", "Run a Bode plot") }} reads it at each frequency.

### What gain is

A gain is measured between two points: the input, where the wave goes in, and the output, where the bigger copy comes
out. The ratio is the output's height over the input's, both peak to peak, at the same frequency. A gain of one means the
output is the input's size. A gain of several means the output is that many times bigger. A negative gain is an
inversion: the output goes up where the input goes down.

### Bias, and why the transistor sits between on and off

A transistor amplifies only while it is between fully on and fully off. With no base current it is off, and its
collector sits at the supply; driven hard on, its collector falls to the emitter, and a bigger wave cannot be made
larger than that. The base voltage, set by the two resistors of the base, holds the transistor in between. That is the
bias. The collector and the emitter resistors then set the gain, as in
{{ ref("practice/amplifier", "A one-transistor amplifier") }}: the base voltage gives the emitter a voltage about the
same as the base's less the base-emitter drop, which is assumed fixed in this design estimate. The emitter current is
that voltage over the emitter resistor, and the collector resistor carries the same current.

{{ figure("gain-waves", "The input and the output of one amplifier on one time axis: the output a bigger copy of the input and turned upside down. Drawn, not measured.") }}

### The gain of the circuit

Start with the bias of {{ ref("practice/amplifier", "A one-transistor amplifier") }}. The design estimate puts {{ c.base }} at the
base, {{ c.emitter }} at the emitter and {{ c.collector }} at the collector, with about {{ c.current }} through the emitter.

The two resistors alone, the collector resistor over the emitter resistor, would give a gain of {{ g.gain }}. The transistor
takes a little of that away. Its emitter has a small resistance of its own, which stands in series with the emitter resistor:
about {{ g.thermal }} divided by the emitter current, here {{ g.emitter_own }}. So the gain is the collector resistor over the emitter
resistor and that small resistance together: about {{ g.gain_worked }}. In decibels it is {{ g.gain_worked_db }}, twenty times the logarithm of the
gain, and that is the number the Bode plot should read.

This figure is not exact. The resistors are 1 % parts. The transistor also takes a base current, and the probe on the collector is a load of
{{ g.probe_x1 }}; both lower the gain a little. With all of these at their limits, and a transistor that has only the least current
gain of its sheet ({{ q.hfe_1ma }}, {{ q.hfe_1ma_condition }}, page {{ q.hfe_1ma_page }}), the gain lies between {{ g.gain_worked_low }} and {{ g.gain_worked_high }}. The
estimate also assumes the base-emitter drop, rather than measuring it.

A small input of {{ c.ch1_target }} peak to peak should give an output of about {{ g.out_worked }}. The output can rise
to about {{ c.out_limit }} peak to peak before it is clipped, and that is the limit of the amplifier, not a fault.

The transistor is a 2N3904, whose legs are {{ q.pins }} (page {{ q.pins_page }} of its sheet). The generator reaches the base
through the resistors and the capacitor of
{{ ref("practice/amplifier", "A one-transistor amplifier") }}, which set the small wave that goes in. The section that
builds the circuit says what flows through the generator's output, in numbers.

### Measure it

You need the amplifier of {{ ref("practice/amplifier", "A one-transistor amplifier") }}, both probes, the meter and the
generator. Build it as that section says, with the generator connected last, and set the sine to {{ c.f_test }}.

1. {% if board.id == "zt703s" %}On the ZT-703S, whose level in volts is an estimate, start with Low, as
   {{ ref("practice/amplifier", "A one-transistor amplifier") }} does.{% else %}On the ZT-706S, start from the amplitude of
   {{ c.gen_start }}, as {{ ref("practice/amplifier", "A one-transistor amplifier") }} does.{% endif %} Set the probes, the coupling and the trigger as its
   {{ ref("practice/amplifier", "Measure it") }} does: with DC coupling the collector's steady voltage would push the wave off the
   screen. Set channel 1 to {{ c.ch1_division }} per division, and channel 2 to {{ c.out_division }} per division, so that each wave
   fits the screen. The gain is a ratio, so the input need not be any one height. Keep channel 2 below its clipping limit,
   {{ c.out_limit }} peak to peak, and well above the trace's noise. Then read both heights with the readouts, as
   {{ ref("scope-measure/readouts", "Choose the readouts") }} explains.
2. Divide the output's peak-to-peak height by the input's. The result is the gain you measured.
3. Check: the ratio lies between {{ g.gain_worked_low }} and {{ g.gain_worked_high }}, as worked above, give or take what you can read off the
   two heights. A ratio near one means the transistor is
   not amplifying: the bias is wrong. A ratio near zero means no output: check the wiring. In either case, read the base,
   the emitter and the collector voltages with the meter, as {{ ref("practice/amplifier", "Measure it") }} does there.
4. Check the inversion: the output's peaks fall where the input's rise.

### In the instrument

We have not identified an amplifier of the instrument by its part on our board.

**Read more.** {{ book() }}.
