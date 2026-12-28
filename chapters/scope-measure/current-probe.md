{#! sources: src:src/ui/editors/channel_editor.cpp; src:include/openosc/acquisition/probe_attenuation.hpp; src:include/openosc/acquisition/request.hpp; src:include/openosc/ui/scope/display_scale.hpp; src:include/openosc/ui/scope/channel_filter.hpp; src:src/ui/scope/source.cpp; wiki:Oscilloscope; release:v0.24.7; issue:387; issue:780; screenshots meas-current-channel, meas-current !#}
{#! open: We have not tried a current clamp on the oscilloscope. This section is described from the firmware's source and documentation; its pictures are drawn by the firmware's screen test with no clamp connected. None of our sources describes an adapter for a clamp that ends in two 4 mm plugs. !#}
A **current clamp** is a tool whose jaws close around a wire and sense the current in it, without touching the metal.
With one on **CH1** or **CH2**, the oscilloscope draws how a current changes with time, in amperes: the surge as a
small motor starts, say. For one steady number the multimeter is simpler
({{ ref("dmm-functions/clamp", "Current with a clamp") }}). We have not tried this on an instrument with a clamp.

**You need:** a clamp with a **voltage output**, its instructions, and a low-voltage circuit with one wire you can get the
jaws around.

::: {.callout .safety}
- Clamp only an **insulated** wire, and leave it insulated. Never strip or split a cable to get at one conductor, above
  all one that carries mains. This manual teaches no mains measurement: see
  {{ ref("safety/mains", "Mains electricity") }}.
- The clamp's own limits for current and voltage, in its instructions, decide what you may clamp it on. The scale on the
  screen says nothing about them.
- The outer part of the clamp's plug is joined to the ground clip of a probe on the other channel, to the generator's
  ground terminal and, with a USB cable in, to the computer. Unplug the USB cable first. If you also use a probe, its
  ground clip goes to the circuit's common and nowhere else. See
  {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
:::

### Which clamp

Look these up in the clamp's instructions before you plug it in:

- **What comes out.** It must be a voltage that follows the current from moment to moment. Some clamps give a steady
  voltage for the RMS current: you then see a level, not the shape. A clamp that gives out a **current** (its label names
  mA per A, or a ratio such as 1000:1) is not for this input: with no resistor across its leads, the voltage between them
  can rise high.
- **A resistor at its end.** If the instructions ask for one, such as a 50 Ω terminator, fit it. The scale is right only
  with it.
- **AC or DC.** Many clamps sense only alternating current. For a steady current or the surge of a DC motor, you need one
  made for DC as well.
- **Its highest frequency.** Edges steeper than it can follow are drawn too late and too low.
- **Its scale.** The instrument knows three: 100 mV/A, 10 mV/A and 1 mV/A. A clamp marked 1 mV/10 mA is a 100 mV/A clamp.
  With any other scale, stay in volts: in steps 7 and 8 set {{ says("Type") }} to {{ says("Voltage") }} and
  {{ says("Probe") }} to {{ says("1:1") }}, and divide the volts you read by the clamp's volts per ampere. At 20 mV/A,
  0.30 V is 15 A.
- **Its plug.** CH1 and CH2 take a **BNC** plug, the round twist-lock plug that a probe ends in. A clamp with two 4 mm
  plugs is made for a multimeter: use it there. We have tried no adapter. Any lead or adapter has its own limits, and the
  lowest rating in the chain applies: see {{ ref("safety/limits", "What the inputs can take") }}.

### Set up the channel

1. Unplug the USB cable. Take the probe on CH1 off the circuit, its tip first and then its ground clip, and unplug it.
2. With nothing in the jaws, plug the clamp into CH1. If it has a switch, switch it on.
3. Switch the instrument on. If it shows the multimeter, press {{ key("MODE") }}.
4. Press {{ key("F3") }} until the card above it reads {{ says("CH1 AUTO") }} (or CH2). If the top line reads
   {{ says("STOP") }} or {{ says("SINGLE") }}, press {{ key("HOLD") }}.
5. Press {{ key("F1") }} until the Scale card is lit and names CH1. Press {{ key("MENU") }}. The {{ says("CHANNEL") }}
   panel opens. (If CH1 is off, the card names only CH2. Press {{ key("MENU") }} all the same, set the row
   {{ says("Channel") }} to {{ says("CH1") }} and switch {{ says("Enabled") }} on.)
6. On {{ says("Coupling") }}, leave {{ says("DC") }} to see the whole current. {{ says("AC") }} shows only the part that
   changes.
7. Move down to {{ says("Type") }} and press {{ key("MENU") }}. Choose {{ says("Current") }} with {{ key("↑") }} or
   {{ key("↓") }} and press {{ key("MENU") }}.
8. Move down to {{ says("Probe") }} and press {{ key("MENU") }}. Choose your clamp's scale: {{ says("100mV/A") }},
   {{ says("10mV/A") }} or {{ says("1mV/A") }}. Press {{ key("MENU") }}.

{{ shot("meas-current-channel", "The Channel panel of CH1 with Type on Current and Probe on 100mV/A, as the firmware's screen test draws it. It counts two pages; on the instrument there are three.") }}

9. Press {{ key("F4") }} until the picture is back. The card under {{ key("F2") }} ends in A, as in
   {{ says("CH1 DC A") }}, and the Scale card shows amperes per division.

### Clamp the wire and read

1. For a DC current, zero the clamp with the jaws still empty, using its own zero control. If it has none, note where
   the trace rests: you count from there, not from the zero line.
2. Switch the circuit off. Close the jaws fully around **one** insulated wire.
3. If the clamp has an arrow, turn it the way the current flows: towards the load on the wire from the supply's plus, away
   from the load on the wire back. The other way round, the trace goes down where the current rises.
4. To see the first moment after switching on, prepare a single capture now:
   {{ ref("scope-measure/current-probe-read", "Catch the surge of a start") }}. Then switch the circuit on.
5. Press {{ key("F1") }} if its card is not lit, then {{ key("↑") }} or {{ key("↓") }} until the wave fits the grid.
6. Read how far the trace stands from where it rested with the jaws empty: the number of divisions times the amperes
   per division. Three divisions at 5 A are 15 A. The farthest point is the peak current; from the lowest point to the
   highest is the peak-to-peak current.
7. Switch the circuit off and take the clamp off the wire.

{{ shot("meas-current", "CH1 as a current: its Scale card reads 5A per division. The signals are the screen test's own, no clamp was connected, and the empty readouts above the grid still say Vpp.") }}

Which readouts to trust, and what else reads in amperes:
{{ ref("scope-measure/current-probe-read", "A current on the screen: the surge and the readouts") }}.

### Go back to volts

Type and Probe **stay after you switch off**. Undo them when you finish:

1. Open the panel again and set {{ says("Type") }} back to {{ says("Voltage") }}.
2. Check {{ says("Probe") }}. It does not return to what it was. After 100mV/A it reads {{ says("10:1") }}, after 10mV/A
   {{ says("100:1") }}, and after 1mV/A {{ says("1000:1") }}. Set the row to the position of your probe's switch:
   {{ says("1:1") }} for X1, {{ says("10:1") }} for X10.
3. Press {{ key("F4") }} to close the panel. The Position card ends in x and a number again. Unplug the clamp.

### What can go wrong {.checks}

- **The card shows V, not A.** {{ says("Type") }} is still Voltage, or you set it on the other channel. Or no capture has
  come since: press {{ key("HOLD") }} if the top line reads {{ says("STOP") }}, and choose the trigger mode
  {{ says("Auto") }} if it reads {{ says("WAIT") }}.
- **A flat line with current flowing.** Both wires are in the jaws, the jaws are not closed, the clamp is off or its
  battery flat. Or the current is steady, and the clamp senses only alternating current, the coupling is AC, or the
  channel has a {{ says("High-pass") }} {{ says("Filter") }}. Or the current is too small: the finest scale is
  20 mV from the clamp per division, which is 200 mA at 100 mV/A, 2 A at 10 mV/A and 20 A at 1 mV/A.
- **Every number is ten times too big or too small.** The scale chosen is not the clamp's, or the clamp has a range
  switch of its own.
- **Amperes where you expected volts, days later.** The setting stayed. See Go back to volts, above.
