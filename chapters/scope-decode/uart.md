{#! sources: wiki:Protocol-Decoders; wiki:USB-and-Remote-Mode; release:v0.23.6; release:v0.23.20; src:src/application/instruments/decoder_keys.cpp; src:include/openosc/decode/protocols/uart.hpp; src:src/decode/protocols/uart.cpp; locales/en.json (msg_detect_baud_*); src:src/decode/result.cpp; src:src/ui/components/decode_strip.cpp; src:include/openosc/decode/protocols/uart.hpp; src:src/decode/protocols/uart.cpp; src:src/decode/job.cpp; src:src/application/instruments/editor_keys.cpp; src:include/openosc/decode/settings.hpp; src:src/ui/editors/decoder_properties.cpp; src:src/application/instruments/decoder_keys.cpp; src:src/decode/table_text.cpp; locales/en.json !#}
**Serial**, or **UART**, sends data down one wire, one bit after another, with no clock wire. Both
ends must agree on the speed. It is what an Arduino's serial monitor uses. Decode it to see whether your
board is sending anything, and what.

::: {.callout .jargon}
**Baud** is the speed of a serial line in symbols per second. On a line with two levels, one symbol is one bit, so the
speed is in bits per second. The usual values include 9600 and 115200. At 115200 baud a byte with a start bit, eight data
bits and a stop bit takes 10 bits, so the line carries at most 11,520 bytes a second, and fewer once the idle gaps
between bytes are counted.
:::

### Wiring

1. Read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. If you do not know which point is the circuit's common, or do not know that it is separated from mains, do not connect. Unplugging the USB cable, running on battery or using a USB isolator does not tell you that.
2. Clip the probe's ground clip to the board's ground.
3. Touch the probe tip to the sending pin (TX) of the board.
4. Switch on. Get a steady, readable picture, with a time per division that shows a few characters. See
   {{ ref("scope-first/auto-setup", "Auto Setup") }}.

### Set up the decoder

1. Open the decoder ({{ ref("scope-decode/what-decoding", "Open the decoder") }}), choose {{ says("Protocol") }} and pick
   {{ says("UART (TTL)") }}.
2. Open {{ menu("Analyze", "Protocol decoder", "Protocol settings") }} and set {{ says("RX line") }} to the channel your probe is on.
3. Set the speed, on the same page. The starting values are 115200 baud, 8 data bits, no parity, 1 stop bit, least
   significant bit first and idle level high. Change the ones that differ for your device. {{ says("Data format") }} is
   {{ says("Hex") }} at the start; {{ says("ASCII") }} shows the letters.

   ::: {.callout .tip}
   {{ says("Baud") }} is the second row of the page. Press {{ key("MENU") }} on it: {{ key("↑") }} and {{ key("↓") }} step
   through the standard rates, {{ key("←") }} and {{ key("→") }} make fine changes.
   :::

4. Press {{ key("F4") }} until the table shows. It goes back to the panel, to {{ says("ANALYZE") }}, then to the table. Go no
   further, because on the table {{ key("F4") }} switches the decoder off.

{{ shot("decode-uart-settings", "The first page of the UART settings. The other rows are below.") }}

### Let it find the speed

1. Press {{ key("HOLD") }} to stop on a picture that contains some data.
2. On the table or split view, press {{ key("F1") }} to open the decoder panel. Do not press
   {{ key("F4") }} here: on this screen it switches the decoder off. Choose {{ says("Protocol settings") }} and press
   {{ key("MENU") }}; {{ says("Detect baud") }} is the third row, after {{ says("Baud") }}. Press {{ key("MENU") }} on it. It is offered for
   UART, RS-232, RS-485 and CRSF only.
3. It says {{ says("measuring") }} with a percentage, then offers a rate with a question mark and
   {{ says("MENU") }}.
4. Press {{ key("MENU") }} again to accept it. Nothing is changed until you do. If it cannot be sure,
   it says {{ says("no sure rate") }}.
5. Press {{ key("F4") }} until the table shows, and no further.

If Detect baud cannot give a rate, or cannot start, the screen says why. The first line of the message names the problem:

| The screen says | What to do |
|---|---|
| {{ says("Detect baud: decoder busy") }} | Wait until the decoder finishes, then press {{ key("MENU") }} again. |
| {{ says("Detect baud needs a held record") }} | Capture a few characters, press {{ key("HOLD") }}, then {{ key("MENU") }}. |
| {{ says("Detect baud cannot measure") }}, then one reason: {{ says("A source channel is off or not recorded") }}; {{ says("Source AC coupled: set DC on CH1 and CH2") }}; {{ says("Source not calibrated: no threshold") }}; {{ says("Lines in V and A: set one Type on CH1 and CH2") }} (RS-485 on two lines); or {{ says("Threshold outside the source's range") }} | Fix that reason, then try again. |
| {{ says("Detect baud: check the source and scale") }} | Check the source channel and its scale, then try again. |
| {{ says("No baud rate: too few clean edges") }} | Capture more characters, or check the threshold. |
| {{ says("No baud rate: bits too short to sample") }} | The held record has too few samples for each bit. Capture again, as below the table. |
| {{ says("No baud rate decodes cleanly") }} | Check the data bits, the parity and the stop bits, or capture more characters. |
| {{ says("Two baud rates fit this record") }} | Capture other characters, or set Baud by hand. |

To capture again with more samples for each bit:

1. Press {{ key("F4") }} until the table or the waveform shows, and no further. The scale keys do not work on the table: if you
   are there, press {{ key("F2") }}, set {{ says("View") }} to {{ says("Wave + annotations") }}, and press {{ key("F4") }}
   until the waveform shows.
2. Press {{ key("HOLD") }} so that the instrument runs again.
3. Choose a faster time per division ({{ ref("scope-controls/horizontal", "Time per division") }}) that still shows a few
   characters.
4. When fresh characters are on the screen, press {{ key("HOLD") }}. Then open
   {{ menu("Analyze", "Protocol decoder", "Protocol settings") }} and press {{ key("MENU") }} on {{ says("Detect baud") }}.

### Read what was sent

The table puts characters that follow each other closely into one row, with the time of the first and
a status. A word sent in one go is one row, for example {{ says("48 65 6C 6C 6F") }}, which in ASCII
spells **Hello**. A character with an error gets a row of its own. A row too long for the table ends in
{{ says("~") }}.

With {{ says("Data format") }} on {{ says("ASCII") }} the table shows the characters; a byte that is not a printable character
shows as \\n, \\r, \\t, \\0 or \\x and two hex digits. To see every byte with its letter, select the row with {{ key("↑") }} or {{ key("↓") }} and press
{{ key("MENU") }}. The details start with the timing and the settings used. Press {{ key("↓") }} until
you reach the bytes at the end, eight to a line with their characters beside them.

The status column reads {{ says("ok") }} for a good byte. {{ says("PE") }} is a parity error,
{{ says("FE") }} a framing error and {{ says("BRK") }} a break: the line was held at the level opposite to idle for longer than
a character. With {{ says("Idle level") }} on {{ says("High") }} that is a long low; with {{ says("Low (inverted)") }} it is a
long high.

### See each byte on the wave

Set {{ says("View") }} to {{ says("Wave + annotations") }} to see the bytes on the waveform. Each character is
labelled in its own part of the wave, from its start to the end of its frame, so the idle gaps between characters
stay visible. A 9-bit value shows three hex digits. A character too narrow for a label is marked by a tick only.

### When it reads rubbish

- **Every byte is wrong.** That points to the speed or the format. Try {{ says("Detect baud") }}.
- **Everything is inverted.** Set {{ says("Idle level") }}, on {{ says("Protocol settings") }}, to {{ says("Low (inverted)") }}.
- **Nothing at all.** Look first whether the wave moves: the board may be sending nothing. If it moves, check
  {{ says("RX line") }}. The threshold, the voltage that separates low from high, starts
  at 1.65 V. If your signal never crosses it, press {{ key("F1") }}, open {{ says("Thresholds") }} and change
  {{ says("RX thr CH1") }} (for channel 1).

::: {.callout .try}
Make your board send the same word over and over, stop on it with {{ key("HOLD") }}, open the details
and scroll down to read the letters.
:::
