{#! sources: src:src/scpi/meter.cpp; src:src/scpi/generator.cpp; src:src/scpi/arbitrary.cpp; src:src/scpi/engine.cpp (Engine::dispatch); src:src/scpi/errors.cpp (the text of error -241); src:include/openosc/generator/capabilities.hpp and waveform.hpp (the generator's capabilities); src:include/openosc/board/capabilities.hpp, zt703s.hpp, zt706s.hpp; src:src/application/remote/menus.cpp (the CLAMP name); src:src/application/remote/backend.cpp (readings through a clamp); src:src/settings/instrument_json.cpp (the clamp scale is saved); src:include/openosc/measurement/dmm/dbm_reference.hpp; src:src/application/instruments/meter_keys.cpp; docs/DMM_CURRENT_CLAMP.md; docs/SCPI_DESKTOP.md; docs/AWG.md; wiki:SCPI-Reference; the table: tools/scpi.py !#}
{#! open: Read from the firmware's source by tools/scpi.py on every build; none of these commands was run against an instrument of ours. Which commands a model answers is read from the generator's capability test in generator.cpp and from the two board headers; a difference lower down, in the instrument's own code behind the commands, is not read. !#}
These are the multimeter's commands and the generator's. How a name is written and shortened, what a query and a set are, and where the rows come from is in {{ ref("computer/remote-system", "How to read a table") }}; how to send a command, in {{ ref("computer/remote", "How the computer connects") }}. **Answers in** says which profile must be on the screen: `READ?` answers in the multimeter profile, so while the oscilloscope is showing the instrument does not recognise it, unless parallel mode is on ({{ ref("computer/remote#parallel", "Parallel mode") }}) and it is sent as `DMM:READ?`. The prefix `DMM:` works in the multimeter profile too, so the examples below have it and run either way.

The two models differ in the generator. A command that only the other model answers is not in the table: a sentence under it names those and says why. We have run none of the commands against an instrument.

### Before a command changes the function

::: {.callout .safety}
**A command changes the function. It moves no lead**, puts no meter into a loop and empties no capacitor. So for every change:

1. Take both test leads off the circuit. If the meter is in the loop of a current, switch the circuit off first.
2. Put the black lead in **COM** and the red lead in the jack that the new function needs:
   {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
3. Send the command. On the multimeter's screen ({{ key("MODE") }} brings it up from the oscilloscope), check the function at the
   top left, the unit and the hint at the top, which names the jack: {{ says("COM+V") }}, {{ says("COM+mA") }} or {{ says("COM+10A") }}.
4. Connect as the new function asks. For a current, the meter goes into the loop while the circuit is switched off
   ({{ ref("dmm-functions/current", "How to measure") }}). For resistance, continuity, a diode or a capacitor, first
   {{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}.

A program that goes from one function to another must stop at each change and ask you to do this. With the USB cable
in, go through {{ ref("safety/usb-not-isolated#what-to-do", "What to do") }} as well.
:::

### The commands

{{ scpi_table("meter-generator") }}

The errors in the rows are explained under the table in {{ ref("computer/remote-system", "Status, system, settings, files and menus") }}.

### The generator's level

{% if board.id == "zt706s" %}
`SOUR:VOLT 2` asks for 2 V from the lowest point of the wave to its highest (peak to peak). That is a nominal figure
({{ ref("generator/level-module", "Output level") }}): what a device gets depends on its load.
{% else %}
`SOUR:LEV:LOW` and `SOUR:LEV:HIGH` take codes of the converter, from 0 to 4095, not volts
({{ ref("generator/level-dac", "Output level") }}), and what a device gets depends on its load.
{% endif %}
So measure it before a device gets it:

1. Feed the signal into CH1 ({{ ref("generator/what-for", "Feed the signal into the oscilloscope") }}). If the device's documents
   give the resistance of its input, put a resistor of that value between the generator's two leads.
2. Read the lowest and the highest level of the wave, and compare both with what the device takes.
3. Send `OUTP OFF`, and take the probe and the resistor away. The 1 kHz reference{% if board.id == "zt706s" %}, nominal 3.0 V,{% endif %} is then on
   the terminal while the oscilloscope is in use or parallel mode is on. If the device cannot take that, send
   `SYST:SET "generator.reference_output",OFF` ({{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}).
4. Take off whatever else drives the device's input. Join the generator's ground lead to the device's ground, and switch the
   device on: an input without its supply can be damaged even by a voltage that it takes when it runs. Look at the input with
   the probe, on DC coupling: it must carry no voltage of its own ({{ ref("scope-bode/wire", "Wiring") }}, step 5).
5. Put the signal lead on, last, and send `OUTP ON`.

The signal lead comes off first, before the device is switched off, and always before a restart or a switch-on
({{ ref("generator/background", "What happens when you switch the instrument on") }}).

### With a current clamp

Version {{ version }} can show the voltage of a current clamp as a current
({{ ref("dmm-functions/clamp", "Current with a clamp") }}). From the computer, the clamp's scale is set with
`SYSTem:DMM:CONTrol`, in the multimeter profile or in parallel mode: send `SYST:DMM:CONT CLAMP,1` for 100 mV/A, `CLAMP,2` for
10 mV/A, `CLAMP,3` for 1 mV/A and `CLAMP,0` for Off; `SYST:DMM:CONT? CLAMP` reads it. While a scale is chosen, the volt and millivolt functions report amperes: the
readings are currents, `DMM:FUNC?` answers `"CURR"` or `"CURR AC"`, and the list of ranges is in amperes. The input is still
chosen as for volts, with `DMM:CONF:VOLT:DC`, `DMM:CONF:VOLT:AC`, `DMM:CONF:MVOL:DC` or `DMM:CONF:MVOL:AC`, and the clamp's
plugs stay in **COM** and the **V** jack. `DMM:CONF:CURR:DC` and `DMM:CONF:CURR:AC` still select the meter's own **10A** jack,
`DMM:CONF:MCUR:DC` and `DMM:CONF:MCUR:AC` its **mA** jack: they are not for a clamp.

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
2. Send `DMM:CONF:TEMP`, then `*OPC?`, and wait for the answer: the meter then reads the new sensor.

Two corrections start at 0. Set one only with a figure of your own:

- `SYST:DMM:TEMP:LEAD 0.35` takes 0.35 Ω off a platinum sensor's reading, for leads that you measured at 0.35 Ω:
  {{ ref("dmm-functions/platinum", "The resistance of the leads") }}.
- `SYST:DMM:TEMP:OFFS -0.5` adds −0.5 °C to every temperature, for a thermometer that read 0.5 °C too high at a temperature you
  know: {{ ref("dmm-functions/temperature-offset", "The offset") }}. It is in °C even when the screen shows °F.

We have not tried any of this on an instrument.
