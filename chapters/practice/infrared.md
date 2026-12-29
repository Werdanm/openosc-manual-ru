{#! sources: circuits/circuits.yml (infrared); circuits/parts.yml (a-nano, u-irrx, c-100n); course/datasheets.yml (ds-tsop382: the leg order and the side it is counted from, from the drawings on pages 2 and 7 of the Vishay sheet, and page 6 on lamps and sunlight); tools/circuits.py (infrared_facts, draw_infrared); openosc/src/decode/protocols/ir.cpp and openosc/include/openosc/decode/protocols/ir.hpp and openosc/src/decode/table_text.cpp (what the ID and DATA columns hold for an NEC frame and for a repeat; NEC, RC-5 and RC-6 of mode 0 are decoded; other formats give fragment rows; docs/SCPI_DESKTOP.md (RC-6 at 20 kS/s); the frame periods of 108 and 110 ms are given there); safety/usb-not-isolated; this manual: practice/building, practice/serial, bench/safe, scope-decode/what-decoding, scope-decode/others, scope-trigger/modes, scope-trigger/advanced, scope-trigger/pretrigger, scope-controls/horizontal, scope-first/probe, scope-first/auto-setup, scope-measure/cursors, files/screenshots !#}
{% set c = circuits["infrared"].facts %}
{% set d = ex("ds-tsop382") %}
A remote control sends each key as short bursts of infrared light, switched on and off at about {{ c.carrier }}. A
receiver on the breadboard turns those bursts into a signal you can see. The receiver's output stays high when there is
no light and drops low during each burst. Each key sends its own pattern of bursts, and the pattern can be decoded.

**What it teaches.** What a remote control's code looks like as a signal, how a receiver module is wired, and how the
instrument decodes infrared codes into an address and a command. This exercise uses NEC, the format its timing comes from;
the decoder also reads RC-5 and RC-6.

{{ circuit("infrared", "An infrared receiver for remote controls, powered from the supply and ground pins of an Arduino Uno or Nano board. The board runs from a USB power bank. A capacitor sits across the receiver's supply. Channel 1 looks at the receiver's output, and the ground clip goes to the ground wire. The numbers are the receiver's legs, and the grey names are the rows of the breadboard.") }}

### What you need

{{ bom("infrared") }}

You also need a remote control that sends the NEC format, one probe with its ground clip, the board's USB cable and a USB power bank. A short through the instrument and the computer can damage both,
and it is dangerous. The instrument's USB port is not isolated: read
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} before you connect a computer to anything here.

### Build it

Before you fit a part, follow {{ ref("bench/safe", "Stay safe while you build") }}: the board unplugged from
the computer and from the power bank.

1. Find the receiver's three legs. On {{ d.pins_condition }} they are {{ d.pins }}, counted {{ d.pins_view }}
   ({{ d.document }}, page {{ d.pins_page }}). So leg 1 is the output, leg 2 the ground and leg 3 the supply, as in the figure below,
   and the drawing uses this order. Another type, such as a VS1838B, can have another order, and we have read
   no maker's sheet for one. Look it up in its own maker's data sheet, and do not push the receiver in until you know which leg is which.
2. Push the receiver into the breadboard with each leg in a row of its own: the output leg in the output row, the ground leg in the ground
   row, and the supply leg in the supply row.
3. Join the board's 5V pin to the supply row and its GND pin to the ground row with jumper wires. On an Uno a wire starts in the pin's socket, on a Nano
   in the row the pin stands in.
4. Put **C1** between the supply row and the ground row, close to the receiver.
5. Push a short jumper wire into the output row, its other end free, and put the hook of the channel 1 probe on it. Put the ground clip on a jumper wire in the
   ground row, as in {{ ref("practice/serial", "How a probe reaches a pin of the board") }}.
6. Check the receiver, the two wires, C1 and the probe against the drawing, and the receiver's legs against the figure. A receiver with its supply the wrong
   way round can be damaged.
