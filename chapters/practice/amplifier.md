{#! sources: circuits/circuits.yml (amplifier); tools/circuits.py (amplifier_facts: a design estimate that assumes a fixed base-emitter drop and ignores base current; the gain with the emitter's own resistance, kT/q over the emitter current, and its band with the resistors' 1 %, the sheet's least current gain and a probe at X1; generator_output: how C1 charges and empties); physics: a capacitor charging through resistors passes a current that dies away; datasheet:onsemi, 2N3904, 2N3904/D, Rev. 3, October 2024, p1 (the legs) and p2 (the least current gain at 1 mA), printed through ex("ds-2n3904"); boards/zt706s.yml probe (input_resistance, the X1 input); book citations are printed by book() from the manual's data, and the writer of this amendment opened neither book; this manual: generator/waveforms, generator/background, generator/level-dac, generator/level-module, dmm-functions/dc-voltage, scope-controls/vertical, scope-measure/readouts, scope-measure/math-fft, scope-bode/run, scope-first/probe, scope-trigger/edge, dmm-first/battery, bench/safe !#}
{% set c = circuits["amplifier"].facts %}
{% set x = ex("ohm-loop-10k") %}
{% set q = ex("ds-2n3904") %}
{% set g = ex("ds-zoyi-zt706s") %}
{% set ag = ex("amp-gain") %}
A transistor can make a small wave bigger. The circuit has one transistor, a few
resistors and one capacitor. The small wave goes into the base, and a bigger copy comes out of the collector,
turned upside down.

**What it teaches.** How a transistor's base voltage sets how much current flows, why the output is inverted,
and how two resistors set the gain, with a small part from the transistor itself.

{{ circuit("amplifier", "A one-transistor amplifier. The generator's signal is made smaller by R5 and R6, then goes into the base through C1. Channel 1 shows the reduced signal, and channel 2 shows the collector, where the bigger copy comes out.") }}

### What you need

{{ bom("amplifier") }}

You also need both probes and the multimeter.

The 2N3904's sheet numbers its legs {{ q.pins }} ({{ q.pins_condition }}, page {{ q.pins_page }}): with the flat face towards you
and its legs pointing down, they run in that order from the left. The same numbers stand beside the transistor in the
drawing. Other transistors have other pins: check the part's sheet.

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}.

1. Push **Q1** into the breadboard with its three legs in three different rows: the emitter, the base and the
   collector.
2. Push **R4** from the emitter row to the ground row.
3. Push **R3** from the collector row to a free row, the supply row. The battery's red wire goes there in step 9.
4. Push **R1** from the supply row to the base row, and **R2** from the base row to the ground row.
5. Push **R5** in with one leg in a free row, the input row, and its other leg in a row of its own, the point GEN of the
   drawing. Push **R6** from the input row to the ground row.
6. Push **C1** in with its plus leg in the base row and its minus leg in the input row. C1 is an electrolytic:
   its plus leg is the longer one.
7. Clip the channel 1 probe to the input row, where R5, R6 and C1 meet, and not to GEN. Most circuits with the
   generator have channel 1 on GEN itself. Here it looks behind R5, at the small wave that goes into the amplifier: at
   GEN the wave is about {{ c.reduction }} times as big, and the gain would come out that much too small. Clip the
   channel 2 probe to the collector row. Clip **both** ground clips to the ground row, and connect the generator's ground
   there too.
8. Check every wire against the drawing.
9. Connect the battery: its red wire to the supply row, and its black wire to the ground row.
10. Wait until C1 has charged. As the battery goes on, C1 charges from the base row through R6, and the voltage this
    current makes across R6 is on the point GEN too: {{ c.settle_peak }} at first, and under {{ c.settled }} after
    {{ c.settle_time }}, worked with C1 a fifth above its mark. A wait of {{ c.settle_wait }} is more than enough.
11. Check it. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter. With both leads lifted, select DC
    volts, and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Touch the black lead to
    the ground row, then the red lead to the row of R5's free leg, the point GEN. It should read close to 0 V, a few
    thousandths of a volt at most. If it stays above that, C1 lets a steady current through, because it is shorted, worn out
    or the wrong way round, or R6 does not join the input row to the ground row, and C1 then charges only slowly, through
    the meter and the probe. In either case leave the generator's lead off, disconnect the battery, and check C1 for 0 V as
    "When it goes wrong" says before you touch it or change anything. When the reading is right, lift both leads and press {{ key("MODE") }} to go back to the scope.
