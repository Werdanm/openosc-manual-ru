{#! sources: wiki:Multimeter; src:src/measurement/dmm/ranges.cpp; src:include/openosc/measurement/dmm/display_prefix.hpp; src:src/measurement/dmm/function.cpp; zoyi:capacitance; zoyi:specifications; board:manual.caution_dc; board:markings.v_jack; our own arithmetic (R times C, and the voltage squared over R) for the discharge; makers' data sheets of carbon film resistors (0.25 W: 250 V); published repair notes on microwave ovens (more than 2000 V left); common practice for the marks of polarised capacitors; screenshots dmm-capacitance, dmm-capacitance-pico, dmm-capacitance-micro, dmm-capacitance-milli !#}
**Capacitance** is how much electric charge a part stores for each volt across it. A capacitor is the part made
to hold charge and give it back. The multimeter shows it in farads. A farad is a very large unit, so most
capacitors read in picofarads (pF), nanofarads (nF) or microfarads (µF).

**You need:** the {{ board.label }}, the red and the black test lead, and a capacitor to test. A small ceramic or
film capacitor from a kit is the easiest first part.

::: {.callout .safety}
Before you test a capacitor, do the steps in {{ ref("bench/safe", "Stay safe while you build") }}: unclip the generator's
signal lead first, because switching its output off is not enough, and disconnect the circuit's power, the generator
included. Then discharge the capacitor, as below. Do not touch the terminals of a capacitor that may still hold charge.
:::

### When you would use it

Use capacitance to find the value of a capacitor whose marking you cannot read, to check one in a board
against the design, or to see whether an old electrolytic capacitor has lost much of its value.

### Discharge a capacitor

{{ place("discharge") }}To **discharge** a capacitor is to let the charge it holds leave it, through a resistor. A bare wire or a
screwdriver across the leads hardly limits the current: the spark can burn the metal and harm the capacitor.

1. Disconnect the supply, and unplug the instrument's USB cable. Read the voltage across the capacitor's two leads, as in
   {{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}. Below {{ board.manual.caution_dc }}, with or without a
   minus sign, go on with step 2.
2. Clip one clip lead (a wire with a clip at each end) to each end of a 1 kΩ resistor, then the free clips to the capacitor's two leads,
   either way round. Hold the clips by their covers, and leave the resistor alone: it can get hot.
3. Wait: about five seconds for 1000 µF, and ten times as long for ten times the capacitance. (Our own sum: five times the
   resistance times the capacitance leaves less than a hundredth of the voltage.) Then read the voltage again on the capacitor's own
   leads: it must be close to 0 V.
4. Take the clips off, wait a minute and read once more. A large capacitor can recover a little voltage by itself: if it does,
   clip the resistor on again.

**Above {{ board.manual.caution_dc }}**, the level at which the manufacturer warns of serious harm to the body, you need another resistor and
other wires. Such voltages wait in unplugged mains equipment and in camera flashes, not in the circuits of this manual. The power in the resistor at
the start is the voltage squared, divided by the resistance: by our own sum, 400 V on 1 kΩ is 160 W, and on 100 kΩ 1.6 W. So take 100 kΩ, for 3 W or
more, whose data sheet also allows more volts than you read: a common quarter-watt resistor ends at 250 V. (At a lower voltage the same
sum allows a smaller resistance.) Take clip leads marked for that voltage. Clip them to the resistor first, then to the capacitor, with one hand and the
other well away, and touch no metal: the resistor's ends now carry the voltage. After about a minute for 100 µF, read again as in step 1. Take the
resistor off only when you are ready to work, and read once more just before you touch anything.

A microwave oven's capacitor can hold more than 2000 V, and the V jack is marked {{ board.markings.v_jack }}: that takes a resistor and a
probe made for several thousand volts.

### How to measure

1. Switch the instrument on. If the screen shows a grid with waveforms, press {{ key("MODE") }} once to get the multimeter.
2. Plug the black lead into **COM** and the red lead into the jack for voltage and resistance. The screen shows
   {{ says("COM+V") }} at the top.
3. On DC volts, go through {{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }} on the capacitor's two leads. The
   reading must be live, not held or relative, and stay close to 0 V: if not, discharge the capacitor as above. Then lift both probes.
4. Press {{ key("F2") }} until three things are right: the top left shows the capacitor symbol, two short parallel plates;
   the unit is a farad unit (pF, nF or µF); and the hint at the top reads {{ says("COM+V") }}. (From voltage that is the fourth press,
   unless {{ ref("dmm-tools/function-keys", "What F2 and F4 offer") }} is set to start on another function.)
5. Touch the **black** probe to the capacitor's − lead and the **red** probe to its + lead, both at the same time. A ceramic or film
   capacitor has no polarity, so either way round works. A polarised one, such as an electrolytic, often marks only one of the two:
   see below.
6. Wait until the reading settles, then read the large number and its unit at the top right. Then lift both probes.

{{ shot("dmm-capacitance", "Capacitance in nanofarads: 9.999 nF with the capacitor symbol at the top left. The range label reads AUTO 9.999 nF.") }}

### Which lead is plus

- **A round can (aluminium electrolytic)** has a stripe with − signs down the side of its minus lead. On a new one the plus lead is also the
  longer. A can that is soldered flat on a board has a dark mark on its top, on the minus side.
- **A small moulded block (tantalum)** has a bar at its **plus** end, the opposite of a diode's stripe. A drop-shaped one has a + beside the
  plus lead.
- **No mark** is usual on ceramic and film capacitors, which have no polarity. In doubt, look up the number printed on the part: its
  data sheet draws the plus lead.

### Units

The meter chooses the range ({{ ref("dmm-tools/ranges", "Auto and manual range") }}) and the unit from the size of the value:
picofarads, nanofarads, then microfarads. Above one millifarad the reading stays in microfarads.

{{ shot("dmm-capacitance-pico", "A small capacitor: 38 pF, in picofarads, with the range label beside AUTO reading 9.999 nF.") }}

{{ shot("dmm-capacitance-micro", "A capacitor in microfarads: 8.077 µF, with the range label beside AUTO reading 9.999 µF.") }}

{{ shot("dmm-capacitance-milli", "A large capacitor: 2673 µF, in microfarads, while the range label beside AUTO reads 9.999 mF.") }}

With {{ menu("Settings", "Device", "Power", "Wake on measurement") }} on, a dimmed or dark display wakes when the probes make contact in this function.

### What can go wrong {.checks}

- **The reading settles slowly or keeps moving.** Wait longer, and keep the probes still. The manufacturer's manual
  asks you to read the value once it is steady.
- **{{ says("OL") }} on the screen.** The capacitor is larger than the range you are on. In AUTO the meter climbs by itself, and the largest range is 99.99 mF (manufacturer's manual, page 34). In MANUAL step up as in {{ ref("dmm-tools/ranges", "When the range is overloaded") }}. A capacitor that is shorted inside can
  read the same: discharge it and measure its resistance.
- **A reading that is too high, or wrong.** Another capacitor across the same two leads adds its capacitance, so the reading is too high. A leakage or semiconductor path can move the reading either way. With the circuit's supply still off, lift one lead of the capacitor, then measure again.

::: {.callout .try}
Measure two capacitors from a kit, a small one and a larger one if you have both. Write both values with their units.
Compare each reading with the value printed on the part, and note whether they agree.
:::

For the diode test, which comes before capacitance on the same key, see {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}.
The probe rule for every function is in {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
