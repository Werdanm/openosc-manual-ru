{#! sources: docs/PLUGINS.md; wiki:Plugins; src:src/application/instruments/plugins.cpp; src:src/ui/editors/plugin_properties.cpp; src:src/plugin/session.cpp; src:src/plugin/package.cpp; src:src/plugin/catalog.cpp; src:src/plugin/inputs.cpp; src:src/plugin/block_job.cpp; src:src/plugin/runtime/runtime.cpp; src:sdk/plugins/examples/harmonics/harmonics.c; src:src/application/instruments/generator_keys.cpp; src:src/plugin/runtime/module_check.cpp; src:src/scpi/plugin.cpp; src:src/application/remote/plugin.cpp; src:locales/en.json !#}
{#! open: Plugin messages are read from the source. We have not made any of them appear on an instrument. !#}
A plugin message stands in one of four places: the line in the plugin panel, the line under the multimeter's reading, the
oscilloscope plugin's picture, or a short notice that pops up. We have not seen these on an instrument.

A file name, a folder or the plugin's id in the panel's line is no fault.

### Finding and reading the file

| Message | What to do |
|----------|----------|
| `No .OPL files in /openosc/PLUGINS` | Copy a plugin file into that folder. |
| {{ says("Not all plugin files are listed") }} | The list takes 32 files, with names of up to 63 characters. Remove or rename some. |
| `Cannot create /openosc/PLUGINS`, `Cannot read /openosc/PLUGINS`, `Storage is not available` | The drive is not usable. See {{ ref("install/recovery", "Recovery") }}. |
| `Cannot open the file`, `Cannot read the file` | Copy the file again. |
| `Not a plugin file`, `The file is incomplete`, `The file is damaged`, `The file is damaged: wrong checksum` | Get the file again and copy it. |
| `The file has changed: select it again` | Choose it in {{ says("File") }} and enable it again. |
| `Made for another plugin API version` | The plugin was built for other firmware. Ask its author for one for yours. |
| `This plugin type is not supported`, `The module is larger than 16 KiB or empty` | The file cannot run here. Send the message to its author. |
| `The file is still being read` | Wait a moment, then try again. |

Other lines about a **module** (the program inside the file), such as `Imports are not allowed`, mean that the file was not
built as the instrument wants. Send the line to its author.

### A plugin that stops

A line such as `Pressure stopped: instruction limit exceeded`, or one with `cannot run:`, names the plugin and the reason.
The plugin is unloaded; measuring and the generator go on. Note your settings, try once more, and send the line to the
author.

### No result on the multimeter

| Message | What to do |
|----------|----------|
| `Select DC V on the DMM`, or the same with another function | Take the leads off the circuit, and put the red one in the jack of that function ({{ ref("dmm-first/which-jack", "Which jack, which function") }}). Then choose the function with the multimeter's keys. If volts are chosen and the unit is A, mA or kA, a {{ ref("dmm-functions/clamp", "current clamp scale") }} is set: turn it off. |
| `The DMM is off` | Switch to the multimeter screen. |
| `Waiting for a DMM reading` | Wait for a reading. |
| `Turn REL off on the DMM` | Switch off the relative reading. |
| `The reading is over range` | On voltage, take the red probe off first. On current, switch the circuit off before you move a lead. Then read on below the table. On resistance it means that the leads join nothing, or that the value is above the range. |
| `No result for this reading` | The value is outside what the plugin handles. Check its settings. |

After an overload of voltage or current, compare the value you expect with the limit printed at the jack. A higher range
never raises what a jack can take. Only when the value is below that limit, choose a higher range or press
{{ key("AUTO") }}, and connect again: {{ ref("dmm-tools/ranges", "When the range is overloaded") }}. If you do not know the
value, leave the leads off.

While a pass/fail check is on, it takes the place of the plugin's lines.

### No picture on the oscilloscope

| Message | What to do |
|----------|----------|
| `The oscilloscope is off` | Choose {{ says("View") }} to switch over. |
| `Waiting for a Scope record` | Get a capture: check the trigger. |
| `Press HOLD: the records change too fast` | Press {{ key("HOLD") }}. |
| `CH1 is off in this record`, `CH2 is off in this record` | Switch that channel on and capture again, or choose the other one in the row {{ says("Input") }} if it lets you. |

The examples add lines of their own, such as `Set the sample rate to 6..36 MS/s` or `Capture REF in the time view first`.
Do what the line says. `No video sync found` points to a probe that is not on the video output, or to a trace that is cut
off or very small on the screen: set the volts per division so that the whole signal shows.

### A key that is refused

| Message | What to do |
|----------|----------|
| {{ says("Press the key on the instrument itself") }} | Press the key by hand. A computer's key press does not count. |
| {{ says("Turn the generator output off first") }} | Switch the output off and send again. |
| {{ says("Generator in use") }} | Finish what is using the generator, such as a Bode sweep.{% if board.id == "zt706s" %} Just after you turned the output off, wait a moment and send again.{% endif %} |
| {{ says("AWG memory in use over USB") }} | A computer is loading a shape. Wait until it has finished. |
| {{ says("No data") }} | The shape is not worked out yet. Wait a moment and send again. |
| `Too few points for this harmonic` | In HARMONICS, set `Points` to at least four times `Harmonic`, or lower `Harmonic`. Then send again. |
| {{ says("Not loaded: waveform memory or rate unavailable") }} | {% if board.id == "zt703s" %}The sample rate is too high for the performance profile in use. HARMONICS takes the rate that is set: with {{ says("Arbitrary") }} chosen, lower it with {{ key("F2") }} on the generator screen, within {{ ref("generator/awg", "The limits for each model") }}, and send again. BARS brings a rate that fits. If another plugin does this, send the line to its author.{% else %}By the source, the plugin asked for a sample rate outside {{ ref("generator/awg", "The limits for each model") }}. BARS and HARMONICS do not. Send the line to the plugin's author.{% endif %} |
| `Cannot save plugin settings` | Wait for a file transfer to end and try again. If it stays, see {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}. |
| {{ says("Finish data transfer first") }}, {{ says("Cannot run: the record is in use") }} | Wait for the save or transfer to end. |
| {{ says("Finish screenshot first") }} | Only on a converted instrument. Wait for the screenshot to end, then open the page again. |
| {{ says("Not enough memory for the file list") }}, {{ says("Cannot switch measurement hardware") }} | Close other work, or restart with the generator's signal lead off its circuit. |

### From a computer

A computer can ask about the enabled plugin with remote commands, sent as in
{{ ref("computer/remote", "Remote control") }}. `PLUG:ID?` gives its id, or an empty text. `PLUG:COUN?` gives the number of
settings. `PLUG:PAR? 1` reads the first setting and `PLUG:PAR 1,2.5` sets it. `PLUG:CHAN?` and `PLUG:CHAN 2` read and
choose an oscilloscope plugin's channel, if the plugin lets you choose. `PLUG:RES? 1` reads the result, or an oscilloscope plugin's first number (`2`
for its second). Changes are refused with error -221 while actions are allowed. None of these commands chooses a file,
starts a plugin or allows anything. The table with these commands and the others is in
{{ ref("computer/remote-system", "Remote commands: system, status, files and menus") }}.
