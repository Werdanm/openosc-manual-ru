{#! sources: datasheet:Texas Instruments, SNx4HC00 Quadruple 2-Input NAND Gates (SN74HC00, SN54HC00), SCLS181H, December 1982, revised August 2021: p3 (the pins), p4 (the recommended supplies, the input levels at 2 V, 4.5 V and 6 V, and the input rise and fall time), p9 (unused inputs; an input that crosses too slowly), p10 (the function table), read through course/datasheets.yml (ds-hc00); circuits/sketches/logic_inputs (compiled on a computer only, not run on a board); this manual: numbers/levels (the levels as numbers), chips/inputs-outputs, scope-decode/i2c-spi (the instrument's decoders), chips/pins (the notch and the count), scope-trigger/edge, scope-trigger/modes, scope-trigger/pretrigger, scope-first/probe, scope-measure/cursors, scope-controls/vertical, scope-controls/horizontal, scope-controls/roll, dmm-functions/dc-voltage, practice/sketches, parts/potentiometer, bench/breadboard; src:include/openosc/decode/protocols/i2c.hpp (START, repeated START and STOP are SDA edges while SCL is high; a bit is SDA at the rising SCL edge) and src:include/openosc/decode/protocols/spi.hpp (no chip-select wire: a word's start is known after a pause in the clock, or from a start set by hand); book citations are printed by book() from the manual's data !#}
{% set h = ex("ds-hc00") %}
{% set row = ex("logic-row") %}
{% set supply = ex("levels-vil") %}
{% set turn = ex("logic-turn") %}
A gate decides from its inputs, each high or low, by a rule. Three rules are named most often.
**AND**: the output is high only when every input is high. **OR**: the output is high when any input is high. **NOT**: the
output is the opposite of its one input. A **NAND** is an AND with its output turned over: low only when every input is high.

We build one of the four two-input NAND gates in a 74HC00, a chip new to the kit. Its maker's sheet gives its pins, its
function table and its levels ({{ h.document }}). We build no other gate: no AND, OR or NOT from this chip, and none from
loose parts.

{{ figure("nand-gate", "One gate of the 74HC00 with its symbol; the chip seen from above, its notch at the top and pin 1 to the left of the notch, with gate 1 and the power pins in blue; and the gate's table, which is the sheet's function table on page " ~ h.function_page ~ ".") }}

### The pins, and the levels at our supply

The sheet's pin table is {{ h.pins }} (page {{ h.pins_page }}). Gate 1 takes pins 1 and 2 and gives its output on pin 3. The
power is on pin 14 (VCC) and pin 7 (GND). The sheet recommends a supply of {{ h.vcc_rec }} (page {{ h.vcc_rec_page }}).

The sheet gives its input levels at {{ h.level_supplies }} only (page {{ h.level_supplies_page }}). It gives no row at 5 V, so we
work no 5 V figure. At 4.5 V the low input is {{ h.vil_4v5 }}, and the high input is {{ h.vih_4v5 }}. At 6 V the low input is
{{ h.vil_6v }}, and the high input is {{ h.vih_6v }} (page {{ h.vil_6v_page }}). Our supply, {{ supply.supply }}, lies between those two rows.

The sheet asks that no input be left open: {{ h.unused_inputs }} (page {{ h.unused_inputs_page }}). So we tie the unused ones to ground.

### Measure it

The sketch `logic_inputs` drives D6 (input A) and D7 (input B) through the four rows of the table, each held for
{{ row.time }}, and goes round again for as long as the board has power. It prints nothing. We have not loaded it onto a
board, so what follows is what the sheet leads us to expect, not what we saw.

{{ sketch("logic_inputs") }}

You need the board with its USB cable, a USB power bank, a 74HC00, a potentiometer, a breadboard, jumper wires, both oscilloscope probes, the meter, and a
computer for loading ({{ ref("bench/breadboard", "The breadboard") }}).

First the table, row by row.

1. Load `logic_inputs` as {{ ref("practice/sketches", "Load a sketch") }} says, with every probe off the board. Unplug the
   board from the computer. Do not plug in the power bank yet.
2. Turn the 74HC00 so that its notch is at the end away from you, as in the figure, and push it across the breadboard's centre
   gap. Pin 1 is now to the left of the notch. Count down the left side to pin 7, and then up the right side from pin 8 to pin 14
   ({{ ref("chips/pins", "How the leads of a chip are counted") }}).
3. Join the board's 5V pin to one long rail at the breadboard's edge, the **5 V rail**, and its GND pin to the other, the
   **ground rail**. Join pin 14 to the 5 V rail and pin 7 to the ground rail. Join the inputs of the other three gates (pins 4, 5, 9,
   10, 12 and 13) to the ground rail. Nothing goes on pins 6, 8 and 11, which are the outputs of those gates.
4. Join D6 to pin 1 and D7 to pin 2. Put channel 1's probe on pin 2, channel 2's probe on pin 3, the output, and both
   ground clips on the ground rail. Check every wire against these steps, and the chip's notch and pin numbers against the figure.
5. Plug the board into the power bank ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}). If the oscilloscope is
   showing, press {{ key("MODE") }} for the meter. The red lead is in **VΩHz**. Select DC volts, and check the three things in
   {{ ref("dmm-functions/dc-voltage", "DC voltage") }}. Touch the black lead to the ground rail, then the red lead to the 5 V rail. Write
   the reading down, and lift both leads.