12. Last, connect the generator's signal lead to the point marked GEN, as in
    {{ ref("practice/building#generator", "How to build a circuit") }}.

Each time the battery has been off, do steps 10 and 11 again before the generator's signal lead goes on.

The generator's lead meets R5, and C1 follows it, so once C1 has charged, no steady voltage of the circuit has a path to the generator's output.
The most that could flow through the output, with C1 shorted, is the supply's {{ x.volts }} over R5's {{ x.ohms }}:
{{ x.current }}.

The manufacturer's manual for the ZT-706S says of the generator's output: "{{ g.generator_output }}" (page {{ g.generator_output_page }} of its PDF). The ZT-703S manual does not mention it. We have no figure for the output's resistance, or for the current it can take. In this circuit the wait and the order, the generator's lead on last and off first, keep C1's charge from passing through the output in either direction. The figures that follow are for the wrong order: the circuit's own charge, worked from the parts with the output at rest and its own resistance left out. If the lead were already clipped on when the battery went on, C1 would charge through R5 and the output: up to {{ c.charge_peak }}, for about {{ c.charge_five }}. If the battery came off with the lead still on, C1 would empty back through R5: the current starts at {{ c.junction_peak }}, because the transistor's base junction takes current as well while C1 is above about 0.7 V (worked with 0.65 V for a conducting junction), which lasts {{ c.junction_time }}; the resistors alone then carry {{ c.junction_end }} and falling, and it is over in under {{ c.empty_five }}. {% if board.observed is defined %}The instrument's own 1 kHz square is a further current: it is on the signal terminal while the output is off, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off, and at the height read once on one ZT-706S ({{ board.observed.probe_reference.peak_to_peak }}) it would drive about {{ c.reference_peak }} through R5 while it is high, worked as one step across R5 with R6 and the bias resistors behind C1.{% else %}The instrument's own 1 kHz square is a further current: it is on the signal terminal while the output is off, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. We have no reading of its height on this model, so we give no figure.{% endif +%}

### Measure it

1. Set both probes to X1, and the channels to match, as in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.
   Set both channels to AC coupling, as in {{ ref("scope-controls/vertical", "Open the channel panel") }}: the collector
   sits at a steady level, and AC coupling keeps channel 2 on the screen. Set channel 1 to {{ c.ch1_division }} per
   division and channel 2 to {{ c.out_division }} per division, as in
   {{ ref("scope-controls/vertical", "Change the volts per division") }}.
2. Set the generator to a sine wave of {{ c.f_test }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}.
   {% if board.id == "zt703s" %}The volts the ZT-703S shows for its level are an estimate, and the manufacturer gives
   no voltage for it. Start with Low. See {{ ref("generator/level-dac", "Output level") }}.
   {% else %}The ZT-706S sets its amplitude in volts, and the amplitude is nominal on this model. R5 and R6 make the
   signal about {{ c.reduction }} times smaller, so start with an amplitude of about {{ c.gen_start }}. See
   {{ ref("generator/level-module", "Output level") }}.
   {% endif %}Switch the output on. Trigger on channel 1, with the level inside its wave, as in
   {{ ref("scope-trigger/edge", "Set up an edge trigger") }}.
3. Look at channel 1 first. It is the reduced signal, the wave that goes into the base. Read its peak-to-peak height,
   as in {{ ref("scope-measure/readouts", "Choose the readouts") }}, and adjust the generator while you read it, until
   it is about {{ c.ch1_target }} peak to peak.
   {% if board.id == "zt703s" %}On the ZT-703S, change the Amplitude row on the Params panel a step at a time: the
   level then reads Custom. If you cannot get close, use the figure channel 1 reads. If a wave runs off the grid, give its channel more volts per
   division.
   {% endif %}
4. Look at channel 2. It is a bigger copy of channel 1, turned upside down. On the screen the two waves stand about equally
   tall, because channel 2 has more volts per division: the figure below shows it. So read the heights in volts. Channel 2's
   peak-to-peak height should be about {{ c.gain }} times what channel 1 reads: for {{ c.ch1_target }} in, about
   {{ c.out_expected }} out.

   Where that number comes from: R3 over R4 is {{ c.gain_ratio }}. The transistor's emitter has a small resistance of its
   own, in series with R4. It is about {{ c.emitter_own }} at this current, and it brings the gain down to {{ c.gain }}. Your
   answer can lie between {{ c.gain_low }} and {{ c.gain_high }} times. That band has the {{ ag.tolerance }} of the four
   resistors in it, a transistor with any current gain from the sheet's least upwards ({{ q.hfe_1ma }}: {{ q.hfe_1ma_condition }},
   page {{ q.hfe_1ma_page }}), and the channel 2 probe, which at X1 puts its {{ c.probe_x1 }} beside R3. What the scope itself
   misreads comes on top.
5. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter. With both leads lifted, select DC volts
   as in {{ ref("dmm-functions/dc-voltage", "How to measure") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Put the black lead on the ground row. Then touch the red
   lead to the base row, to the emitter row and to the collector row. The base is about {{ c.base }}, the emitter about
   {{ c.emitter }}, and the collector about {{ c.collector }}. The emitter's current is about {{ c.current }}. The resistors' {{ ag.tolerance }} alone
   puts the base between {{ c.base_low }} and {{ c.base_high }}, the emitter between {{ c.emitter_low }} and {{ c.emitter_high }}, and the collector between
   {{ c.collector_low }} and {{ c.collector_high }}. The battery's own voltage, the junction's drop and the transistor's gain, which loads the divider, add their spread to that. Lift both leads and press {{ key("MODE") }} to go back to the scope.
6. Run the sweep as in {{ ref("scope-bode/run", "Running a sweep") }}, with the level left as small as step 3 set it. The flat part of the curve reads about {{ c.gain_db }}, the gain of step 4 in decibels. The sweep
   {% if board.id == "zt703s" %}has its own Drive row on the ZT-703S{% else %}uses the generator's amplitude on the ZT-706S{% endif %}.
7. Press {{ key("F4") }} to leave the Bode screen. Show the spectrum of channel 2 as in {{ ref("scope-measure/math-fft", "MATH and FFT") }}. With a small input, the
   output shows one line at the input's frequency.

{{ figure("amplifier-screen", "What the screen should show at the settings of step 1: channel 2 upside down, and about as tall as channel 1. Drawn from the circuit's numbers, not measured.") }}

### When it goes wrong

Before you move a part or a wire for any of these, disconnect every source, the generator's signal lead first and then the battery, and check for 0 V on DC volts as in
{{ ref("bench/safe", "Stay safe while you build") }}: if the oscilloscope is showing, press {{ key("MODE") }}
for the multimeter. C1 empties by itself through R2 and R6 in about {{ c.empty_five }}. Neither of its legs is on the ground row. So to
check it, with every source off, first take off both probes, their ground clips and the generator's ground lead: inside the
instrument the clips and that lead are joined, and the meter should be alone on the circuit. Then hold the red lead on the base row,
where C1's plus leg is, and the black lead on the input row. When you have made the change, put the probes, their ground clips and the
generator's ground lead back, check the circuit against the drawing, connect the battery, wait for C1 as in steps 10 and 11 of "Build it" and, last, connect the generator's
signal lead. For the DC volts readings below, set up the meter as in
step 5 above, with the supplies on. Each time you have used the meter, lift its leads and press {{ key("MODE") }} to go back to the scope.

- **Channel 1 shows a 1 kHz square where you expect your sine.** The generator's output is off, and that square is
  the {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}, not a fault. Switch the output on,
  as in {{ ref("generator/background", "Keeping the output on") }}.
- **Channel 1 is flat.** The output is off with 1 kHz reference switched off, or the signal lead is not on the
  terminal or not on R5.
- **Channel 2 shows no wave, and the collector reads close to the battery's voltage on DC volts.** The transistor
  is off. Check the base on DC volts: it should be about {{ c.base }}.
- **Channel 1 shows the wave, channel 2 does not, and the collector reads about {{ c.collector }} on DC volts.** The
  transistor is set up as it should be, but no wave reaches it, or none reaches channel 2. C1 is not in the input row and
  the base row, or the channel 2 probe is not on the collector row, or channel 2 is switched off.
- **The output is not inverted.** Check the transistor's legs against the description above.
- **The transistor gets hot.** A transistor taking far more current than it should can get hot enough to burn. Unclip the generator's signal lead and take the
  battery off at once, and touch the transistor only after it has cooled. Then check which way round the battery is: its red wire goes to the supply row.
- **Channel 2 looks rounded off at the fast end of a sweep.** The probe's own capacitance can do that at a
  high collector resistance. Try the X10 setting on channel 2, as in
  {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.

::: {.callout .try}
Switch the spectrum off, as in {{ ref("scope-measure/math-fft", "Look at one") }}. Then turn the generator's level down until channel 2 is a small wave. The gain has not changed, so the output is
smaller in the same proportion as the input.
:::

**Read more.** {{ book("amplifier") }}.
