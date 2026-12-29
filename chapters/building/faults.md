{#! sources: METHOD.md (the map's line "Building for real: ... what to do when a circuit does not work") and PLAN.md 9.4 and the owner's additions (the voltage across one part, measured while the circuit runs); physics: a series path across a supply (Kirchhoff's voltage law: the voltages across the parts add up to the supply; a larger resistance takes a larger share); where a series path is open, no current flows, so every sound part in it shows none and the open place shows the whole supply, while a part joined straight across the supply always shows all of it; a shorted part shows none while its partners share the supply; a meter lead in a current jack is a low resistance between the tips (safety/current-jacks); circuits: circuits/circuits.yml and tools/circuits.py (divider: the parts, divider_facts), course/examples.yml (fault-ok, fault-top, fault-bottom: the divider's voltages worked from the parts; bands-1m and bands-10k: the resistors' bands; tools/course.py divider_out); board:inside through tools/blocks.py (the meter chip block); this manual: electricity/resistance (the voltage across one part), electricity/short-open, practice/divider, dmm-first/battery, dmm-first/resistor, dmm-functions/dc-voltage, parts/resistor-codes, bench/safe, bench/breadboard, faults/order (the first team's chapter, for the instrument's own faults), inside/blocks !#}
{#! open: The measurement was never run on a breadboard of ours. Its numbers are worked from the parts' printed values, and the reader's meter loads the 1 MΩ part a little (the meter's input resistance for volts is not stated), so a reading across it may be a little lower than the worked figure. !#}
{% set ok = ex("fault-ok") %}
{% set top = ex("fault-top") %}
{% set bot = ex("fault-bottom") %}
{% set big = ex("bands-1m") %}
{% set small = ex("bands-10k") %}
A circuit that does not work has a part that is wrong, a joint that is bad, or a place that is not joined. Look first, then measure, in this order.

1. **Look.** A leg in the wrong row, a part turned round, a battery the wrong way round. The meter cannot see a leg in the wrong row, and looking costs nothing. If something is wrong, take every supply off first, as {{ ref("bench/safe", "Stay safe while you build") }} says, and then change it.
2. **The meter's own leads, before they touch the circuit.** Look at the jacks themselves: black in COM, red in VΩHz. A red lead left in the mA or the 10A jack after a current measurement turns the meter into a wire between its two tips, and step 3 would put that wire across the supply. The screen does not show it, because the hint names the jacks of the function you chose, not the one your lead is in. If the red lead is in a current jack, keep the tips off the circuit and move the lead to VΩHz. Then, with both leads lifted, select DC volts and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}.
3. **The supply, where the part takes it.** Touch the meter's tips to the circuit's own supply rows, the black one first, and not to the battery: a clip, a lead or a row can lose some of it on the way. A battery rarely reads its printed voltage ({{ ref("dmm-first/battery", "Measure a battery") }}), so every figure you expect scales with the reading you take here.
4. **The voltage across each part,** from one end of the path to the other, against what the circuit should give. The meter goes across one part at a time, with the circuit running ({{ ref("electricity/resistance", "Resistance and Ohm's law") }}). The parts' voltages add up to the supply, so a wrong one shows against the rest.

### What the readings say

Take the drawing beside you, and see first whether the part stands in a path with others, one after another, or alone across the supply. A part that is joined straight across the supply shows the whole supply, and that is right: it says nothing about the part. The rest is for a path of parts one after another, with the supply of step 3 in order.

- **One part shows the whole supply, and the others none.** The first thing to suspect is that no current flows, and that this is where the path stops. The part is open, or one of its joints is ({{ ref("electricity/short-open", "A short circuit and an open circuit") }}). A part that blocks because it is turned round, or because nothing switches it on, shows the same. The others then show none because no current passes through them, not because they are bad.
  The same readings also fit the opposite fault: this part is sound, current flows, and every other part is shorted. In a path of two parts that takes only one short. The voltages cannot tell the two apart. Take every supply off, take the part that shows the whole supply out, and measure it alone: a sound resistor reads its value ({{ ref("dmm-functions/resistance", "Resistance") }}), and an open one does not.
- **Every part shows none.** The path is open at a place you have not measured across: a wire, a row, a leg that is not in. Put the black lead on the ground row, and touch the red lead to the path's rows one after another, from the plus side on. The rows before the open place read the supply, and those after it read none.
- **One part shows none, and two or more others share the supply.** Current flows, so this part is shorted, or something joins its legs.
- **A resistor shows more than its share.** It is larger than it should be, or its partner is smaller, or something beside its partner takes current too.

A tip that does not touch metal reads none as well. So when a reading is none, go back to the supply rows and see that the meter still reads the supply.

### One divider, two readings

In {{ ref("practice/divider", "A voltage divider") }} two equal resistors share the supply, so each has half: {{ ok.out_volts }} of {{ ok.volts }}. Put a {{ top.top_ohms }} resistor in the place of R1, and the supply shares in proportion to the resistances: R1 takes {{ top.top_volts }} and R2 only {{ top.out_volts }}.

{{ figure("faults-shares", "The supply of the divider shared between its two resistors: on the left both are 10 kΩ, and on the right R1 is the 1 MΩ one. Worked from the parts, not measured.") }}

The voltages say which part is large: the one with more than its share. They cannot say whether a part with less than its share is small, or its partner large. The marking decides that.

### Measure it

You need the divider of {{ ref("practice/divider", "A voltage divider") }}, built as it says, the meter, and a {{ top.top_ohms }} resistor from the pack. Take the battery off before anyone touches a part ({{ ref("bench/safe", "Stay safe while you build") }}).

1. Have someone who tells you nothing swap R1 or R2 for the {{ top.top_ohms }} resistor, with the battery off. If you are alone, choose R1 or R2 yourself, swap it, and before you measure write down what each of the two should read. Connect the battery last.
2. Look at the board, as above, before the meter.
3. See that the red lead is in VΩHz, as in step 2 above. With both leads lifted, select DC volts ({{ ref("dmm-functions/dc-voltage", "DC voltage") }}). Touch the black lead to the ground row, and then the red lead to the plus row. This is the supply on the circuit's own rows. Write it down.
4. Read the voltage across R1, with the black lead on the middle row and the red lead on the plus row. Then read it across R2, with the black lead on the ground row and the red lead on the middle row. Write both down.
5. Work out each part's share of your supply: half, for equal parts. The part with far more than its share is the large one.
6. Take the battery off, and read the bands of that part and of the other, as in {{ ref("parts/resistor-codes", "Reading a resistor's value") }}.

**Check.** The part you found by its voltage is the part that was changed. With the swap in R1, R1 shows {{ top.top_volts }} and R2 {{ top.out_volts }}. With it in R2, R2 shows {{ bot.out_volts }} and R1 {{ bot.top_volts }}. These are the worked figures for a {{ ok.volts }} supply, so scale them by your reading. A meter takes a little current from a large resistor, so the reading across the {{ top.top_ohms }} part may be a little lower. Its bands read {{ big.bands }}, the code of {{ big.ohms }}, and the other part's read {{ small.bands }}, the code of {{ small.ohms }}.

### In the instrument

{% if board.inside is defined %}A reading across a part is made by the **meter chip**, one of the blocks in {{ ref("inside/blocks", "How the parts work together") }}. When it is the instrument that does not work, see {{ ref("faults/order", "Two instruments, and the order of work") }}.{% else %}We have not examined the board of the ZT-703S. When it is the instrument that does not work, see {{ ref("troubleshooting/symptoms", "Symptoms and fixes") }}.{% endif +%}

**Read more.** {{ book() }}.
