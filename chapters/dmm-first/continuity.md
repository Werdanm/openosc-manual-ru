{#! sources: wiki:Multimeter; src:src/measurement/dmm/function.cpp; src:src/ui/components/function_symbols.cpp; zoyi:continuity; screenshots dmm-continuity, dmm-continuity-open !#}
A wire, a cable or a fuse is either connected from one end to the other, or it is broken somewhere in the
middle. **Continuity** is the quick test for that. The meter sends a very small test signal through the part,
and a beeper sounds when the resistance between the two ends is below the meter's threshold. You do not need to
read a number at all, so you can keep your eyes on the cable.

**You need:** the {{ board.label }}, the red and the black test lead, and the cable, wire or fuse you want
to check. To check the meter first: a short wire that you know is good, and a loose resistor of about 10 kΩ.

::: {.callout .safety}
Only test continuity on a part that is **not powered**. A loose cable, unplugged at both ends, has no source. For a part in
a circuit, before you select continuity, disconnect every source the circuit uses: the generator's signal lead first, unclipped
(switching the output off is not enough), then the battery and the USB cable of a computer board. Go through
{{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}, and only then select continuity. See
{{ ref("bench/safe", "Stay safe while you build") }}. It is strictly
prohibited to apply voltage in the continuity and diode modes.
:::

1. Switch the instrument on. If the screen shows a grid with waveforms, press {{ key("MODE") }} once to get
   the multimeter.
2. Plug the black lead into the jack marked **COM** and the red lead into the jack marked **VΩHz** (the screen calls it **V**).
3. Press {{ key("F2") }} until the symbol at the top left is a speaker. The hint beside it must read {{ says("COM+V") }}, and
   the highlighted group at the bottom of the screen shows the unit, {{ says("Ω") }}.
4. Check the meter on parts you know, before you test the cable:
   - hold the tips apart in the air: the screen shows {{ says("OL") }} and the beeper is silent;
   - touch the two tips together: it beeps;
   - touch the two ends of the good wire at the same time, one tip on each: it beeps;
   - lay the resistor on the bench and touch its two ends in the same way: it stays silent, although there is a path. To see
     that path, lift both tips, press {{ key("F2") }} until the zigzag resistor symbol shows, and touch both ends again: the
     meter reads about 10 kΩ. Lift both tips, press {{ key("F2") }} until the speaker shows again, and touch the tips together
     once more: it beeps.
5. Unplug the cable at both ends, so that nothing else joins its wires.
6. Touch the red probe to one end of a wire and the black probe to the other end of the same wire, both at the same time. In
   a cable with several wires, those two ends are two contacts, one in each plug. If you do not know which belong
   together, keep one probe on a contact of the first plug and touch the other probe to each contact of the second plug in turn: the one that beeps is joined to it.
7. Listen and look. If the resistance between the tips is below the threshold, the beeper sounds and the screen
   shows a small number in ohms. Above the threshold the meter stays silent. An open path shows {{ says("OL") }}, as the
   picture below does; that has not been checked on an instrument yet. Then test the next wire of the cable.

{{ shot("dmm-continuity", "Continuity mode with its speaker symbol at the top left. The reading shown is 12.298 Ω; yours will show a value for your cable.") }}

{{ shot("dmm-continuity-open", "Continuity mode showing OL and the red OVERLOAD badge: the resistance between the probes is more than the meter shows here. A broken wire does that, and so do tips that touch nothing.") }}

### What the beep means

{{ place("beep") }}The buzzer is a quick yes-or-no. A beep means the resistance between the two tips is below the meter's
threshold. It does not mean the cable is good, and it does not name a short. No number is given for the threshold.
The number on the screen shows the resistance between the tips, and it is useful only for comparing one path with
another.

### What open looks like on screen

When the path is broken, expect what the picture above shows: {{ says("OL") }} in place of the number, the
{{ says("OVERLOAD") }} badge at the top left, and no beep. That picture was made on a computer from an overload reading;
what the instrument shows for an open path has not been checked on one. Silence alone does not prove a break: a path with a resistance above the threshold also stays silent, like the resistor in step 4. For its value, use
the resistance function. Before you call the cable broken, check that both tips touch metal and test the good wire again.

::: {.callout .jargon}
**Open** means a break: no path for the current to follow. **Short** means a path with almost no resistance.
:::

To test a fuse, and to check the meter and its leads before you trust a silent result, see
{{ ref("dmm-first/continuity-tests", "Testing a fuse and the leads") }}.

### What can go wrong

- **The beep never sounds** on a cable that should read through: the leads are in the wrong jacks, the probe tips are not
  touching the metal inside the connector, or the two contacts belong to different wires. Check these before you blame the cable.
- **The beep sounds on a cable you think is broken:** the break may be hidden inside the insulation, with the
  two halves still touching: bend the cable while both probes stay on it, and listen for a gap. Or something still
  plugged in joins the two contacts: unplug both ends.
- **The number jumps about:** a probe is resting on a dirty or loose contact. Clean the contact or press the
  probe firmly on the metal.

For the difference between this and a resistance reading, see {{ ref("dmm-first/resistor", "Measure a resistor") }}.
For the diode test, which uses the same {{ key("F2") }} key, see {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}.
Every function and its jack is listed in {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
