{#! sources: src:src/ui/screens/generator_screen.cpp:41-48 (the status word: SENDING while a message is on the wire or waits for its acknowledgement; NO ACK when none came; OUTPUT ERROR when the instrument's own transmitter did not finish); src:src/generator/module_link.cpp:34-42 (the attempts, and the stuck transmitter); src:locales/en.json (generator_sending, generator_no_ack, generator_output_error); src:include/openosc/generator/waveform.hpp (the 1 kHz reference: 50 % duty, 3.0 V at the module's factory setting); src:include/openosc/board/zt706s.hpp (the module's own square as its supply comes on); board:observed.generator_sine (one ZT-706S); board:observed.probe_reference (one ZT-706S); board:generator_terminals (signal and ground); board:markings.generator; the manufacturer's manual, PDF page 25; generator/level-module (the setting is the height from lowest to highest, nominal); dmm-functions/ac-voltage (RMS, the band 40 Hz to 1 kHz); arithmetic: the RMS of a sine is its height divided by 2√2 !#}
The generator makes signals at its terminals. The sine wave does not come from the processor. It comes from a generator module, which the firmware calls an external module and reaches over a serial link of its own. The processor sends the module each new setting as a message over a serial link, a pair of wires that carry a message one bit at a time. The module answers with an acknowledgement, a short reply that says the message arrived. When the processor gets no acknowledgement, it tries again, and then it reports the fault on the screen.

The terminals are on the side of the case, under the rubber cover marked {{ board.markings.generator }}, which also covers the USB socket. The signal terminal is {{ board.generator_terminals.signal }}. The ground terminal is {{ board.generator_terminals.ground }}. The checks below use the good instrument's oscilloscope to read the signal at those terminals. Do not connect any voltage from outside to these terminals. They are the instrument's own output, and the manufacturer's manual warns against it (PDF page 25 of the ZT-706S manual). While you test, nothing but the good instrument's probe is on them: take any circuit off first, the signal lead before the ground lead.

### No square wave on the terminal, with the reference on and the output off

1. On the unit, put its oscilloscope on screen with {{ key("MODE") }}, switch on its 1 kHz reference, as in {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}, and make sure its generator output is off. The reference is made only then. On the meter screen, or while a zero calibration runs, there is none, so no square wave there is no finding.
2. On the good oscilloscope, set the probe's switch and the channel's probe setting to match, X10 and 10:1 for instance. Look at the good instrument's own 1 kHz reference with that probe first: only when it shows there is a flat line on the unit a finding. Then put its ground clip on the unit's ground terminal, and its hook on the unit's signal terminal.
3. Read the picture. It should be a square wave at 1 kHz, with half of each cycle high, with about 3.0 V between its two flat parts, the firmware's nominal level.

The known-good value is the firmware's reference: 1 kHz and a nominal 3.0 V, the module's default. On one ZT-706S that we read, the screen showed {{ board.observed.probe_reference.screen_read }} with the probe switch at {{ board.observed.probe_reference.probe_switch }} and the channel at {{ board.observed.probe_reference.channel_setting }}, a tenth of the signal, so {{ board.observed.probe_reference.peak_to_peak }} peak to peak, at {{ board.observed.probe_reference.frequency }}. How that reading was taken, and why a peak-to-peak readout shows a little more, is in {{ ref("faults/scope", "The oscilloscope") }}. If there is no square wave at all, and Recovery shows that the processor runs ({{ ref("faults/alive", "Is the processor running?") }}), the generator module, its supply or its link is the suspect. Read the status word, as in the next part: it says whether the module answers.

A 1 kHz square of about 5 V that stays, in place of 3.0 V, points to the link. The firmware's source says that the module plays a square of its own, 1 kHz at about 5 V, from the moment its supply comes on until it takes a message from the processor. For a moment at the start that is normal. If it stays, the module has its supply but the processor's messages do not arrive: read the status word, as in the next part. This is our reading of the source. We have not seen it on an instrument.

### No sine wave with the output on

1. Set the generator to a sine wave of 1 kHz at {{ board.observed.generator_sine.setting }}, which on this screen is the height from the lowest point to the highest, and switch its output on, as in {{ ref("generator/what-for", "What a signal generator is for") }}.
2. Read the status word on the generator screen.
   - {{ says("SENDING") }} means a setting is on its way to the module, or is waiting for the module's reply. It is normal for a moment after a change.
   - {{ says("NO ACK") }} means no acknowledgement came after the instrument tried again. The module, or the wire to it, is not answering.
   - {{ says("OUTPUT ERROR") }} means the instrument's own transmitter did not finish sending. The fault is then on the processor's side of the link, not in the module.
3. Read the sine on the good oscilloscope at the signal terminal, as in the part above. Its size should be near the setting you chose. If it is far off, read the status word again before you blame the module.

On one ZT-706S that we read, a setting of {{ board.observed.generator_sine.setting }} gave a sine that stood on {{ board.observed.generator_sine.lowest }}, measured {{ board.observed.generator_sine.peak_to_peak }} peak to peak, and had a frequency of {{ board.observed.generator_sine.frequency }}. That is the known-good reading for one unit. Another unit may read a little differently, and we have not measured how far two good units differ.

If the status word says {{ says("NO ACK") }} or {{ says("OUTPUT ERROR") }}, switch the unit off and on once and read the word again. If it comes back, the fault is inside the case, and we have no check beyond this one: {{ ref("faults/order#ends", "Where the checks end") }} says what is left to do.

### The frequency or the amplitude is wrong

1. Choose three settings of your own, each a frequency and an amplitude that the generator accepts.
2. For each setting, read the frequency and the peak-to-peak voltage on the good oscilloscope at the signal terminal.
3. Set the same three settings on the good instrument, if it is also a ZT-706S, and read the same things on its own generator.

The good instrument's reading at the same setting is the figure to compare with. Where the two readings agree, the two generators do the same at that setting. Where they differ, read each one again before you decide. A reading that changes each time you read it needs a second look before you call it a fault. We have not measured how far two good instruments differ at each setting, so the amount of disagreement that is too much is not yet known.

**Agreement is not accuracy.** The amplitude on the screen is a nominal figure, and two generators of one kind can be off by the same amount. One oscilloscope read both, so an error of its own is in both readings. To learn the true height, read the sine with a meter, which does not share the oscilloscope's error:

1. Set the unit to a sine of 1 kHz at {{ board.observed.generator_sine.setting }}, and switch its output on.
2. Take the probe off the terminals. Set the good meter to AC volts, with the black lead in **COM** and the red lead in **VΩHz**. Clip the black lead to the unit's ground terminal and the red lead to its signal terminal.
3. Multiply the reading by 2.83. That turns the RMS value the meter shows into the height from the lowest point to the highest: 1.77 V on the meter is a sine of 5.0 V. It holds for a sine only, and only for a meter that leaves out a steady (DC) part.

The manufacturer gives the AC volts range as 40 Hz to 1 kHz, so keep the sine inside it. This sine stands on 0 V, so it has a steady part of half its height, and it is not established whether this instrument's meter counts that part ({{ ref("dmm-functions/ac-voltage", "RMS: the number you read") }}). A reading near 3.1 V in place of 1.8 V says that it does: then multiply by 1.63 instead of 2.83. We have not tried this check.
