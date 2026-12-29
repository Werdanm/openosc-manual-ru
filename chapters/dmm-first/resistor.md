{#! sources: wiki:Multimeter; src:src/measurement/dmm/function.cpp; src:include/openosc/measurement/dmm/function.hpp; src:src/measurement/dmm/ranges.cpp; src:src/application/instruments/meter_keys.cpp; src:src/application/instruments/meter_hold.cpp; src:src/ui/screens/meter_screen.cpp; zoyi:resistance; zoyi:specifications (ZT-706S manual, PDF pp35-36); screenshots dmm-ohms, dmm-ohms-mega !#}
A resistor is a small part that makes it harder for electricity to pass. How hard it is, is its
**resistance**. Its unit is the **ohm**, written Ω, the Greek letter omega.

**You need:** the {{ board.label }}, the red and the black test lead, and a loose resistor from a kit or
a drawer, or a length of pencil lead, which conducts a little.

::: {.callout .safety}
{{ place("supply") }}A loose part has nothing to disconnect. For a part in a circuit, disconnect
every source the circuit uses: the generator's signal lead first, unclipped (switching the output off is not
enough), then the battery and the USB cable of a computer board. Go through
{{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}, and only then select resistance. See
{{ ref("bench/safe", "Stay safe while you build") }}. It is strictly prohibited to apply voltage in this range.
:::

1. Switch the instrument on. If the screen shows a grid with waveforms, press {{ key("MODE") }} once to
   get the multimeter.
2. Plug the black lead into the jack marked **COM** and the red lead into the jack marked **VΩHz** (the screen calls it **V**).
3. Press {{ key("F2") }} until a zigzag, the resistor symbol, shows at the top left.
4. Check three things before you touch the part: the resistor symbol at the top left, the hint {{ says("COM+V") }} beside
   it, and the unit (Ω, kΩ or MΩ) in the highlighted group at the bottom. While the tips touch nothing, the screen shows
   {{ says("OL") }}.
5. Lay the resistor on the bench. Touch both its ends at the same time, one probe on each. A resistor has no
   polarity, so either way round gives the same number.
6. Read the large number, with its unit at the top right. Then lift both probes.

{{ shot("dmm-ohms", "Resistance in kilohms. The reading here is 10.602 kΩ; yours will differ.") }}

### Kilo and mega

The unit changes as the number grows. The letter in front of the Ω is a **prefix**, which multiplies the unit:

- **k** means a thousand. 10.602 kΩ is 10 602 Ω.
- **M** means a million. The next picture shows about 2.8 MΩ, or 2 800 000 Ω.

{{ shot("dmm-ohms-mega", "Resistance in megohms: about 2.8 MΩ.") }}

### Why the part must be out of the circuit

The meter reads everything connected between its probes. On a board, the rest of the circuit is often a
second path beside the resistor: the number is then usually too low, and nothing on the screen tells you so. So disconnect
the supply, check the part's two ends as below, and lift one end out or take the part out.

### Check that no voltage is left

{{ place("no-voltage") }}Disconnecting the supply is not proof. Another source may still be connected, and a capacitor, a part that stores
charge, can hold its voltage long afterwards. A meter can also show 0 V where there is a voltage: a held or relative
reading, a lead in the wrong jack or a broken lead is enough. So the check begins and ends on a battery. It is for
low-voltage circuits whose sources you know, not for mains wiring ({{ ref("safety/mains", "Mains electricity") }}). On another
meter, take the same steps with its own keys.

1. Keep both probes clear of everything. Plug the black lead into **COM** and the red lead into the jack marked **VΩHz**: in a
   current jack it would short the two points that you touch.
2. Press {{ key("MODE") }} until the multimeter shows, and look at the badge in the top left corner. If {{ says("HOLD") }},
   {{ says("WAIT") }} or {{ says("DELAY") }} stands in it, press {{ key("HOLD") }} once: {{ key("F1") }} is refused while a reading is held.
3. Press {{ key("F1") }} until the line under the badge shows {{ says("DC") }}, {{ says("COM+V") }} and the unit
   {{ says("V") }}, as in {{ ref("dmm-first/battery#check", "Measure a battery") }}. The badge must now read {{ says("LIVE") }}.
   If {{ says("REL") }} follows it, press {{ key("REL") }} briefly. With {{ says("REC") }} there too, it takes two presses: the first
   one only ends the recording.
4. Touch the probes to a battery you know, an AA for example. The meter must show its voltage.
5. Put one probe on each of the two points you are going to touch or measure between, and wait until the number settles.
   In a circuit, also read from each of them to the common point, its ground: two points at the same voltage show 0 V
   between them. Every reading must be close to 0 V.
   - A number that stays is a source still connected, or a large capacitor: take the probes off and find it.
   - A number that falls slowly is a capacitor emptying itself. Wait, or empty it through a resistor as in
     {{ ref("dmm-functions/capacitance#discharge", "Discharge a capacitor") }}, and read again.
6. Lift both probes, press {{ key("F1") }} until the line begins with {{ says("AC") }}, and read the same points again: DC volts
   shows an alternating voltage as nearly nothing. Skip this only where a battery was the only source. A fast signal can
   read too low even here, so a generator's lead must be off the circuit already.
7. Lift both probes, press {{ key("F1") }} until {{ says("DC") }} shows again, and touch the battery once more. The same figure as
   in step 4 means that the meter and its leads still work: the 0 V counts. Now select the function you came for.

### Keep your fingers off the tips

Hold each probe by its handle, with your fingers behind the protective collar. If your fingers touch both bare tips, your
body is a second path beside the part, and the meter reads the two together: too low. A body path of 1 MΩ
beside a 1 MΩ resistor gives 0.5 MΩ; beside a 1 kΩ resistor it changes almost nothing.

### What can go wrong

**{{ says("OL") }} and the red {{ says("OVERLOAD") }} badge stay while the probes are on the part.** A tip does not touch
the metal, a lead is not fully pushed into its jack, the part is broken inside, or its resistance is above the meter's
highest range.

::: {.callout .try}
Draw a short, thick line with a soft pencil on paper and touch the probes to its two ends.
Then measure a longer line of the same thickness: it reads higher.
:::

See also {{ ref("dmm-functions/resistance", "Resistance") }} and
{{ ref("dmm-first/which-jack", "Which jack, which function") }}.
