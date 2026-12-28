{#! fingerprint: 21ab687a73cc61eb !#}
{#! sources: src:src/ui/settings/calibration_rows.cpp; src:src/application/settings_actions.cpp; src:locales/en.json; wiki:Calibration !#}
Probe is a read-only row. It shows the probe ratio of the channel chosen in Channel, for example
`1:1 (input CH1)`. A ratio of 10:1 means a 10× probe.

**What it is for.** The probe ratio tells the instrument how the voltage at the probe tip is reduced
before it reaches the input. The ratio comes from the channel's own settings on the oscilloscope. It is not
changed here.

**What to do.** Set the probe ratio on the oscilloscope's channel panel, before you start a gain
measurement. The Gain page then shows the new ratio.

Check the row before you start: a wrong ratio gives a wrong gain. The best ratio for a gain measurement is 1:1, with the
probe's switch at X1. Then almost the whole voltage reaches the input, and the result is the channel's own, whichever
probe you use later. A 10× probe works too, but it divides by ten only nearly, and its error becomes part of the result.
That result then fits this channel with that one probe.
