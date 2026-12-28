{#! sources: datasheet:Microchip, ATmega48A/PA/88A/PA/168A/PA/328/328P Data Sheet Complete, DS40002061A, 2018, p322 (the input low and high levels, as shares of the supply), p323 (the output low and high levels, at 20 mA), read through course/datasheets.yml (ds-atmega328p); circuits/sketches/levels (compiled on a computer only, not run on a board); this manual: chips/inputs-outputs (what a pin does as an input and as an output), chips/datasheet (how a sheet's figures are read), scope-controls/vertical, scope-controls/horizontal, scope-controls/roll (what a slow time per division does), scope-measure/cursors, dmm-functions/dc-voltage, practice/sketches (loading a sketch), bench/kit, reference/specifications, between/to-number (how a voltage becomes a number); book citations are printed by book() from the manual's data !#}
{% set a = ex("ds-atmega328p") %}
{% set low = ex("levels-vil") %}
{% set high = ex("q-vih") %}
{% set hold = ex("levels-hold") %}
A digital pin is either high or low. Those two words stand for two bands of voltage. A part reads any voltage above one
limit as high, and any voltage below another limit as low. Between the two limits is no man's land: the part may read it
either way, so a design keeps its signals out of that gap. The limits belong to the part, and the sheet of the
ATmega328P, the processor on the Arduino board, gives them as shares of the supply ({{ a.document }}).

The chapter on chips already says what a pin does as an input and as an output ({{ ref("chips/inputs-outputs", "An input reads a level") }}).
Here the levels become numbers: the limits of the sheet at the supply we have, and a reading of the board's own pin against them.

### The two limits, and the gap

The sheet's limits are shares of the supply, and {{ ref("chips/inputs-outputs", "An input reads a level") }} gives them with their
conditions. On the board's supply of {{ low.supply }}, the low limit is {{ low.level }} and the high limit is {{ high.level }}.
Between those two, the chip may read either way.

The gap is what a digital design counts on: a signal that stays out of it is read the same way every time.

{{ figure("levels-bands", "The two limits and the gap on one scale, from zero to the supply. Below the low limit a pin reads low; above the high limit it reads high; between the two the chip may read either way.") }}

### The levels it gives out

The outputs have their own figures, given with their conditions in {{ ref("chips/inputs-outputs", "An output drives a level") }}.
The check below holds the readings against them.

### Measure it

The sketch `levels` holds D7 high for {{ hold.time }}, then low for as long, and so on for as long as the board has power.
It prints nothing. We compiled it on a computer; we have not loaded it onto a board, so what follows is what the sheet leads
us to expect, not what we saw.

{{ sketch("levels") }}

You need the board with its USB cable, a USB power bank, the test leads, the probe, and a computer for loading
({{ ref("bench/kit", "What to buy") }}).

1. Load `levels` as {{ ref("practice/sketches", "Load a sketch") }} says, with every probe off the board. Unplug the board
   from the computer. Leave the power bank off for now.
2. With the board still without power, put the probe's ground clip on GND and the probe on D7. Then plug the board into the
   power bank ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).
3. Read the supply first, with the meter. If the oscilloscope is showing, press {{ key("MODE") }}. The red lead is in
   **VΩHz**. Select DC volts, and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}, as in
   {{ ref("dmm-functions/dc-voltage", "DC voltage") }}. Touch the black lead to GND, then the red lead to the 5V pin. Write
   the reading down.
4. Keep the black lead on GND, and touch the red lead to D7. The reading changes every {{ hold.time }}. Wait for the high level and
   write it down, then wait for the low level and write that down. Lift the red lead, then the black one.
5. Press {{ key("MODE") }} for the oscilloscope. Turn channel 1 on, with DC coupling, at 2 V per division, as in
   {{ ref("scope-controls/vertical", "Vertical") }}, so that the high level fits on the screen. Set the trigger to the edge
   type and Auto, and the time per division to {{ hold.division }} ({{ ref("scope-controls/horizontal", "Horizontal") }}). The picture
   now rolls ({{ ref("scope-controls/roll", "Slow signals and Roll mode") }}), and it is wide enough for a whole hold of each level.
6. When a whole flat top and a whole flat bottom are on the screen, press {{ key("HOLD") }}. Switch the voltage cursors on for
   channel 1 ({{ ref("scope-measure/cursors", "Cursors") }}). Put line a on the flat top and line b on the flat bottom, and write
   down the voltage at each line.
7. Press {{ key("HOLD") }} again, so that the oscilloscope runs on. Unplug the power bank, and then take the probe and its ground
   clip off.

**Check.** The meter and the cursors were read in different holds, one after the other. The pin is driven to the same two levels
in every hold, so the two pairs of readings should agree. They agree only to within the cursor's step, which is far coarser than
the meter's last digit ({{ ref("between/to-number", "A voltage becomes a number") }} explains why), and the oscilloscope's own
accuracy ({{ ref("reference/specifications", "Specifications") }}). The sheet's low limit is at
most {{ low.share }} of the supply, and its high limit is at least {{ high.share }} of it. Multiply those by the supply you
wrote in step 3: the low hold should read below the first figure, and the high hold above the second, so the chip reads them as
low and as high. The sheet's output figures are a second check: the low is {{ a.vol }} ({{ a.vol_condition }}, page {{ a.vol_page }}),
and the high is {{ a.voh }} ({{ a.voh_condition }}, page {{ a.voh_page }}). This pin carries almost no current, so both readings
should sit well inside those figures. A reading on the wrong side of either figure is a fault to look for in the wiring first.

### In the instrument

{% if board.inside is defined %}The instrument's keys are read by its processor, and {{ ref("inside/blocks", "How the parts work together") }} names the links from the processor to each block. We have not taken the levels of the processor's pins from its maker's sheet, so we work none for the instrument here.{% else %}We have not examined the board of the ZT-703S, so we do not say where its levels are read.{% endif +%}

**Read more.** {{ book() }}.