7. Connect the USB power bank to the board with its cable. The board's program does not matter for this circuit: it only
   supplies power.

{{ figure("ir-receiver", "The receiver from the front, its round lens towards you, and from above. Its legs are numbered from the left: 1 output, 2 ground, 3 supply. This is the order of the TSOP38238; another type can have another. Drawn, not to scale.") }}

### Measure it

If the meter is still on the screen, lift its leads and press {{ key("MODE") }} to go back to the scope. If the decoder's table is on the screen from earlier work, press {{ key("F4") }}: on the table that key switches the decoder off.
Then go through the list in {{ ref("practice/building", "Before each circuit") }}, and leave the decoder off until step 4: the scale and trigger keys do not work on its table.

1. Set the channel 1 probe to X10, as in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}. With no remote
   pointed at the receiver, the line is flat, and Auto Setup has nothing to fit. Set the volts per division by hand so
   that the {{ c.supply }} level is on the screen, because Auto Setup needs a moving picture to fit. The output stays high,
   near the supply.
2. Set the time per division to {{ c.division }}, as in {{ ref("scope-controls/horizontal", "Time per division") }}, and the pretrigger
   to {{ c.pretrigger }}, as in {{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}, so that the leader is a quarter of the way across the screen and the repeats follow it on the right. A frame takes about {{ c.frame }}. A held key sends the next frame
   {{ c.period_early }} to {{ c.period_late }} after the first one starts. A short repeat is over at {{ c.repeat_end_early }} to
   {{ c.repeat_end_late }} from the first leader; a remote that sends the whole code again is over by {{ c.two_frames }}. One record
   must hold both: {{ c.after_trigger }} lie after the leader. Set the mode to {{ says("Single") }}, as in
   {{ ref("scope-trigger/modes", "Auto, Normal and Single") }}. Set the trigger to channel 1 on the falling edge, at the
   middle of the swing, halfway between the high and low levels. To catch the leader alone, a pulse-width
   trigger does the job: polarity negative and, on the {{ says("Timing") }} page, time more than {{ c.leader_limit }}, as in
   {{ ref("scope-trigger/advanced", "Pulse width, runt, rise time and video") }}.
3. Read the top line before you make the event. If it reads {{ says("SGL WAIT") }}, the scope is armed. If it reads {{ says("SINGLE") }}
   or {{ says("STOP") }}, press {{ key("HOLD") }} to arm it, and wait until the top line reads {{ says("SGL WAIT") }}. Then point the remote
   at the receiver, press one key and hold it until the repeats show. The scope catches the first
   frame, and the first repeat is in the same record. Zoom in on the captured record to read each frame, as in
   {{ ref("scope-controls/zoom-pan", "Open Zoom & Pan") }}, but skip its first step. The record is already still, and a press of {{ key("HOLD") }} would run the scope again and release the captured record at once. Each whole frame starts with a leader: a low burst
   of about {{ c.leader_low }}, then a high space of about {{ c.leader_high }}. These leader and repeat times are NEC's. A short repeat has a shorter space. A remote that sends the whole frame again keeps the ordinary leader. Each bit starts with a burst of about
   {{ c.bit_low }}. Use two cursors on the leader, as in {{ ref("scope-measure/cursors", "Cursors") }}, to read it. Check:
   the leader you measure is close to {{ c.leader_low }} low and {{ c.leader_high }} high. The leader is in the first figure below.
4. Decode the frame. Turn the cursors off, as in {{ ref("scope-measure/cursors", "Turn them off") }}, and leave Zoom & Pan with {{ key("F4") }}. Open the decoder, set the protocol to {{ says("IR remote") }}, and set the line to channel 1 on the {{ says("Protocol settings") }} page. The same
   setting also reads RC-5 and RC-6 frames, and an RC-5 or mode-0 RC-6 row shows its own address and command: see
   {{ ref("scope-decode/what-decoding", "Open the decoder") }} and {{ ref("scope-decode/others", "The other decoders") }}.
   Each whole frame is one row. The {{ says("ID") }} column shows the address. The {{ says("DATA") }} column shows the four bytes of the frame in
   the order they were sent, in hexadecimal: the address, its opposite, the command, and its opposite. So the command is the third byte. The opposite of a
   byte has a 0 for every 1 and a 1 for every 0. In the example of the second figure below, address {{ c.example_address }} and command {{ c.example_command }} show as
   {{ c.example_bytes }}. If the {{ says("ID") }} column has four digits, the remote uses a longer address, and the first two bytes are its two halves.
   A short repeat is a row with {{ says("--") }} for the address and the word {{ says("repeat") }} in place of the bytes. A remote that sends the whole code
   again shows another whole frame, with the same bytes.
   Check: the first row reads {{ says("ok") }}, and its third and fourth bytes are opposites. In the example, {{ c.example_command }} and {{ c.example_opposite }} add
   up to {{ c.example_sum }}.
5. Save the picture with the decoded rows as a screenshot: {{ ref("files/screenshots", "Screenshots") }}.

{{ figure("ir-leader", "Expected: one frame of a remote's key on channel 1: the leader, a low burst then a high space, then the first bits, with the burst and the space of the first bit marked. Drawn from the NEC timing the section gives, not measured.") }}

{{ figure("ir-rows", "Expected: the decoder's rows for one key held: above, a whole frame and two short repeats on a time line; below, the row for each. The first row shows the address of our example, then the four bytes of the frame; a repeat has no bytes. Drawn from the NEC format, not measured.") }}

### When it goes wrong

- **The output never drops low.** The receiver has no power, its legs are in the wrong order, the probe is on another row, or the remote sends nothing.
  First look at the supply. Press {{ key("MODE") }} for the meter, and make the checks in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Touch the black lead to a
  bare wire in the ground row and the red lead to one in the supply row: it should read about {{ c.supply }}. Lift both leads. Then
  disconnect every supply the drawing shows, as in {{ ref("bench/safe", "Stay safe while you build") }}, before you touch a leg, a wire or the probe. Check the legs
  against the receiver's own data sheet, and the rows against the drawing.
- **The decoder shows nothing, although the bursts are on the screen.** Check that the protocol is the infrared one and that
  its channel is channel 1. The decoder reads NEC, RC-5 (and extended RC-5), and RC-6 of mode 0. A remote in another format
  shows only fragment rows, with no address or command, and an RC-6 frame of another mode shows its data as bytes. This
  exercise and its timing are NEC's, so use an NEC remote for it. The decoder's own documentation gives 20 kS/s for RC-6.
- **Only one frame shows, although the key is held.** The record is too short for the next frame, which starts {{ c.period_early }} to {{ c.period_late }}
  after the first. Press {{ key("F4") }} on the decoder's table, which switches the decoder off. Then set the time per division to {{ c.division }}, as in
  step 2, and go on from step 3.
- **The status reads {{ says("CHK") }}, or the frames do not line up.** With {{ says("CHK") }}, the command and its opposite do not match: a bit was read
  wrong, or the remote sends something else as its fourth byte. Bits are read wrong when the light is too strong or too weak, or the remote's
  batteries are low. Point the remote straight at the receiver, and move the receiver away from lamps and sunlight.
- **The output is noisy even with no remote.** Light from lamps or the sun reaches the receiver, or C1 is missing or in the wrong rows. Shade the
  receiver first. If that changes nothing, disconnect every supply the drawing shows, as in
  {{ ref("bench/safe", "Stay safe while you build") }}. Then check that C1 sits across the supply, as close to the receiver as you can.

::: {.callout .try}
Press {{ key("HOLD") }} until the top line reads {{ says("SGL WAIT") }}. Then hold another key, and count the rows in the new record. Does your remote send a short repeat, or the whole code again? Why might
a remote choose one or the other?
:::

This circuit has no book citation. For the format and the other decoders, see
{{ ref("scope-decode/others", "The other decoders") }}.
