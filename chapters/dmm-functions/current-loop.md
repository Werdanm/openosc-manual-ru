{#! sources: docs/DMM_CURRENT_LOOP.md; src:src/measurement/dmm/current_loop.cpp; src:src/application/instruments/meter_keys.cpp; notes-0.23.30 !#}
{#! open: The percentages and tags below are from the firmware's documentation and its source. We have not connected the instrument to a transmitter, so we have not read a loop on an instrument. The steps that open and close the loop, and the way round it with DC volts, are general practice, not from a source. !#}
In factories, heating plants and water works, a sensor often sends its reading down a pair of wires as a current: 4 mA for
the bottom of its range, 20 mA for the top. The multimeter can turn that current back into what it stands for: a
percentage, or a value in units you choose, such as °C or bar.

::: {.callout .jargon}
A **transmitter** is a sensor with the electronics that make this current. The **loop** is the circuit it flows round: a
supply, the transmitter and the **controller** that reads it. The current is the same everywhere in the loop, so a long cable
does not change the reading, as long as the supply has enough voltage for everything in the loop. The **span** is the range
of readings between 4 mA and 20 mA.
:::

**When you would use it.** Use it to check a transmitter, or the signal that reaches a controller.

**You need:** the {{ board.label }}, the test leads with clips, and a loop that carries current, which you open to put the
meter in it. The meter goes in series, and the rules of the current jacks apply, as in
{{ ref("dmm-functions/current", "Current") }}. We have not tried it on a loop.

::: {.callout .safety}
**Opening a loop stops its signal**, until you have closed it again. The controller may then sound an alarm, stop a pump or a
burner, or drive a valve to one of its ends. Open only a loop that is yours to open. First have whoever runs the plant warn
those who watch the alarms, and stop what the loop controls or take it over by hand, until the loop is closed and checked
({{ ref("dmm-functions/current-loop", "Close the loop again") }}). If you do not know what supplies the loop, and that the
supply is separated from mains, do not connect.
:::

### How to measure

**If the supply cannot be switched off**, or feeds other loops too, leave the loop closed. With the red lead in the **V** jack,
measure DC volts ({{ ref("dmm-functions/dc-voltage", "DC voltage") }}) between the two terminals where the current enters and
leaves the controller, and divide by the resistance of that input, which its data sheet gives. With 250 Ω, 1 V is 4 mA and
5 V is 20 mA.

Otherwise:

1. Read the value that the controller shows now, and write it down.
2. If a USB cable is plugged into the instrument, unplug it: the USB port is not isolated from the inputs
   ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}). Plug the black lead into **COM** and the red lead into
   the **mA** jack.
3. Press {{ key("F3") }} for the current group. Then press {{ key("F4") }} until the top left reads 4-20 mA; it comes after
   mA DC and mA AC. The loop is offered while the row F4 4-20 mA is on, as it is on a new installation
   ({{ ref("dmm-tools/function-keys", "What F2 and F4 offer") }}). Check that the hint beside it reads {{ says("COM+mA") }}.
4. Check the span and the unit in {{ ref("dmm-functions/current-loop-settings", "The settings of the 4-20 mA loop") }}.
5. Switch off the loop's supply: a box of its own, or a part of the controller or the transmitter. Then take one
   wire of the loop out of its terminal, and note which terminal that was.
6. Clip the red lead to the side of the gap that leads to the supply's plus, and the black lead to the other side.
7. Switch the supply on, wait until the number has settled, and read it. If it has a minus sign, the leads are the wrong way
   round: switch the supply off, exchange the clips, and switch it on again.
8. Look at the controller: the same current flows through it, so it should show the same value. If it does not, compare its
   span with the one set in the meter.

### Close the loop again

1. Switch off the loop's supply, and only then take both leads off.
2. Put the wire back into its terminal and tighten it. Pull at it lightly: it must not move.
3. Switch the supply on. The controller must show about the value it had before, and no new alarm. If it does not, look at
   that terminal first.
4. Only then tell whoever runs the plant that the signal is back and that the loop can take over again.
5. Move the red lead back to the **V** jack, as in {{ ref("dmm-functions/current", "Return the red lead to V") }}.

### The screen

{{ shot("dmm-current-loop", "The 4-20 mA loop at 12.000 mA: 12.000 mA in the large digits and 50.0% below, with the 4-20 mA sign on the function row.") }}

The firmware's own screen test drew these pictures; MIN, MAX and AVG in them do not belong to the reading shown.

The setting **Large digits** can put the scaled value in the large digits instead of the current, for example 122.0 °F with
the 32 to 212 °F preset. REL shows the difference in current, and hides the mapped value until you leave REL.

{{ shot("dmm-current-loop-scaled", "The same loop with Large digits set to Scaled: 122.0 °F in the large digits, and 12.000 mA with 50.0% below.") }}

The screen shows a tag when the current is outside the normal span:

| Tag | Default 4–20 mA span | With NAMUR NE43 on |
| --- | --- | --- |
| {{ says("OPEN") }} | The current is below 1 mA | The same |
| {{ says("LOW") }} | From 1 mA up to, but not including, 4 mA | Above 3.6 mA and below 4 mA |
| {{ says("HIGH") }} | Above 20 mA | Above 20 mA and below 21 mA |
| {{ says("FAULT LO") }} | Not shown | From 1 mA up to 3.6 mA |
| {{ says("FAULT HI") }} | Not shown | 21 mA and above |
| {{ says("OL") }} | The hardware overload | The same |

The tags describe the current, not what caused it. At {{ says("OPEN") }} the percentage and
the scaled value are not shown. On the linear scale, 3.5 mA gives −3.1 % and 21 mA gives 106.3 %.

{{ shot("dmm-current-loop-namur", "The loop reading 21.500 mA with NAMUR NE43 on: FAULT HI shows under the reading at 109.4%.") }}

### What can go wrong {.checks}

- **The reading is {{ says("OPEN") }} and no percentage shows.** Less than 1 mA flows. Look whether the red lead is in the **mA**
  jack and the loop's supply is on. Then switch the supply off and check the connections, and the fuse behind the jack
  ({{ ref("safety/current-jacks#fuse", "If a fuse has blown") }}).
- **The percentage is wrong.** Check the 4 mA value, the 20 mA value and the transfer in
  {{ ref("dmm-functions/current-loop-settings", "The settings of the 4-20 mA loop") }}: with Square root, a pressure at 25 % of its
  span reads 50 %.
- **Low currents are right, but the current stops short of 20 mA.** The transmitter may not get enough voltage. Every 100 Ω in the
  loop (cable, controller, meter) takes 2 V at 20 mA. What the supply has left after that must be at least the smallest
  voltage on the transmitter's data sheet.
