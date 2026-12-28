{#! sources: circuits/circuits.yml (serial-uart); tools/circuits.py (serial_uart_facts, read from circuits/sketches/serial_uart); book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; this manual: scope-decode/what-decoding, scope-decode/uart, scope-trigger/advanced, scope-trigger/modes, scope-trigger/pretrigger, scope-first/auto-setup, practice/building, bench/breadboard, practice/sketches, practice/serial-i2c, practice/serial-spi, safety/usb-not-isolated; src:src/application/instruments/decoder_keys.cpp (decoderScreen: the scope's keys do not work on the decoder's table) !#}
{% set u = circuits["serial-uart"].facts %}
A small computer board talks to other chips over three buses: serial, I2C and SPI. This section
builds and decodes the serial line, as in {{ ref("scope-decode/what-decoding", "What decoding does") }}. The other two buses have
their own sections: {{ ref("practice/serial-i2c", "The I2C bus from a small computer board") }} and
{{ ref("practice/serial-spi", "The SPI bus from a small computer board") }}.

**What it teaches.** Reading one serial line: its speed, its idle level, and keeping the instrument off the computer.

**One bus at a time.** Measure one bus, then disconnect the power bank and take its leads off.

### What you need

The board with its USB cable, a USB power bank, one probe, and a breadboard with jumper wires. The sketches are in this
manual: {{ ref("practice/sketches", "The sketches") }} prints each one. The Arduino software is not, and this manual cannot carry
it. Put it on the computer while you have a network: see
{{ ref("practice/sketches", "Before you start: what must be on the computer") }}.

::: {.callout .safety}
A short through the instrument and the computer can damage both, and it is dangerous. The instrument's USB port is
not isolated: read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} first. Run the instrument on its
battery, with its USB cable out, for every measurement here.
:::

### Load the sketch, then leave the computer behind

Each bus has its own sketch, named serial_uart, serial_i2c or serial_spi. See
{{ ref("practice/sketches", "The sketches") }} for how to load one. Load it from a computer, with no probe on the
board, then unplug the board from the computer. It runs from the USB power bank, which you connect last, when the
wiring and the probes are in place: see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.

### How a probe reaches a pin of the board

A probe's hook cannot grip a socket of an Uno, nor a pin of a Nano that stands in the breadboard. So every pin that a circuit uses
gets a row of its own on the breadboard, and the hook goes on a jumper wire that stands in that row. Do all of this with
the board unplugged from the computer and from the power bank.

1. Give the pin its row. On an **Uno**, push one end of a jumper wire into the pin's socket, and the other end into a row
   that nothing else uses. A **Nano** stands across the centre gap, as {{ ref("practice/building#board", "How to build a circuit") }}
   says, and each of its pins has a row already: the row it stands in.
