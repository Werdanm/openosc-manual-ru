{#! sources: src:src/ui/editors/channel_editor.cpp; src:include/openosc/acquisition/probe_attenuation.hpp; src:include/openosc/acquisition/request.hpp; src:include/openosc/acquisition/measurements.hpp; src:include/openosc/acquisition/frame.hpp; src:include/openosc/ui/scope/display_scale.hpp; src:src/ui/scope/source.cpp; src:include/openosc/acquisition/spectrum_level.hpp; src:src/data/csv.cpp; src:src/settings/instrument_json.cpp; src:src/application/bode.cpp; src:src/application/zero_calibration.cpp; src:src/instrument/zero_calibration.cpp; docs/SCPI_DESKTOP.md; wiki:Oscilloscope; wiki:Calibration; release:v0.24.7; issue:387; issue:780; screenshots meas-current-channel, meas-current !#}
{#! open: We have not tried a current clamp on the oscilloscope. This section is described from the firmware's source and documentation; its pictures are drawn by the firmware's screen test with no clamp connected. None of our sources describes an adapter for a clamp that ends in two 4 mm plugs. !#}
A **current clamp** is a tool whose jaws close around a wire and sense the current in it, without touching the metal.
With one on **CH1** or **CH2**, the oscilloscope draws how a current changes with time, in amperes: the surge as a
small motor starts, say. For one steady number the multimeter is simpler
({{ ref("dmm-functions/clamp", "Current with a clamp") }}). We have not tried this on an instrument with a clamp.

**You need:** a clamp with a **voltage output** (it gives a voltage in step with the current), its instructions, and a
low-voltage circuit with one wire you can get the jaws around.

::: {.callout .safety}
- Clamp only an **insulated** wire, and leave it insulated. Never strip or split a cable to get at one conductor, above
  all a cable that carries mains. This manual teaches no mains measurement: see
  {{ ref("safety/mains", "Mains electricity") }}.
- The clamp's own limits for current and voltage decide what you may clamp it on. Read them on the clamp and in its
  instructions. The scale on the screen says nothing about them.
- The outer part of the CH1 and CH2 sockets is ground. It is joined to the ground clip of a probe on the other channel, to
  the generator's ground terminal and, with a USB cable in, to the computer. So the outer side of the clamp's plug is
  joined to them too. Unplug the USB cable first. If you also use a probe, its ground clip goes to the circuit's common
  and nowhere else. See {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
:::

### The plug

CH1 and CH2 take a **BNC** plug, the round twist-lock plug that a probe ends in. A voltage-output clamp with a BNC lead goes straight
in. One that ends in two 4 mm plugs is made for a multimeter: use it there, as in
{{ ref("dmm-functions/clamp", "Current with a clamp") }}. We have tried no adapter between the two. Any lead or adapter has
limits of its own, and the lowest rating in the chain applies: see {{ ref("safety/limits", "What the inputs can take") }}.

### Set up the channel and measure

1. Unplug the USB cable. Take the probe on CH1 off the circuit, its tip first and then its ground clip, and unplug it.
2. With nothing in the jaws, plug the clamp into CH1. Switch the clamp on, if it has a switch.
3. Switch the instrument on. If it shows the multimeter, press {{ key("MODE") }}. If the top line reads
   {{ says("STOP") }}, press {{ key("HOLD") }} to run.
4. Press {{ key("F1") }} until the Scale card is lit and names CH1. Press {{ key("MENU") }}. The {{ says("CHANNEL") }}
   panel opens. (If CH1 is off, the card names only CH2. Press {{ key("MENU") }} all the same, set the row
   {{ says("Channel") }} to {{ says("CH1") }} and switch {{ says("Enabled") }} on.)
5. On {{ says("Coupling") }}, leave {{ says("DC") }} to see the whole current. {{ says("AC") }} shows only the part that
   changes.
6. Move down to {{ says("Type") }} and press {{ key("MENU") }}. Choose {{ says("Current") }} with {{ key("↑") }} or
   {{ key("↓") }} and press {{ key("MENU") }}.
7. Move down to {{ says("Probe") }} and press {{ key("MENU") }}. Choose the scale printed on your clamp:
   {{ says("100mV/A") }}, {{ says("10mV/A") }} or {{ says("1mV/A") }}. Press {{ key("MENU") }}. Always check this row:
   the instrument does not know your clamp. A clamp marked 1 mV/10 mA is a 100 mV/A clamp. With any other scale, set
   {{ says("Type") }} back to {{ says("Voltage") }} and {{ says("Probe") }} on {{ says("1:1") }}, and divide the volts you read
   by the clamp's volts per ampere: the cards then stay in V.

{{ shot("meas-current-channel", "The Channel panel of CH1 with Type on Current and Probe on 100mV/A, as the firmware's screen test draws it. It counts two pages; on the instrument there are three.") }}

8. Press {{ key("F4") }} until the picture is back. The card under {{ key("F2") }} ends in A, as in
   {{ says("CH1 DC A") }}, and the Scale card shows amperes per division.
9. For a DC current, zero the clamp with the jaws still empty, using its own zero control. If it has none, note where
   the trace rests and take that away from later readings.
10. Switch the circuit off. Close the jaws fully around **one** insulated wire. If the clamp has an arrow, point it the
    way the current flows, from the supply's plus to the load: the other way round, the trace goes down where the
    current rises. Then switch the circuit on.
11. Press {{ key("F1") }} if its card is not lit, then {{ key("↑") }} or {{ key("↓") }} until the wave fits the grid.
    Read how far the trace stands from where it rested with the jaws empty: the number of divisions times the amperes
    per division. Three divisions at 5 A are 15 A.
12. Switch the circuit off and take the clamp off the wire.

To catch the surge as something starts, set the scale for the largest current you expect and arm a single capture
before you switch the circuit on: {{ ref("scope-trigger/modes", "Auto, Normal and Single") }}.

{{ shot("meas-current", "CH1 as a current: its Scale card reads 5A per division. The signals are the screen test's own, no clamp was connected, and the empty readouts above the grid still say Vpp.") }}

### What reads in amperes

On a channel set to {{ says("Current") }}:

- The scale per division and the trigger level.
- The measurements that are heights, such as Max and RMS. Peak to peak is named Ipp, not Vpp.
- Level cursors. Their difference is named dI.
- The {{ ref("scope-measure/fft-levels", "FFT") }} on its {{ says("Linear") }} scale. {{ says("dBV") }} and
  {{ says("dBu") }} are levels of volts: with either chosen, the plot reads {{ says("dBFS") }}.
- {{ ref("scope-measure/math-functions", "MATH") }}: a current and a voltage can be multiplied, which gives watts, or
  divided. They cannot be added or subtracted.
- The {{ ref("scope-decode/what-decoding", "protocol decoder") }}'s thresholds.
- A saved CSV file: its column is named `ch1_amperes`, or `ch2_amperes`.
- Replies to a {{ ref("computer/remote-scope", "computer's commands") }}.

**The wrong scale on a stopped trace?** Change {{ says("Probe") }}. The trace stays where it is, and its scale, readings
and cursors, and files saved from it, follow at once, also while Normal or Single waits for a trigger. After a finished
Single the change also arms the oscilloscope again, and the next trigger replaces the trace: note or save what you need
first. A change of {{ says("Type") }} applies only to the next capture.

### What will not work with a current probe

The Bode analyzer, the gain calibration and the channel match measure volts. Each refuses with
{{ says("Not for a current probe: set Type to Voltage") }}:

- {{ ref("scope-bode/run", "Bode") }}, when you choose Run sweep, if either channel is set to current.
- {{ ref("calibration/how#gain", "Gain calibration") }}, if the channel being calibrated is.
- {{ ref("calibration/how#match", "Match the two channels") }}, if either is.

### Go back to volts

The Type and Probe of a channel **stay after you switch off**. Undo them when you finish:

1. Open the panel as in step 4 and set {{ says("Type") }} back to {{ says("Voltage") }}.
2. Check {{ says("Probe") }}. It does not return to what it was. After 100mV/A it reads {{ says("10:1") }}, after 10mV/A
   {{ says("100:1") }}, and after 1mV/A {{ says("1000:1") }}. Set the row to the position of your probe's switch:
   {{ says("1:1") }} for X1, {{ says("10:1") }} for X10.
3. Press {{ key("F4") }} to close the panel. The Position card ends in x and a number again. Unplug the clamp.

### What can go wrong {.checks}

- **The card shows V, not A.** {{ says("Type") }} is still Voltage, or you set it on the other channel. Or no capture has
  come since: press {{ key("HOLD") }} if the top line reads {{ says("STOP") }}, and choose the trigger mode
  {{ says("Auto") }} if it reads {{ says("WAIT") }}.
- **A flat line with current flowing.** Both wires are in the jaws, the jaws are not closed, the clamp is off or its
  battery flat, or the current is steady and either the coupling is AC or the clamp is a kind for alternating current only. Or the current is too small: the finest scale is
  20 mV from the clamp per division, which is 200 mA at 100 mV/A, 2 A at 10 mV/A and 20 A at 1 mV/A.
- **Every number is ten times too big or too small.** The scale chosen is not the clamp's, or the clamp has a range
  switch of its own.
- **Amperes where you expected volts, days later.** The setting stayed. See Go back to volts, above.
- **OpenOSC Panel shows V.** This browser program (we read version 0.58.1) does not ask the instrument for
  {{ says("Type") }}. It labels the channel in V although the numbers are amperes: 2 V there is 2 A. Check {{ says("Type") }} on the instrument.
