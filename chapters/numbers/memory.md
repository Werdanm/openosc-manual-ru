{#! sources: datasheet:Texas Instruments, NE555 and family, SLFS022K, revised March 2026 (the pin functions, page 3; the functional block diagram, page 10), read through course/datasheets.yml (ds-ne555: pins, reset_low, trig_low, thres_high); the block drawing ne555-block (tools/figures.py, from the sheet's block diagram, page 10); this manual: practice/timer-oneshot (the chip's build), practice/timer-astable (the control capacitor), practice/bounce (what a push button does), parts/switch (the pairs of a four-pin button, from Omron, B3F Tactile Switch, Cat. No. A070-E1-08, page 4, and the test of the reader's own), chips/inputs-outputs (what a pin does), numbers/levels (the input limits), dmm-functions/dc-voltage, scope-controls/horizontal, scope-controls/roll, chips/pins (the notch and the count), bench/supply, inside/blocks (the block diagram); book citations are printed by book() from the manual's data !#}
{% set n = ex("ds-ne555") %}
A bit is one of two states. A latch is a circuit that holds one: set it, and it stays set; reset it, and it stays reset.
It changes only when an input tells it to. Memory is many such bits, and some memory keeps its bits with the power off.

The NE555 has a latch inside it. Its inputs act on that latch, and the sheet gives what each one does to the output
and to the discharge pin, in its pin functions table:

- The trigger, pin 2, when it is pulled low: {{ n.trig_low }} ({{ n.trig_low_condition }}, page {{ n.trig_low_page }}).
- The reset, pin 4, when it is pulled low: {{ n.reset_low }} ({{ n.reset_low_condition }}, page {{ n.reset_low_page }}).
- The threshold, pin 6, when it is above the voltage on the control pin: {{ n.thres_high }} ({{ n.thres_high_condition }},
  page {{ n.thres_high_page }}).

The sheet's block diagram, drawn by us from it, shows the same thing: two comparators, one for the trigger and one for the
threshold, and a latch that the reset can clear.

{{ figure("ne555-block", "Our block drawing of the NE555 from the sheet's block diagram: the trigger comparator sets the latch, the threshold comparator and the reset clear it, and the latch drives the output and the discharge pin.") }}

### The 555 as a set-reset latch

The trigger sets the latch and the reset clears it. To use only those two, we tie the threshold pin to ground, so the
threshold comparator never sees a voltage above its level, and the only inputs that act are the two we press. A resistor
from each of those pins to the supply holds it high while its button is up. Pressing the button pulls the pin low.

The latch keeps its state between presses, so the output stays where the last button put it. The sheet says the reset can
override the trigger (page 10).

### Measure it

You need the NE555, a breadboard, jumper wires, a 9 V battery, two push buttons, two resistors of the value R1 has in
{{ ref("practice/timer-oneshot", "One pulse from a push button") }}, a capacitor of the value C2 has on the control pin in
{{ ref("practice/timer-astable", "A 555 timer that runs by itself") }}, the meter and the probe. We do not use the timing parts
of the one-shot, or its LED. The steps say what the sheet leads us to expect.

Build with the battery open. The two long rails at the breadboard's edge are the **+9 V rail**, for the battery's red wire, and
the **ground rail**, for its black wire. A rail has holes enough for the many joints to ground.

Test both buttons first, while the breadboard is still empty, as "Measure it" in {{ ref("parts/switch", "Switches and push buttons") }}
says. In Omron's sheet for its own buttons of this size, the two pins that face each other across the gap are joined inside, and two pins at
opposite corners are joined only while the button is pressed, whichever way it is turned.

1. Turn the NE555 so that its notch is at the end away from you, and push it across the centre gap. Pin 1 is now to the left of
   the notch, pins 2 to 4 follow it down the left side, and pins 5 to 8 go up the right side
   ({{ ref("chips/pins", "How the leads of a chip are counted") }}). The sheet's pins are {{ n.pins }} (page {{ n.pins_page }}).
2. Join pin 8 to the +9 V rail and pin 1 to the ground rail.
3. The reset: a resistor from pin 4 to the +9 V rail. Then push one button across the centre gap, two pins on each side, in four rows
   that nothing else uses. Join one of its pins to pin 4 of the chip, and the pin at the opposite corner to the ground rail. Nothing goes in the
   rows of its other two pins.
4. The set: a resistor from pin 2 to the +9 V rail, and the other button in four rows of its own, joined in the same way: one pin to pin 2
   of the chip, and the pin at the opposite corner to the ground rail.
5. Join pin 6 to the ground rail. Put the capacitor between pin 5 and the ground rail. Nothing goes on pin 7.
6. Put channel 1's probe on pin 3, the output, and its ground clip on the ground rail.
7. Check every wire against these steps, and the chip's notch and pin numbers against step 1. See that the battery's red wire is
   in the +9 V rail and its black wire in the ground rail. Then connect the battery, last, as
   {{ ref("bench/supply", "Power for a circuit") }} says.
8. Read the supply first, with the meter. If the oscilloscope is showing, press {{ key("MODE") }}. With both leads lifted, select
   DC volts, and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Touch the black lead to the
   ground rail, then the red lead to the +9 V rail. If the reading is far below the battery's voltage, disconnect the battery at once and
   look for a wire in the wrong place.
9. Press the set button and let it go. Touch the black lead to the ground rail and the red lead to pin 3: the output reads high,
   with no button pressed. Lift both leads. Press the reset button and let it go, and read pin 3 again in the same way: it reads low.
   Lift both leads.
10. Press {{ key("MODE") }} for the oscilloscope. Set channel 1 to DC coupling, and choose the volts per division so that the
   battery's voltage fits on the screen (the zero can move down, as {{ ref("scope-controls/vertical", "Vertical") }} explains). Set the
   trigger to the edge type and Auto, and the time per division to one second, as
   {{ ref("scope-controls/horizontal", "Horizontal") }} shows. The picture rolls
   ({{ ref("scope-controls/roll", "Slow signals and Roll mode") }}).
11. Press the set button and hold it. The trace goes high. Let it go: the trace stays high.
12. Press the reset button and let it go. The trace goes low, and stays low.
13. Press both buttons at once. The trace is low. Let go of the set button first, then the reset button: the trace stays
   low through both. If you let go of the reset first, the set button is still pressed, and the trace goes high.
14. Repeat the set and the reset a few times, pressing the buttons slowly, and read the trace each time. Then disconnect the
   battery, and take the probe and its ground clip off.

A push button bounces, as {{ ref("practice/bounce", "A push button and its bounce") }} shows. This section does not measure
the bounce of these buttons.

**Check.** The output stays where the last button put it: after the set button it reads high and stays high once the button is
let go; after the reset button it reads low and stays low. Press both, let go of the set button first, then the reset button,
and the output stays low through both. The meter, in step 9, and channel 1, in steps 11 and 12, show the same two states. The
check is about the state. This section does not quote a level for the output.

### In the instrument

{% if board.inside is defined %}The block diagram in {{ ref("inside/blocks", "How the parts work together") }} names the external NOR flash, which keeps
its bits with the power off. The processor's working memory (RAM) loses its bits when the power goes.{% else %}We have not examined the board of the ZT-703S, so we do not say what its memory holds.{% endif +%}

**Read more.** {{ book() }}.
