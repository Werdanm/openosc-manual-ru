{#! sources: datasheet:Texas Instruments, LM2596 SIMPLE SWITCHER Power Converter 150-kHz 3-A Step-Down Voltage Regulator, SNVS124G Rev. G, March 2023 (course/datasheets.yml lm2596: its figures, pages and conditions); physics: a step-down converter's output is below its input, and its duty is the ratio of the two only while the coil's current never falls to zero; the kit's meter and scope references (dmm-functions/current, dmm-first/battery, scope-controls/vertical, scope-measure/readouts); safety/current-jacks (the surge at switch-on, and the 10A jack for it); safety/usb-not-isolated (no source says whether COM is joined to the probes' ground); src:src/measurement/dmm/ranges.cpp (the smallest DC amps range shows four decimals on both boards); bench/safe; no module is in the kit, so every reading is an expectation !#}
{% set lm = ex("ds-lm2596") %}
{% set sdi = ex("step-down-in") %}{% set sdm = ex("step-down-max") %}
{% set sdl = ex("step-down-load") %}{% set sdd = ex("step-down-duty") %}
A step-down module is a small board with a converter chip, a coil, a diode, capacitors and a trimmer that sets its output. It is an optional kit part. Its chip is the LM2596, and the figures below are the chip's, from Texas Instruments' data sheet, each with its page. The module's own parts are not in that sheet.

**This section is NOT RUN.** We hold no module, so every reading here is an expectation from the chip's data sheet, not a measurement. Until someone measures one, nothing below is a result.

The chip takes {{ lm.supply_range }} (page {{ lm.supply_range_page }}), so the kit's {{ sdi.volts }} battery is inside its range. The chip's output is set by two resistors on the module, by the formula (page {{ lm.formula_page }}):

$$V_{\mathrm{OUT}} = V_{\mathrm{REF}} \left(1 + \frac{R_2}{R_1}\right)$$

with $V_{\mathrm{REF}} = {{ lm.vref | tex }}$. Its output runs from {{ lm.output_range }} (page {{ lm.output_range_page }}). A step-down converter only lowers a voltage, so from the {{ sdi.volts }} battery the output stays below the battery's own voltage, wherever the trimmer stands.

### The output is set before anything else touches it

A module can arrive set to a voltage we do not know. From the {{ sdi.volts }} battery that can be anything up to nearly the battery's voltage. That is too much for a part made for {{ sdl.volts }}, and for some of the kit's resistors: the {{ sdm.ohms }} one is rated at {{ sdm.rating }}, and across the whole {{ sdm.volts }} it would take about {{ sdm.power }}. So the trimmer is set, and the output read on the meter, before the output goes to any circuit.

### Measure a module (NOT RUN)

1. With the battery off, put the module on the breadboard with nothing connected to its output. It uses four rows, and the module's own label shows which of its points goes where. The battery's red wire goes into the plus row. A jumper wire joins the plus row to the input row, where the module's plus input is; this wire comes out later, when the current is measured. The module's plus output goes to the output row, and its ground to the ground row, with the battery's black wire. The chip's pins are not the module's pads.
2. With both leads lifted, set the meter to DC volts, and check the three things as {{ ref("dmm-first/battery#check", "Measure a battery") }} says. Clip the black lead on the ground row, then the red lead on the output row.
3. Connect the battery last. Turn the trimmer a little at a time, watching the meter, until it reads the voltage you want. The measurements below take {{ sdl.volts }}. Write the reading down. Stop before the output is higher than any part of the circuit you will feed takes. Each part's limit is on its own entry; the kit's resistors are rated at {{ sdm.rating }}.
4. Disconnect the battery, and wait until the meter reads close to 0 V: the module's output capacitor can hold its charge for a while. Then lift both leads. Only now connect the output to a circuit, and connect the battery again last.
5. Disconnect the battery whenever the module is not in use. We hold no figure for its idle draw, so we do not leave it on.

### Look at the ripple (NOT RUN)

1. With the battery off and both meter leads off the circuit, clip the channel 1 probe's ground clip to the ground row and the probe to the output row.
2. Press {{ key("MODE") }} for the oscilloscope. Set channel 1 to AC coupling, as {{ ref("scope-controls/vertical", "Open the channel panel") }} says: the steady voltage is blocked, so the ripple is what is drawn.
3. Connect the battery last. Set the time per division so that a few cycles fit the screen, and read the ripple's peak to peak as {{ ref("scope-measure/readouts", "Choose the readouts") }} says.
4. Disconnect the battery and set channel 1 back to DC coupling. Take the probe and its ground clip off the circuit, and leave them off. In the next measurement the meter goes into the plus wire, and no source says whether the meter's COM and the probes' ground are joined inside the instrument ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}). If they are, a ground clip left on the ground row shorts the battery through the instrument.

