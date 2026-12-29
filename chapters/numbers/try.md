{#! sources: course/examples.yml (levels-vil, q-vih, uart-byte, meter-bit, program-half, program-period, ds-hc00, ds-atmega328p), worked by tools/course.py; this manual: the sections of this chapter !#}
{% set low = ex("levels-vil") %}{% set u = ex("uart-byte") %}{% set mb = ex("meter-bit") %}{% set ph = ex("program-half") %}
{% set pp = ex("program-period") %}{% set h = ex("ds-hc00") %}
Work these out first, then try the ones that need the instrument. The answers are in
{{ ref("answers/numbers", "Answers: Numbers") }}.

### Work it out

1. By its sheet, the small computer board's processor reads a pin as low at {{ low.share }} of its supply or less.
   At a supply of {{ low.supply }}, what voltage is that? ({{ ref("numbers/levels", "High and low") }})
2. The first byte the serial sketch sends is the letter {{ u.char }}, {{ u.dec }} in decimal. Write it in binary and in
   hexadecimal. ({{ ref("numbers/binary", "Counting with two digits") }})
3. A NAND gate's output is low for one row of its inputs only. Which row?
   ({{ ref("numbers/logic", "Deciding with two levels") }})
4. The meter chip's link runs at {{ mb.rate }} bits a second. How long is one bit, and how long is one byte with its
   start bit and its stop bit? ({{ ref("numbers/buses", "Bits one after another, or side by side") }})
5. A program waits {{ ph.dec }} microseconds. Write the number as the two bytes of a sixteen-bit number, in
   hexadecimal. ({{ ref("numbers/program", "A program is numbers too") }})

### Try it

6. Load the sketch levels, and power the board as that section says. Touch the meter's black lead to GND and then its red lead to
   pin D7, and read it while it is held high, then while it is held low. Is each
   reading on the right side of the processor's limits? ({{ ref("numbers/levels", "High and low") }})
7. Load the sketch program_loop and unplug the board from the computer. Put the probe on, then connect the power bank, and
   read the period on channel 1. Unplug the bank and take the probe off. Change HALF_US to {{ pp.to_us }}, load the sketch
   again, and go on in the same order: unplug the board, probe on, bank last. Read the period again. By how much did it move? ({{ ref("numbers/program", "A program is numbers too") }})