6. Press {{ key("MODE") }} for the oscilloscope. Turn both channels on, with DC coupling, at 2 V per division, and move their zeros
   apart, so that one trace stands above the other ({{ ref("scope-controls/vertical", "Vertical") }}). Set the trigger to the edge type and
   Auto, and the time per division to {{ row.time }} ({{ ref("scope-controls/horizontal", "Horizontal") }}), so that one row of the
   table fills one division. The picture rolls ({{ ref("scope-controls/roll", "Slow signals and Roll mode") }}). Press
   {{ key("HOLD") }} when both traces fill the screen from edge to edge.
7. Switch the time cursors on ({{ ref("scope-measure/cursors", "Cursors") }}), and find the first whole row in
   which pin 3 is low: there channel 2's trace stays low for one division. Put line A in the middle of it. A time cursor marks one moment
   on both traces. Where line A crosses them, write H or L for pin 2 and for pin 3. Move line A to the right by one division, to the
   middle of the next row, and write that row too, until you have four.
8. Press {{ key("HOLD") }} again, and unplug the power bank. Move channel 1's probe from pin 2 to pin 1. Plug the power bank in again.
   What was drawn without power moves off the screen at the left. When the rows fill the screen from edge to edge, press {{ key("HOLD") }}.
   Write four rows for pin 1 and pin 3 as in step 7, again from the first whole row in which pin 3 is low.
9. Lay the two lists side by side. Both begin at the row in which pin 3 is low, and the sketch always goes round in the same order. So the
   lines beside each other belong to the same row, and you have pins 1, 2 and 3 for all four rows.

Then the level at which the gate decides. The potentiometer moves pin 2 from one end of the supply to the other. The sheet asks for
an input that rises or falls in {{ h.tt_4v5 }} (page {{ h.tt_4v5_page }}), at 4.5 V. An input that crosses more slowly {{ h.slow_input }}
(page {{ h.slow_input_page }}). A hand is always slower than the sheet asks, so this part goes against that advice for a short moment
at a time. For that reason the knob never rests between its ends: at each end pin 2 is a clear low or a clear high.

10. Press {{ key("HOLD") }} so that the oscilloscope runs, and unplug the power bank. Take out the two jumpers from D6 and D7. Join pin 1
   to the 5 V rail, so that input A is held high. Push the potentiometer into three free rows. Join its two outer legs to the 5 V rail and to the
   ground rail, and its middle leg to pin 2. Move channel 1's probe back to pin 2. Turn the knob to one of its ends. Check every wire
   against this step.
11. Plug the power bank in. Set the time per division to {{ turn.division }}. Set the trigger to channel 2, the falling edge, with the level
   at about half the voltage you wrote down in step 5 ({{ ref("scope-trigger/edge", "The edge trigger") }}), and the trigger point to the middle of the screen
   ({{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}). The mode is still Auto. If channel 1 stands at the supply's
   level, turn the knob to its other end in one movement, so that channel 1 stands at 0 V. Channel 2 is then high.
12. Set the trigger mode to Single ({{ ref("scope-trigger/modes", "Auto, Normal and Single") }}). When the top line reads
   {{ says("SGL WAIT") }}, wait one second more. Then turn the knob to its other end in one movement of about half a second ({{ turn.turn }}), without a
   stop on the way. The output falls, and the top line reads {{ says("SINGLE") }}. For another try, turn the knob back in one movement, press
   {{ key("HOLD") }}, and wait for {{ says("SGL WAIT") }} again.
13. Put time cursor A on the first falling edge of channel 2. The output may change more than once there; the first change is the one to
   read. Switch the voltage cursors on too, for channel 1, and put line a where line A crosses channel 1's trace. The voltage at line a is the
   level of pin 2 at which the output first changed. Write it down.
14. Set the trigger mode back to Auto. Unplug the power bank, and then take both probes and their ground clips off.

**Check.** Each row of your table matches the sheet's table: the output is low only where both inputs are high.

The switching level of step 13 is an expectation, not a figure at our supply. The overlap of the sheet's two gaps, from the
6 V low input to the 4.5 V high input, is where a level may be read either way at both supplies, so we expect the switching
level there. The sheet guarantees each gap only at its own supply, so a level a little outside the overlap is not a fault of
the chip. If it lies far outside, look first at the two flat ends of channel 1's trace in the picture of step 13: one stands at 0 V, and the
other should stand at the voltage of step 5. If it does not, compare the probe's switch with the channel's probe ratio
({{ ref("scope-first/probe", "The probe") }}). Then leave the knob at one end, connect the power bank again and press {{ key("MODE") }} for the meter. Touch
the black lead to the ground rail and the red lead to the 5 V rail and then to pin 14, and compare the two with the reading of step 5.
If they differ, look at the power wiring; if they agree, look at the potentiometer, with the power bank unplugged.

### In the instrument

The instrument makes two decisions from levels, and a reader sees both on its screen. The trigger starts a capture when the
signal crosses a level you set, on the edge you choose ({{ ref("scope-trigger/edge", "The edge trigger") }}). The I2C decoder
decides from two lines: a start, a repeated start or a stop is a change of the data line while the clock is high, and each
bit is the data line at the clock's rising edge ({{ ref("scope-decode/i2c-spi", "Worked example 1: an I2C sensor") }}). The SPI
decoder reads one data line, and without a chip-select wire it finds a word's start after a pause in the clock, or from a
start the reader sets by hand.

**Read more.** {{ book() }}.