2. Push one end of a second jumper wire into a free hole of the same row, so that its other end stands up free. The figure in
   {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows such a wire.
3. Put the probe's hook on the bare pin at that free end. A ground clip goes on in the same way, on a wire that stands in the
   ground row: the row of the pin marked GND.
4. Check that no hook, clip or free end touches another one.

The other circuits with this board come back to these steps. Each names the rows it needs.

### The serial line

**What it is.** A serial line sends one byte at a time down one wire, with no clock. Both ends must agree on
the speed. The sketch sends the word {{ u.uart_text }}, and two line-ending characters, once every
{{ u.uart_line }}.

{{ circuit("serial-uart", "An Arduino Uno or Nano powered from a USB power bank. Its TX pin goes to channel 1. The ground clip goes to the board's ground pin. The grey names are the rows of the breadboard.") }}

{{ bom("serial-uart") }}

**Build it.** The board stays unplugged from the computer and from the power bank until the last step.

1. Give two pins of the board their rows, as in {{ ref("practice/serial", "How a probe reaches a pin of the board") }}: the TX pin the
   TX row, and the GND pin a second row, the ground row. TX is also pin D1, and the board may print it TX1.
2. Put the channel 1 probe's hook on the wire in the TX row, and its ground clip on the wire in the ground row.
3. Check both rows against the drawing.
4. Connect the USB power bank to the board with its cable.

**Measure it.**

1. If the meter is on the screen, press {{ key("MODE") }} for the scope. If the decoder's table is on the screen from earlier work, press {{ key("F4") }}: on the table that key switches the decoder off.
   Then go through the list in {{ ref("practice/building", "Before each circuit") }}. Leave the decoder off until step 4, because the scale and trigger keys
   do not work on its table.
2. Set the trigger to channel 1, the pulse-width type, as in {{ ref("scope-trigger/advanced#idle-high-bus", "Pulse width") }}: polarity
   {{ says("Positive") }}, because the line idles high, and, on the {{ says("Timing") }} page, time {{ says("More than") }} with the lower limit at {{ u.uart_idle_limit }}. No high
   part inside a burst lasts that long (the longest is {{ u.uart_high }}), but the pause between bursts does, so the trigger fires on the first falling edge
   after the long idle: the start of the first byte. Use the {{ says("Normal") }} mode, as in
   {{ ref("scope-trigger/modes", "The trigger modes") }}.
3. Set the volts per division so that the whole swing fills the screen, with the trigger level in the
   middle. Set the time per division to {{ u.uart_division }}. Set the pretrigger to {{ u.uart_pretrigger }}, as in
   {{ ref("scope-trigger/pretrigger", "Move the trigger point") }}: that share of the picture is idle line before the trigger,
   longer than the limit. The rest is {{ u.uart_after }}, and the bytes of the word and its line endings, {{ u.uart_burst }} in all, fit in it. Do not rely on {{ ref("scope-first/auto-setup", "Auto Setup") }} for a burst this rare.
4. Set up the decoder as in {{ ref("scope-decode/uart", "Set up the decoder") }}: protocol
   {{ says("UART (TTL)") }}, line on channel 1, and baud {{ u.uart_baud }}, the speed the sketch sets. Read the table. The word {{ u.uart_text }} comes out as {{ u.uart_bytes }} in hex, and each line repeats
   once every {{ u.uart_line }}.
   Check: the decoded word is the word printed in this step.
5. {{ u.uart_baud }} is the rate the sketch asks for. Worked from the board's clock, which it divides by a whole number, the board sends at about
   {{ u.uart_real }} baud. We expect the word to read as in step 4 all the same: that is worked out, not seen, because nobody probed the pins when
   the sketch was tried ({{ ref("practice/sketches", "The sketches") }}). If the rows are nonsense, press {{ key("HOLD") }} on a picture with a burst in it, and choose
   {{ says("Detect baud") }} on the decoder's {{ says("Protocol settings") }} page, as in {{ ref("scope-decode/uart", "Let it find the speed") }}.
6. For the wave view, set {{ says("View") }} to {{ says("Wave + annotations") }}: {{ ref("scope-decode/uart", "See each byte on the wave") }}. In this
   view the scale and trigger keys work again. The wave of one burst is in the figure below.

{{ figure("serial-uart-wave", "Expected: the TX line on channel 1 for one burst of the sketch's word, each byte labelled; below it the first byte zoomed, its start bit, eight data bits and stop bit marked. Drawn from the sketch's message and the baud rate, not measured.") }}


**When it goes wrong.**

- **Nothing on channel 1.** The board has no power (the power bank is not connected, or has switched itself off),
  the sketch is not loaded, or the probe is on another row. Unplug the power bank before you move a wire or the probe.
- **The top line stays on {{ says("WAIT") }}.** If the board has power, the trigger is not set as in steps 2 and 3. A level above or below
  the whole swing never fires. If the decoder's table is on the screen, press {{ key("F4") }} to switch the decoder off, set the trigger, and go on from step 4.

::: {.callout .try}
Disconnect the power bank, and take the probe and its clip off. Change the word the sketch sends, load it
again, and build as above, the power bank last: the new letters appear in the table. At the settings of step 3 a word of up to {{ u.uart_letters }}
letters fits on the screen with its line endings. For a longer one, set a longer time per division, with {{ says("View") }} on
{{ says("Wave + annotations") }} as in step 6.
:::

**Read more.** {{ book("serial-uart") }}.
