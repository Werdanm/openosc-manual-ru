{#! sources: physics: a chip is a single slice of silicon in which transistors, resistors and small capacitors are formed, joined by thin wires to the leads of a frame and enclosed in a package (the general construction of an integrated circuit; no published figure is copied); datasheet:Texas Instruments, "NE555 and family" (NA555, NE555, SA555, SE555), SLFS022K, revised March 2026, p10 (the functional block diagram: the blocks it names are a resistor divider, trigger logic, threshold logic, a latch and an output drive stage; the simplified schematic: the divider's three resistors in a string from VCC to GND), p3 (the pin functions: TRIG, THRES and RESET are inputs; CONT is input and output; OUT and DISCH are outputs), p4 (absolute maximum ratings, their note, and the recommended supply), printed through ex("ds-ne555") from course/datasheets.yml; circuits/parts.yml (u-timer); dmm-functions/continuity-diode (the diode test); this manual: chips/pins (the lead numbers, the notch), practice/timer-astable (the chip at work) !#}
{% set n = ex("ds-ne555") %}
A chip is many small parts made in one piece of silicon, and the package is what a reader sees of it. Inside the package there is a die: a small square of silicon in which the transistors, the resistors and the small capacitors are formed. Fine bond wires join pads on the die to the leads of a frame, and the package encloses all of it.

{{ figure("chip-cutaway", "A chip's case drawn cut open: the die in the middle, the bond wires to the leads on both sides. Drawn, not to scale.") }}

### What a data sheet shows inside

A data sheet can show what is inside a chip as a block drawing. A block drawing has boxes and lines: each box is a group of parts that does one job, and each line is a signal that passes between boxes. A box is not a single part, and a line is not a wire on the die.

The NE555's block drawing, on page {{ n.block_page }} of its data sheet, names these groups: {{ n.block }}. The resistor divider sets the two voltages the timer compares against, and the latch holds the state of the output. The drawing shows the groups and how they connect. It does not show the transistors inside them, and it does not show the bond wires. Our figure above is drawn from that description, not from the maker's drawing.

### The pins of a chip

The pins of a chip tell a reader what the groups inside it do. On the NE555 the pin functions table, on page {{ n.pins_page }}, puts the inputs at the trigger, the threshold and the reset pins, and the outputs at the output and the discharge pin. The control pin it calls both. The pins, as its pin table gives them: {{ n.pins }}.

The data sheet gives the supply of the NE555 as {{ n.vcc_rec }} (page {{ n.vcc_rec_page }}), and its absolute maximum supply as {{ n.vcc_max }} (page {{ n.vcc_max_page }}). A supply above the recommended range is outside what the maker states for the chip. The absolute maximum is a limit never to pass: beyond it the chip may be damaged for good, and up to it the maker does not promise that the chip works as it should or lasts as long. The same page gives the absolute maximum for the input pins CONT, RESET, THRES and TRIG as {{ n.vi_max }} (VCC, pin 8). An input held above the supply is beyond that rating.

### Measure it

Nothing inside the chip can be reached with this instrument. The diode test can show only whether its small current finds a way between two of the leads, and what voltage that takes.

The test makes the lead under the red tip the more positive of the two, so the ratings above hold for it as well. We take one reading, with the red tip on VCC and the black tip on GND, the way round in which a supply is joined to the chip. The other way round VCC would stand below ground, and for that the sheet gives no figure.

We do not test an input. With the red tip on TRIG and the black one on VCC, the input would stand above the supply, which is beyond its rating. With the two tips changed over, nothing holds the GND lead. The sheet's simplified drawing (page {{ n.block_page }}) shows the resistor divider as a string of resistors from VCC to GND, so the chip's own ground could rise through it, and the input could stand below ground.

Some chips protect an input with a diode to the supply or to ground. Whether the NE555's inputs have one, its data sheet does not say, and our reading does not tell, because it touches no input.

You need the NE555 from the kit, a breadboard and the meter. Nothing else is on the breadboard, no battery and no wire, so what the test shows is inside the chip, between the two leads.

1. Push the NE555 in across the middle channel of the breadboard, with its notch at the end away from you. Lead 1 is then to the left of the notch and lead 8 to the right of it, as {{ ref("chips/pins", "How the leads of a chip are counted") }} shows.
2. Lift both leads. Plug the black lead into COM and the red lead into VΩHz. Press {{ key("F2") }} until the top left shows the diode symbol, as in {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}, and check the three things: the symbol, the unit, and the hint, which reads {{ says("COM+V") }}.
3. Touch the black lead to the row of lead 1 (GND) first, then the red lead to the row of lead 8 (VCC). Write the reading down. Lift both leads.
4. Check: a number means that the test current found a way through the chip between those two leads. {{ says("OL") }} means that it found none. The way may need more voltage than the test has, or a tip may not touch, as {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }} explains, so take an {{ says("OL") }} a second time.

What to expect: the sheet gives no figure for this test, and we have not measured it, so this section gives no number. A second NE555 from the same pack is the way to judge yours. Take the same reading on it. Two sound chips of one maker should read much alike, and a chip that reads close to 0 V where the other does not is likely to have a short inside. Two readings alike do not prove that a chip works. The circuit of {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }} shows that.

**Read more.** {{ book() }}.
