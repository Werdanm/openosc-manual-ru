{#! sources: physics: superposition (in a network of resistors with several sources, the voltage at any point is the sum of the voltages that each source would make alone, the others replaced by their own resistance; it holds for parts that follow Ohm's law and does not hold for power); this manual: analysis/kirchhoff, analysis/thevenin, electricity/resistance ("The voltage across one part"), safety/usb-not-isolated (R12: one common), power/step-down (a module: NOT RUN), power/rails (a power bank that switches itself off); course/examples.yml (superposition-node, tol-10k: the resistors' tolerance, ds-lm2596 output_range and supply_range); figure superposition; the 5V pin's own resistance and rating are not in our data, so the section gives the current the circuit asks of it and no rating !#}
{% set x = ex("superposition-node") %}
{% set u = ex("ds-usb20") %}
{% set m = ex("ds-lm2596") %}
{% set t = ex("tol-10k") %}
Some circuits have more than one source. **Superposition** says how to work them out: find what each source does to a point on its own, with the other sources replaced by their own resistance, and then add the effects. It holds for parts that follow Ohm's law. It does not hold for power, which goes as the square of the voltage and so does not add.

### One circuit, two sources

{{ figure("superposition", "A 9 V battery through R1 to a node N, R3 from N to ground, and the small board's 5V pin through R2 to N. The meter's red lead is on N; its black lead and the board's GND are on ground.") }}

The battery's plus reaches the node N through R1, and the small board's 5V pin reaches it through R2. R3 goes from N to ground. R1 is {{ x.r1 }}, and R2 and R3 are {{ x.ohms }} each. The battery's minus and the board's GND are on the ground row, the circuit's common.

### Each source alone

A source is taken out of this circuit by moving one leg of its own resistor to the ground row. A wire is never put across the source itself: that is a short circuit. Every leg moves with both supplies off, as the steps of "Measure it" say.

**The battery alone.** Take R2's free leg off the 5V pin and put it on the ground row, so that a wire to ground stands in for the pin. R2 and R3 are now side by side from N to ground, and R1 and that pair divide the battery's {{ x.volts }}: N sits at {{ x.battery_alone }}.

**The pin alone.** Put R2 back on the pin, and take R1's free leg off the battery's plus and put it on the ground row. R1 and R3 are now side by side, and R2 and that pair divide the pin's {{ x.pin_volts }}: N sits at {{ x.pin_alone }}.

**Both.** Join both sources again and add: N sits at {{ x.both }}, which is {{ x.battery_alone }} plus {{ x.pin_alone }}. Neither source's own resistance is counted; the pin's is not established.

**What the pin gives.** With both sources on, the pin gives out {{ x.pin_out_both }} through R2, and with the pin alone {{ x.pin_out_alone }}. N is highest with both, at {{ x.highest }}, below the pin's {{ x.pin_volts }}, so the current runs out of the pin. It would run into the pin only if the battery lifted N above the pin's own voltage. At {{ x.pin_low }}, the lowest voltage the USB specification allows at a port ({{ u.vbus_low_power_port }}, page {{ u.vbus_low_power_port_page }}), that takes a battery of more than {{ x.battery_limit }}, also with R1 and R3 at the ends of their {{ t.tolerance }} tolerance that favour the battery most. A board's pin may sit lower than its port, behind a fuse and a switch or diode whose drops we hold no figure for: with a battery of {{ x.volts }} it would have to be below {{ x.pin_turns }}. The pin of a board without power is that low: at 0 V it takes {{ x.pin_dead }} from the battery. We have no figure for how much the 5V pin may give or take; these currents are what this circuit asks of it.

The same holds when one source is steady and the other changes, a battery and a sine for example: the steady source makes the steady part of the voltage at N, the changing source makes the changing part, and the voltage at N is the two added. We do not build that case here.

### Measure it

You need the test leads, the 9 V battery, a {{ x.r1 }} resistor and two of {{ x.ohms }}, the small board with its USB cable, a USB power bank, jumper wires and a breadboard ({{ ref("bench/kit", "What to buy") }}).

1. With the battery disconnected and the board unplugged, build the circuit of the figure. R1 goes from one row, the plus row, to a second row, N's row. R2 goes from N's row to a third row, the pin's row. R3 goes from N's row to a fourth, the ground row. Join the board's 5V pin to the pin's row and its GND to the ground row. The battery's red wire goes to the plus row and its black wire to the ground row. Check every part and wire against the figure.
2. **Both.** Plug the board into the power bank, not into a computer ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}). Then connect the battery. The power bank goes on before the battery and comes off after it, because the battery pushes a current into a board without power.
3. With both leads lifted, plug the black lead into COM and the red lead into VΩHz, select DC volts, and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Touch the black lead to the ground row first and keep it there. Touch the red lead to the pin's row, then to the plus row, then to N's row, and write the three readings down: the pin's voltage, the battery's, and N. Lift both leads. If the pin's row reads far below {{ x.pin_volts }}, the power bank has switched itself off, as some do at a small load ({{ ref("power/rails", "Measure it: the USB bank's 5 V") }}), or the board's wire is not in the pin's row: disconnect the battery, then unplug the board, and put that right before you go on.
4. **The battery alone.** Disconnect the battery, unplug the board from the power bank, and check for 0 V as in {{ ref("bench/safe", "Stay safe while you build") }}. Move R2's leg from the pin's row to the ground row. Leave the board unplugged: nothing joins its pin to N now. Connect the battery, and read N as in step 3. Lift both leads.
5. **The pin alone.** Disconnect the battery, and check for 0 V again. Put R2's leg back in the pin's row, and move R1's leg from the plus row to the ground row. Plug the board into the power bank; the battery stays off. Read the pin's row and N the same way, and lift both leads. The pin should read as in step 3.
6. Unplug the board from the power bank.

