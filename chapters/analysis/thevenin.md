{#! sources: physics: Thévenin's theorem (a network of sources and resistors, seen from two points, behaves as one voltage source in series with one resistance; the voltage is the open-circuit voltage; the resistance is found with the sources replaced by their own resistance, or from two readings); this manual: practice/divider (its worked Thévenin resistance), electricity/resistance ("The voltage across one part"), electricity/series-parallel, analysis/kirchhoff, reference/specifications; course/examples.yml (loaded-divider); electricity/short-open (a wire across a battery); figures thevenin-equivalent and loaded-divider !#}
{% set d = ex("loaded-divider") %}
A network of sources and resistors can be tangled, but from the two points where you connect something to it, it behaves like something very simple: **one source and one resistance in series**. This is **Thévenin's theorem**, and the pair is the **Thévenin equivalent**. It lets you work out what any load will do without working out the whole network again.

### The idea

Take the divider of {{ ref("practice/divider", "A voltage divider") }}: two equal resistors across the battery, and the output at the point where they meet. Seen from that point and the minus side, the whole circuit acts as a voltage in series with a resistance. Connect a **load**, anything that takes current from those two points, and the output sags, as the voltage of any source with a resistance of its own sags under load.

{{ figure("thevenin-equivalent", "The divider drawn as a box with two terminals, and beside it one source in series with one resistance. Whatever you connect to the two terminals, it cannot tell which box feeds them.") }}

The voltage across a load $R_L$ fed by the pair is

$$V_{\mathrm{th}} \cdot \frac{R_L}{R_{\mathrm{th}} + R_L}$$

where $V_{\mathrm{th}}$ is the source and $R_{\mathrm{th}}$ the resistance.

### Finding the pair

The first item gives the voltage. The other two are two ways to the same resistance: one is worked out on the drawing, the other comes from two readings on the circuit.

1. **The voltage.** Read the voltage between the two points with nothing connected. That is $V_{\mathrm{th}}$. For the divider it is {{ d.unloaded }}, half the battery, worked out.
2. **The resistance, by working it out.** This is done on paper only. In the drawing, put a plain line in the place of the battery, because its own resistance is almost nothing. Never do that on the breadboard: a wire across a real battery is a short circuit ({{ ref("electricity/short-open", "A short circuit and an open circuit") }}). Now look into the two points of the drawing. The two resistors of the divider then lie side by side from the output to the minus side ({{ ref("electricity/series-parallel", "Series and parallel") }}), and $R_{\mathrm{th}}$ is {{ d.thevenin_r }}.
3. **The resistance, from two readings.** Read the output unloaded, $V_{\mathrm{open}}$, and with one load $R_L$, $V_L$. The drop across $R_{\mathrm{th}}$ is $V_{\mathrm{open}} - V_L$, and the current through it is $V_L$ divided by $R_L$, so

   $$R_{\mathrm{th}} = R_L \cdot \frac{V_{\mathrm{open}} - V_L}{V_L}$$

With a load of {{ d.load_10k }} the output falls to {{ d.loaded_10k }}, with {{ d.load_100k }} to {{ d.loaded_100k }}, and with {{ d.load_1m }}, a load so light that it hardly shows, to {{ d.loaded_1m }}. All worked out.

{{ figure("loaded-divider", "The divider with a load across its output, and beside it the output voltage with no load and with each of three loads, worked out, not measured.") }}

### Measure it

You need the test leads, the 9 V battery, two resistors of {{ d.r1 }} and {{ d.r2 }} for the divider, one of {{ d.load_10k }} as the first load, one of {{ d.load_100k }} as the second, and a breadboard.

1. Build the divider as in {{ ref("practice/divider", "A voltage divider") }}, and connect the battery last. Read the output with DC volts, the black lead on the ground row and the red lead on the middle row, as in {{ ref("electricity/resistance", "The voltage across one part") }}. That is $V_{\mathrm{open}}$. Lift both leads.
2. Disconnect the battery and check for 0 V as in {{ ref("bench/safe", "Stay safe while you build") }}. Put the {{ d.load_10k }} load across the output, one leg in the middle row and the other in the ground row, and connect the battery last. Read the output again, and lift both leads. That is $V_L$.
3. Work out

   $$R_{\mathrm{th}} = R_L \cdot \frac{V_{\mathrm{open}} - V_L}{V_L}$$

   It should come near {{ d.thevenin_r }}.
4. Work out what the output will be with the {{ d.load_100k }} load:

   $$V_{\mathrm{open}} \cdot \frac{R_L}{R_{\mathrm{th}} + R_L}$$

   Then change the load for that resistor as in step 2, and read the output.

**Check.** The reading of step 4 agrees with the prediction you made in it, within the accuracy of the readings and the resistors' tolerance ({{ ref("reference/specifications", "Reading an accuracy figure") }}). Worked from the parts it should read about {{ d.loaded_100k }}.

### In the instrument

The meter is a load, too. Its input draws a little current through whatever it is connected across, so a divider with large resistances reads low: its Thévenin resistance is large, and the meter's input is no longer large beside it. The manufacturer gives no input resistance for the volts functions, so we give no figure. A probe on a node is a load as well.{% if board.probe is defined %} The leaflet of the probe in the box gives its input resistance as {{ board.probe.input_resistance }}, for its two switch positions.{% endif +%}

**Read more.** {{ book() }}.
