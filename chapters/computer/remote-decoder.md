{#! sources: src:src/scpi/decode.cpp; src:src/scpi/decode_settings.cpp (Nodes[]; the numeric suffix, lines 118 and 119); src:src/scpi/engine.cpp (Engine::dispatch); src:include/openosc/decode/settings.hpp (the limits of the settings); src:include/openosc/decode/result.hpp and src:src/application/remote/backend.cpp (what the fields of the result are); docs/SCPI_DESKTOP.md; wiki:SCPI-Reference; the table: tools/scpi.py !#}
{#! open: Read from the firmware's source by tools/scpi.py on every build; none of these commands was run against an instrument of ours. The kind, choices and limits of each setting are the firmware's own table (Nodes[]); a limit it names by a constant is looked up in its headers. !#}
These are the serial decoder's commands: its switch, its result, and the settings of each protocol. How a name is written and shortened, what a query and a set are, and where the rows come from is in {{ ref("computer/remote-system", "How to read a table") }}; how to send a command, in {{ ref("computer/remote", "How the computer connects") }}. A number at the end of a name may be written after the short form: `DEC:THR:CHAN1` for `DECode:THReshold:CHANnel1`. We have run none of the commands against an instrument.

The settings come from a table in the firmware, so each row gives the kind of value, the choices or the limits, and, in brackets, the firmware's own note on how the value is written in a command. For example the limits of `DECode:THReshold:CHANnel1` are in millivolts and the note says volts over SCPI, so they are −400 V to 400 V. That is how far the number goes, and says nothing of what a probe or an input takes: that is in {{ ref("safety/limits", "What the inputs can take") }}. On a channel set to Current ({{ ref("scope-measure/current-probe", "Current on the oscilloscope with a clamp") }}), a level is in amperes. If two lines that are read together, such as the two wires of a bus, are on channels of different types, the decoder's status in `DEC:RES?` is `probe_types`.

::: {.callout .safety}
**A pair of wires: where the probes go.** `DEC:CAN:SOUR DIFF` and `DEC:RS485:SOUR DIFF` read CH1 minus CH2. The two probe **tips** go on
the two wires: for CAN, CH1 on CANH and CH2 on CANL; for RS-485, CH1 on Data+ and CH2 on Data−. **Both ground clips** go on the
bus's common, its ground wire, never on a wire of the pair: the clip would short that wire to the instrument's ground, and through the USB
cable to the computer's. With the cable in, go through {{ ref("safety/usb-not-isolated#what-to-do", "What to do") }} first.
The steps are in {{ ref("scope-decode/others#pair", "Connecting to an RS-485 pair") }}.
:::

{{ scpi_table("decoder") }}

The errors in the rows are explained under the table in {{ ref("computer/remote-system", "Status, system, settings, files and menus") }}.

### The reply of `DEC:RES?`

It is one line of eighteen fields, in this order:
`status,protocol,events,lost,dropped,overflows,clipped,processed,samples,generation,sequence,timestampUs,origin,fingerprint,settingsHash,fsNumerator,fsDenominator,revision`.

- `status`: `done` when the record is decoded, otherwise the stage or the reason: `idle`, `decoding`, `cancelled`, `no_scale`,
  `out_of_range`, `channel_off`, `unsupported`, `timing`, `ac_coupled` or `probe_types`.
- `events` are in the result. For `lost` events and `dropped` pieces of data there was no room, and `overflows` bursts went past
  the decoder's window. `clipped` counts the points where an input of a pair of wires was at the end of its range.
- `processed` of `samples` points have been read. `fsNumerator` divided by `fsDenominator` is the sample rate.
- `generation` to `fingerprint` name the record. `WAV:KEY?` gives the same five for the waveform that you read, with `samples`
  before the last.
- `settingsHash` changes with the settings, `revision` with each result that comes or is cleared. `fingerprint` and
  `settingsHash` are hexadecimal, such as `0x0012ABCD`.

`DEC:RES?` answers `NAN`, with error -230, while there is no result. The order and the names are those of the firmware's source.
