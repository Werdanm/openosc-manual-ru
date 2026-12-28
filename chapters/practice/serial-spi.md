{#! sources: circuits/circuits.yml (serial-spi); tools/circuits.py (serial_spi_facts, read from circuits/sketches/serial_spi); course/examples.yml and course/datasheets.yml (the pin labels of the Arduino Uno R3 and Nano sheets, page 10); book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; this manual: practice/building, practice/serial, practice/serial-i2c, practice/sketches, bench/safe, scope-decode/i2c-spi, scope-trigger/advanced, scope-trigger/modes, scope-trigger/pretrigger, panel/scope/decoder/decoder-pause, safety/usb-not-isolated; src:src/decode/protocols/spi.cpp and src/decode/table_text.cpp (the rows of swapped lines, worked out by running these decoders on a computed signal, not seen on a board) !#}
{% set s = circuits["serial-spi"].facts %}
{% set b = ex("ds-uno-r3") %}
{% set n = ex("ds-nano") %}
A small computer board can also talk SPI: a clock wire and data wires, with a short message sent as bytes. This section
builds and decodes that bus. The serial line and the I2C bus have their own sections: {{ ref("practice/serial", "A serial line from a small computer board") }} and
{{ ref("practice/serial-i2c", "The I2C bus from a small computer board") }}.

**What it teaches.** Reading a clocked bus: the clock, the bytes, and the pauses between them.

### What you need

The board with its USB cable, a USB power bank, both probes, and a breadboard with jumper wires. No other parts go in. The Arduino software must be on
the computer first: see {{ ref("practice/sketches", "Before you start: what must be on the computer") }}. Load the serial_spi sketch as in
{{ ref("practice/serial", "Load the sketch, then leave the computer behind") }}, and keep to the rule for every bus,
{{ ref("practice/serial", "One bus at a time") }}.

::: {.callout .safety}
A short through the instrument and the computer can damage both, and it is dangerous. Run the instrument on its battery,
with its USB cable out, for every measurement here. See {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
:::

### The SPI bus

**What it is.** SPI has a clock wire and data wires. The sketch sends three bytes, pausing after each.

{{ circuit("serial-spi", "The board, powered from a USB power bank. Its output pin for data goes to channel 1 and its clock pin to channel 2. The ground clips go to the board's ground pin. The grey names are the rows of the breadboard.") }}

{{ bom("serial-spi") }}

**Build it.** The board stays unplugged from the computer and from the power bank until the last step.

1. Give three pins of the board a row each, as in {{ ref("practice/serial", "How a probe reaches a pin of the board") }}. The data pin gets the
   data row: it is {{ b.pin_mosi }} on an Uno and {{ n.pin_d11 }} on a Nano. The clock pin gets the clock row: it is {{ b.pin_sck }} on an Uno and
   {{ n.pin_d13 }} on a Nano. The drawing gives both names of each pin, and the Arduino sheets show them on page {{ b.pin_mosi_page }}. The GND pin gets the ground row.
2. Put the hook of the channel 1 probe on the wire in the data row, and the hook of the channel 2 probe on the wire in the clock row.
3. Put both ground clips on wires in the ground row.
4. Check the rows and the probes against the drawing. Then connect the USB power bank to the board with its cable.

**Measure it.** If the decoder's table is on the screen from earlier work, press {{ key("F4") }}: on the table that key switches the decoder off.
Then go through the list in {{ ref("practice/building", "Before each circuit") }}, and leave the decoder off until step 3: the scale and trigger keys
do not work on its table.

1. Set the trigger to channel 2, the clock, the pulse-width type, as in {{ ref("scope-trigger/advanced#idle-high-bus", "Pulse width") }},
   but with polarity {{ says("Negative") }}, because this clock idles low. On the {{ says("Timing") }} page, set time {{ says("More than") }} with the lower limit at
   {{ s.spi_idle_limit }}. The pause after each byte, {{ s.spi_pause }}, is shorter than that, and the pause between messages,
   {{ s.spi_rest }}, is longer, so the trigger fires on the first rising edge of the clock after the long pause: the first of the
   three bytes. Use the {{ says("Normal") }} mode.
2. Set the volts per division so that the clock swings fully on the screen, with the trigger level in the middle
   of its swing. Set the time per division to {{ s.spi_division }} and the pretrigger to {{ s.spi_pretrigger }}:
   {{ s.spi_history }} of idle clock comes before the trigger, longer than the limit, and the three bytes follow it. The
   clock runs at {{ s.spi_clock }}.
3. Set the decoder to SPI, with the clock on channel 2 and the data on channel 1, as in
   {{ ref("scope-decode/i2c-spi", "Worked example 2: an SPI display") }}.
4. Read the table. Each byte is one row, in hex: {{ s.spi_message }}. The rows come apart because the sketch
   pauses {{ s.spi_pause }} after each byte. Check: the three rows match that message, byte for byte. The three bytes are in the figure below.

{{ figure("spi-bytes", "Expected: the data and clock lines for the three bytes, with the pause between them marked. Drawn from the sketch's message and clock, not measured.") }}

**When it goes wrong.**

- **The three bytes merge into one row.** The Pause row, the {{ row_number("panel/scope/decoder/decoder-pause") }} row of the decoder's {{ says("Protocol settings") }} page (press {{ key("↓") }} until it
  shows), is set longer than the sketch's pause of
  {{ s.spi_pause }}. Set it back to its starting value, as in the worked example.
- **Rows with no bytes in them, and the status {{ says("CUT") }}.** The decoder most likely has the data and the clock the wrong way round. Change the {{ says("SCLK / data") }} row, on the same page.
- **The top line reads {{ says("WAIT") }} and nothing appears.** The board has no power (the power bank is not
  connected, or has switched itself off), or the trigger is not set as in step 1. To set it, press {{ key("F4") }} on the decoder's table first, which switches the
  decoder off, and afterwards go on from step 3.

**Read more.** {{ book("serial-spi") }}.