The ripple should repeat at the switching frequency. The chip's typical value is {{ lm.frequency_typ }} (page {{ lm.frequency_typ_page }}); its range is {{ lm.frequency_25c }} at 25 °C and {{ lm.frequency_range }} over the full temperature range (page {{ lm.frequency_25c_page }}). With no load the chip can leave pulses out, because its least duty is {{ lm.duty_least }} (page {{ lm.duty_least_page }}), and the ripple then repeats more slowly. Its size depends on the module's own output capacitor, and we give no figure for it.

### Power in against power out (NOT RUN)

One load stays on the output through all of these steps, so that the input and the output are read in the same state.

1. With the battery off, and the probe and its ground clip off the circuit, put a kit resistor of {{ sdl.ohms }} from the output row to the ground row. At a set output of {{ sdl.volts }} it draws about {{ sdl.current }}.
2. Press {{ key("MODE") }} for the meter. With both leads lifted, select DC volts and check the three things. Connect the battery last. Touch the black lead to the ground row first, then the red lead to the input row and then to the output row. Write both voltages down. Disconnect the battery, wait until both rows read close to 0 V, and lift both leads.
3. Take out the jumper wire between the plus row and the input row. Move the red lead to the 10A jack and select DC amps, as {{ ref("dmm-functions/current", "How to measure") }} says: the hint reads {{ says("COM+10A") }}. We take this jack and not the mA jack because the module's capacitors fill at the moment the battery goes on, and we have no figure for that surge ({{ ref("safety/current-jacks", "The current jacks") }}). The function still shows a tenth of a milliamp on its smallest range.
4. Clip the black lead on the input row and the red lead on the plus row: the meter now bridges the gap. Connect the battery last, and read the input current. Write it down.
5. Disconnect the battery. Lift both leads, and move the red lead back to VΩHz. Only then select DC volts and check the three things. Touch the black lead to the ground row first, and check that the plus row, the input row and the output row each read close to 0 V. Lift both leads, and put the jumper wire back between the plus row and the input row.

The input power is the input row's voltage times the input current, $P_{\mathrm{in}} = V_{\mathrm{IN}} I_{\mathrm{in}}$. The output current is the output's voltage over the resistor's value, and the output power is that current times the output's voltage. We expect the output power to be less than the input power, and the difference is the module's loss and its own draw. At these currents the module's own draw is a larger share than at a full load. The chip's data sheet gives an efficiency only at 3 A ({{ lm.efficiency }}, page {{ lm.efficiency_page }}, {{ lm.efficiency_condition }}), so we give no efficiency for these currents. The input reading includes the module's own draw, which the sheet does not give.

### The switch node, if the module brings it out (NOT RUN)

If your module has its switch node on a pad, you can watch the switch work. The battery is off, the meter's leads are off the circuit, the jumper wire is back in place, and the resistor of {{ sdl.ohms }} is still on the output. Clip the channel 1 probe's ground clip to the ground row and the probe to that pad. Press {{ key("MODE") }} for the oscilloscope, connect the battery last, and read the frequency and the duty as {{ ref("scope-measure/readouts", "What each one means") }} says.

**The frequency.** Expect one inside the chip's range: {{ lm.frequency_25c }} at 25 °C, and {{ lm.frequency_range }} over the full temperature range. It comes from {{ lm.oscillator }} (page {{ lm.oscillator_page }}); the module's coil and capacitors do not set it. If your reading is outside the range, look at the trace itself before you trust the number. At a light load the pad can ring after each pulse, which the sheet calls normal (page {{ lm.ringing_page }}), and a pulse can be left out, so the readout can count too many cycles or too few. In an overload the frequency is {{ lm.frequency_cut }} (page {{ lm.frequency_cut_page }}). If neither explains it, the chip may not be the one its print names.

**The duty.** While the load is large enough to keep the coil's current flowing all the time, the duty is about $\frac{V_{\mathrm{OUT}}}{V_{\mathrm{IN}}}$: {{ sdd.vout }} out from {{ sdd.vin }} in is about {{ sdd.ratio }}, a little higher because of losses. Our {{ sdl.current }} is far too small a load for that. When the load is light, {{ lm.light_load }} (page {{ lm.light_load_page }}), and a much shorter pulse is enough. So expect a duty well below {{ sdd.ratio }}. The two voltages alone do not give it: the module's coil and the load decide it too.

When you have finished, disconnect the battery, check for 0 V as {{ ref("bench/safe", "Stay safe while you build") }} says, and take the probe and its ground clip off.

### What only the module decides

These are things to read on your module, not figures in this section. The chip's data sheet does not give them for the module:

- its dropout at the kit's currents, which are below the load the chip's own graph uses;
- the range of its trimmer, which may reach less of the chip's output range than the chip does;
- the size of its ripple, and the load below which its coil's current falls to zero in each cycle: its own coil and output capacitor decide them;
- its no-load draw, which the chip's data sheet does not give for a running chip;
- what a short at its output does: the chip's sheet gives a current limit but no short-circuit figure.
