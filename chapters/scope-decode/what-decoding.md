{#! sources: wiki:Protocol-Decoders; release:v0.23.6; release:v0.23.20; src:include/openosc/decode/settings.hpp; src:src/ui/editors/decoder_properties.cpp; src:src/ui/components/decode_strip.cpp; src:src/application/data_display.cpp; src:include/openosc/decode/protocols/uart.hpp; src:src/application/instruments/scope_keys.cpp; src:src/ui/editors/decoder_properties.cpp; src:src/application/instruments/decoder_keys.cpp; src:src/decode/table_text.cpp; src:include/openosc/decode/settings.hpp; locales/en.json; screenshots decode-panel, decode-table !#}
Chips talk to each other by switching a wire between high and low very fast. On the screen that is
a row of square wiggles. A **decoder** reads the wiggles and shows you the numbers being sent. Use
it when a gadget you are building does not respond and you want to see what is really on the wire.

The decoders in OpenOSC are new and still experimental.
{% if board.id == "zt706s" %}
How well OpenOSC is tested on this model: {{ board.status }}
{% endif %}

::: {.callout .jargon}
A **bus** is the wire, or set of wires, that carries the data, and its **protocol** is the set of
rules for what the wiggles mean. **Hexadecimal** (hex) is a way of writing a byte with two
characters, from 00 to FF; 41 in hex stands for the letter A in the common ASCII code.
:::

### Which bus is which

| You are likely to meet | The protocol to choose | Lines |
|---|---|---|
| An Arduino's serial port (TX, RX) | {{ says("UART (TTL)") }} | One |
| Many sensors and small displays, marked SDA and SCL | {{ says("I2C") }} | Two |
| Many displays, memory cards, marked SCLK and MOSI | {{ says("SPI") }} | Two |
| A radio-control receiver's SBUS output to a flight controller (Futaba S.BUS: 100 kBd, 8E2, the line idles low) | {{ says("SBUS") }} | One |
| The serial link from a Crossfire or ExpressLRS receiver to a flight controller (CRSF: 8N1, usually 420 kBd) | {{ says("CRSF") }} | One |
| The telemetry port of a drone's flight controller, or its telemetry radio (MAVLink v1 and v2, 8N1) | {{ says("MAVLink") }} | One |
| The throttle signal from a flight controller to a motor controller (DShot; the decoder finds the bit rate) | {{ says("DShot") }} | One |
| A battery pack, charger or power board that says SMBus | {{ ref("scope-decode/smbus", "SMBus") }} | Two |
| A newer sensor on I3C | {{ ref("scope-decode/i3c", "I3C") }} | Two |
| A processor's debug pins (SWD or cJTAG) | {{ ref("scope-decode/debug-ports", "SWD and cJTAG") }} | Two |
| A soil, water or weather sensor on SDI-12 | {{ ref("scope-decode/sdi-12", "SDI-12") }} | One |
| A radio time receiver (DCF77) | {{ ref("scope-decode/dcf77", "The DCF77 time signal") }} | One |
| Something else | {{ ref("scope-decode/others", "The other decoders") }} | |

**kBd** is a thousand baud, the speed of the line ({{ ref("scope-decode/uart", "Serial (UART)") }}). **8E2** describes one
character: 8 data bits, an even **parity** bit, by which the receiver can notice an error, and 2 **stop bits**, the pause
that ends the character. **8N1** is 8 data bits, no parity bit and 1 stop bit.

### Open the decoder

Before connecting anything to a computer-powered board, read
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.

1. Press {{ key("F4") }} to open {{ says("ANALYZE") }}. If {{ ref("scope-measure/cursors", "cursors") }} are on, {{ key("F4") }} selects the
   {{ says("Cursor") }} card instead; then press {{ key("MENU") }}.
2. Choose {{ says("Protocol decoder") }} and press {{ key("MENU") }}. The {{ says("DECODER") }} panel opens.
   If you open it often, set {{ ref("settings/keys-and-tips/scope-shortcuts/f1-hold", "F1 hold") }}, or the row of
   another F key, to {{ says("Decoder") }}: holding that key then opens the panel.
3. Choose {{ says("Protocol") }} and pick yours. {{ says("Off") }} switches the decoder off.
4. Set the other things if needed: {{ says("Protocol settings") }} holds the rows of your bus and {{ says("Thresholds") }} the
   levels, with {{ says("Hysteresis") }} and {{ says("Min pulse") }}, which you leave as they are unless noise gives false edges. {{ key("MENU") }} opens each; {{ key("F4") }} goes back one level. Press {{ key("F4") }} until the table shows, and no
   further: on the table {{ key("F4") }} switches the decoder off. If you chose {{ says("Wave + annotations") }} in the
   {{ says("View") }} row, there is no table: press {{ key("F4") }} until the waveform shows.

{{ shot("decode-panel", "The decoder panel before a protocol is chosen: the protocol, the view, when it updates, and the page of thresholds.") }}

The {{ says("View") }} row chooses what you see:

| View | Shows |
|---|---|
| {{ says("Decoder only") }} | A table of the decoded data. This is the starting choice |
| {{ says("Split") }} | The waveform above, the table below |
| {{ says("Wave + annotations") }} | The waveform, with each item's value written on its own part of it |

{{ shot("decode-table", "The split view with a serial line (UART), a made-up signal from the firmware's screen test: the waveform above, the decoded rows below, the arrow on the selected row. The three bursts on the waveform are the three rows, from left to right: 55, 0F and 41. In each, the line first goes low for one bit, then come the eight bits of the byte, the lowest first: 0F is four high, then four low.") }}

In the table, each row is one item: a run of characters, a transaction or a frame, depending on the
protocol. The first column is the time, then an identifier where the
protocol has one ({{ says("--") }} where it has none), the data in hex (serial data as letters if you choose), and a status. {{ says("ok") }}
means the decoder found no error in that item, in the part of the signal that was captured. It says nothing about
transactions outside the record.

### Keys on the table and split views

| Key | What it does |
|---|---|
| {{ key("↑") }} {{ key("↓") }} | Choose a row |
| {{ key("←") }} {{ key("→") }} | Page through the rows |
| {{ key("MENU") }} | Open the details of the row. {{ key("MENU") }} or {{ key("F4") }} goes back to the table. In the details {{ key("←") }} {{ key("→") }} go to the row before or after |
| {{ key("F1") }}, {{ key("F2") }} | Open the panel on {{ says("Protocol") }} or on {{ says("View") }} |
| {{ key("F3") }} | Jump to this item on the waveform (when stopped with {{ key("HOLD") }}) |
| {{ key("F4") }} | Leave the decoder, which switches it off (labelled {{ says("Off") }}) |
| {{ key("HOLD") }} | Stop and run, as usual |

The scale and trigger keys do not work on these two views. To change volts or time per division, switch
the view to {{ says("Wave + annotations") }} or leave the decoder first.

### How it reads, and when it cannot

The decoder reads the whole captured picture in one go, and each picture separately; the DCF77 minutes in Roll and the
{{ ref("scope-decode/others", "RS-485") }} table keep rows from earlier pictures. It needs enough samples for each bit: with fewer than five, rows are marked as doubtful. For a fast bus, use a
faster time per division.

| Status or message | What to do |
|---|---|
| {{ says("?") }} or {{ says("Fs?") }} | Timing is uncertain. Use a faster time per division |
| {{ says("?") }} on serial characters | Also marks characters read before the line had been idle for a whole character. A faster time per division does not change that |
| {{ says("CUT") }} | The item ran off the edge of the picture. Use a slower time per division or move the trigger |
| {{ says("PE") }}, {{ says("FE") }} | Parity or framing error: check the settings and the wiring |
| {{ says("No events in this record") }} | Nothing was decoded. Look at the waveform first: if it is flat, nothing was sent or the probe is not on the signal. If it moves, check the protocol, line and threshold |
| {{ says("Source not calibrated: no threshold") }} | The channel has no calibration |
| {{ says("A source channel is off or not recorded") }} | Switch that channel on |
| {{ says("Cut record: AUTO or longer time/div") }} | A message ran off the picture: use a longer time per division |

The {{ says("Save CSV") }} row is the last row of the decoder panel: press {{ key("↓") }} until it shows
(More ↓ at the foot of a page means more rows below). It writes the decoded rows to the drive, in the folder
`/openosc/DECODE`. Before you plug in the USB cable to copy the file, take every lead off the circuit:
{{ ref("safety/usb-not-isolated#before-cable", "What to do") }}.

### A channel set to Current

A channel whose {{ says("Type") }} is {{ says("Current") }}, as for
{{ ref("scope-measure/current-probe", "a current clamp") }}, is decoded in amperes. Its thresholds read in A.
The numbers stay when you change {{ says("Type") }}: 1.65 V becomes 1.65 A, so set each threshold again. In the row
{{ says("Hysteresis") }}, the fixed choice is {{ says("Manual (mA)") }}; with it chosen, the row {{ says("Hysteresis mA") }} below sets the
width. For RS-232 with the threshold at 0 A, the
automatic choice reads {{ says("Auto (10 %, min 3.0 A)") }}.

A protocol that reads two lines needs the same {{ says("Type") }} on both channels. Otherwise the status reads
{{ says("V/A MIXED") }} and the screen says {{ says("Lines in V and A: set one Type on CH1 and CH2") }}. Set both to
{{ says("Voltage") }} for ordinary probes. We have not decoded from a clamp.