**Check.** The reading of step 3 is the sum of steps 4 and 5, within the readings' accuracy and the resistors' tolerance ({{ ref("reference/specifications", "Reading an accuracy figure") }}). The figures worked out above are for a battery of {{ x.volts }} and a pin of {{ x.pin_volts }}; expect yours to move with your two readings of the sources. If the sum does not agree, take both supplies off as in step 4, and check the wiring against the figure.

### With a step-down module in the pin's place

A module with an LM2596 chip can stand where the pin stands, fed from the same 9 V battery. The battery then does two jobs: it is one of the two sources, and it feeds the other. So it is connected for every reading, the one of the module alone included. We hold no module, so we have not run this, and the figures are worked out.

1. Disconnect the battery, and take the board and its two wires away. Set the module first, with nothing on its output, as {{ ref("power/step-down", "The output is set before anything else touches it") }} says: to {{ x.module_least }} or more, read on the meter. N then stays below the module's output for a battery up to {{ x.module_limit }}, and no current runs into it.
2. Disconnect the battery, and check for 0 V on the module's input and on its output. Put R1's leg back in the plus row, so that R1, R2 and R3 stand as in step 1 above. The module's input goes to the plus row, its ground to the ground row, and its output to the pin's row.
3. **Both.** Connect the battery, and read N and the module's output. Lift both leads.
4. **The battery alone.** Disconnect the battery, and check for 0 V, on the plus row and on the pin's row. Move R2's leg from the pin's row to the ground row. Connect the battery, and read N and the module's output. Lift both leads.
5. **The module alone.** Disconnect the battery, and check for 0 V in the same two rows. Put R2's leg back in the pin's row, and move R1's leg from the plus row to the ground row. Connect the battery again, and read N and the module's output. Lift both leads, and disconnect the battery.

With the module at {{ x.module_least }} and a battery of {{ x.volts }}, N should read {{ x.module_both }} with both, {{ x.battery_alone }} with the battery alone and {{ x.module_alone }} with the module alone. The sheet's line-regulation graph shows {{ m.line_regulation }} ({{ m.line_regulation_condition }}; page {{ m.line_regulation_page }}), not at this circuit's {{ x.module_least }} and light load, and it gives no figure for one. So your own three readings of the output decide: if they differ by more than the readings' accuracy, the module is not a steady source for this exercise, and needs a supply of its own.

### In the instrument

The meter's DC volts reads the voltage at N ({{ ref("dmm-functions/dc-voltage", "DC voltage") }}). Its input resistance may pull the reading down a little; the manufacturer's manual does not give it for the volts functions.

**Read more.** {{ book() }}.
