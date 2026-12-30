{#! sources: DECISIONS.md R8, R9, R20, R22; zoyi:the ZT-706S manual, Operating Instructions, the signal generator's Notes (PDF p. 25; the ZT-703S manual, pp. 24-25, does not mention it); datasheet:Vishay TLHG540 (the reverse limit, printed in practice/led); this manual: practice/slow-rc (the reversed electrolytic), dmm-first/battery, dmm-functions/capacitance (the resistor and the wait for a capacitor whose circuit names none), settings/device/power/generator-reference, safety/battery, safety/usb-not-isolated, computer/usb-modes. Moved from practice/building (job 9). !#}
Every circuit in this manual is built and changed the same way. These rules come first, and every circuit refers back to the numbered steps below.

- Use only the 9 V battery, a USB power bank for the small computer board, or the instrument's own generator. No circuit here needs mains, and nothing from a wall socket
  belongs on a breadboard. See {{ ref("safety/battery", "Battery and charging") }}.
- The instrument's USB port is not isolated from its measurement inputs. Before you connect a computer, read
  {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} and {{ ref("computer/usb-modes", "USB modes") }}.
- Some parts have a side that matters. An electrolytic capacitor that is the wrong way round passes current, can get
  hot and can burst, and an LED the wrong way round at {{ ex("ohm-loop").volts }} can be damaged. So check each one's side against the drawing before the
  supply goes on. When a circuit does nothing, take the supply off first, and then look.

Where the generator's signal lead is on a circuit, it goes on last and comes off first: clip it on only after the
battery or the power bank is connected, and unclip it before either comes off. The manufacturer's manual for the ZT-706S says:
"Do not apply any external voltage to the signal generator output port." The ZT-703S's manual does not mention it.
With this order the output is never joined to the circuit while the battery or the power bank goes on or comes off.

Follow these steps before you take out or put in a part, move a
wire, a probe, a ground clip or a clip lead, or use continuity, resistance, diode or capacitance on a circuit that has been
powered. Only the two tips of the meter's leads, held in your hands to read a voltage, may touch a running circuit, the
black one first.

1. Disconnect every supply the drawing shows. First unclip the generator's signal lead from the circuit, and lay its hook
   where it touches nothing. Then disconnect the battery, the clip off the block or one cell out of its holder, and unplug
   the small computer board's USB cable from the power bank or the computer. Switching the generator's output off is not
   enough. While the output is off, the signal terminal can still carry the
   {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}, a square wave.
2. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. Take both meter leads off the circuit, clip leads
   too, and look at the red lead's jack. If it is in a current jack, move it to **VΩHz** now: in a current jack the meter is
   a short between the two points its leads touch. Then select DC volts and check it as in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. If a capacitor has neither leg on the ground row, take the
   probes, their ground clips and the generator's ground lead off too, so that the meter is alone on the circuit. Now hold
   the meter leads across each capacitor in the circuit, one lead on each of its two legs, the red one on the plus leg if
   it has one. Then hold them across the supply, if the drawing shows one: the ground row and the plus row or +9 V rail, or
   the small board's GND and 5V pins. Each reading must be close to 0 V.
3. If a reading is not close to 0 V, wait a minute and measure again. Where a circuit's own steps tell you to hold a
   resistor across a capacitor, do that, for the time they give, and measure again. If its steps name no resistor,
   {{ ref("dmm-functions/capacitance#discharge", "Discharge a capacitor") }} says which one to take and how long to wait. If
   it still does not read close to 0 V, change nothing: check that every supply is really off, and stop if you cannot find why.
4. Lift both meter leads, and take out a resistor that was there only to empty a capacitor. Only now change the part or
   the wire, or select continuity, resistance, diode or capacitance and take that reading, with every supply still off.
5. When you have finished, lift the meter leads, and put every part, wire, probe and clip back with the supplies still
   off. Check the circuit against the drawing. If a current sent you here, the meter is part of the circuit: go back to the
   step that clips its leads in, and go on from there. Otherwise connect the supplies as in steps 6 to 8 of
   {{ ref("practice/building", "Build it") }}: the battery or the power bank, and the generator's signal lead last. Then
   repeat the measurement: for a voltage, select its function again; for a trace, lift the meter leads and press
   {{ key("MODE") }} to go back to the scope.

**Read more.** {{ book() }}.
