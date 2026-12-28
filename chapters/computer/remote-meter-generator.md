{#! sources: src:src/scpi/meter.cpp; src:src/scpi/generator.cpp; src:src/scpi/arbitrary.cpp; src:src/scpi/engine.cpp (Engine::dispatch); src:src/scpi/errors.cpp (the text of error -241); src:include/openosc/generator/capabilities.hpp and waveform.hpp (the generator's capabilities); src:include/openosc/board/capabilities.hpp, zt703s.hpp, zt706s.hpp; src:src/application/remote/menus.cpp (the CLAMP name); src:src/application/remote/backend.cpp (readings through a clamp); src:src/settings/instrument_json.cpp (the clamp scale is saved); src:include/openosc/measurement/dmm/dbm_reference.hpp; src:src/application/instruments/meter_keys.cpp; docs/DMM_CURRENT_CLAMP.md; docs/SCPI_DESKTOP.md; docs/AWG.md; wiki:SCPI-Reference; the table: tools/scpi.py !#}
{#! open: Read from the firmware's source by tools/scpi.py on every build; none of these commands was run against an instrument of ours. Which commands a model answers is read from the generator's capability test in generator.cpp and from the two board headers; a difference lower down, in the instrument's own code behind the commands, is not read. !#}
These are the multimeter's commands and the generator's. A name is written as the firmware writes it: the capital letters are the short form that you may type, and the small letters after them are optional, so `FUNCtion` may be sent as `FUNC`, in capitals or not. A **query** is the name with `?` after it, and the instrument answers. A **set** tells the instrument to do something or to change a setting. **Answers in** says which profile must be on the screen: `READ` answers in the multimeter profile, so while the oscilloscope is showing the instrument does not recognise it, unless parallel mode is on ({{ ref("computer/remote#parallel", "Parallel mode") }}) and it is sent as `DMM:READ`. How to send a command is in {{ ref("computer/remote", "How the computer connects") }}.

The two models differ in the generator, so a command that the firmware refuses on {{ board.label }} is left out of the table, and a sentence under it names the commands that the other model answers and why this one does not. The rows are read from the firmware's source, as {{ ref("computer/remote-system", "How to read a table") }} explains in full, and we have run none of them against an instrument.

{{ scpi_table("meter-generator") }}

A command can also answer with an error when the instrument cannot carry it out, or does not offer what it asks. Where the command's own code answers the error with the message Hardware missing (the instrument lacks the hardware) or Execution error (it could not carry the command out), the row says so. The syntax and parameter errors that a wrong argument draws are not in the rows, and neither is a refusal that another part of the firmware makes for the command.

### With a current clamp

Version {{ version }} can show the voltage of a current clamp as a current
({{ ref("dmm-functions/clamp", "Current with a clamp") }}). From the computer, the clamp's scale is set with
`SYSTem:DMM:CONTrol`: send `SYST:DMM:CONT CLAMP,1` for 100 mV/A, `CLAMP,2` for 10 mV/A, `CLAMP,3` for 1 mV/A and `CLAMP,0`
for Off; `SYST:DMM:CONT? CLAMP` reads it. It answers in the multimeter profile, or in parallel mode. While a scale is chosen, the volt and millivolt functions report amperes: the
readings are currents, `FUNC?` answers `"CURR"` or `"CURR AC"`, and the list of ranges is in amperes. The input is still
chosen as for volts, with `CONF:VOLT:DC`, `CONF:VOLT:AC`, `CONF:MVOL:DC` or `CONF:MVOL:AC`. `CONF:CURR` and `CONF:MCUR`
still select the meter's own current jacks.

The scale is saved with the settings, so a program that expects volts should send `SYST:DMM:CONT CLAMP,0` first. We have not
tried this on an instrument.

### The dBm reference

The dBm figure beside an AC voltage is worked out for a resistance that you choose
({{ ref("dmm-functions/dbm", "dBm and its reference") }}). It changes neither the input nor the reading in volts. In the
multimeter profile, or in parallel mode:

- `SYST:DMM:CONT DBMREF,n` chooses it. `n` counts these choices from 0: {{ choices("panel/meter/measurement/meter-dbm-reference") }}.
  `SYST:DMM:CONT? DBMREF` reads it.
- `SYST:DMM:CONT DBMCUSTOM,93` sets your own resistance, a whole number from 1 to 9999 Ω, and puts it in use. Sending the
  number it already holds changes nothing: send `SYST:DMM:CONT DBMREF,10` to use it.

### A platinum temperature sensor, and the offset

For what these are, see {{ ref("dmm-functions/platinum", "Temperature with a platinum sensor") }}.

1. `SYST:DMM:TEMP:SENS PT100` (or `PT200`, `PT500`, `PT1000`, `PT2000`) chooses a platinum sensor, and `TC` goes back to a
   thermocouple.
2. Send `CONF:TEMP`, then `*OPC?`, and wait for the answer: the meter then reads the new sensor.
3. `SYST:DMM:TEMP:LEAD 0.35` takes 0.35 Ω of lead resistance off a platinum sensor's reading.
4. `SYST:DMM:TEMP:OFFS -0.5` adds −0.5 °C to every temperature. The offset is in °C even when the screen shows °F.

We have not tried any of this on an instrument.
