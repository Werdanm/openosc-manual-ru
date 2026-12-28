{#! sources: docs/PLUGINS.md; wiki:Plugins; src:src/application/instruments/plugins.cpp; src:src/ui/editors/plugin_properties.cpp; src:src/plugin/session.cpp; src:src/plugin/package.cpp; src:src/plugin/catalog.cpp; src:src/plugin/inputs.cpp; src:src/plugin/block_job.cpp; src:src/plugin/runtime/runtime.cpp; src:src/plugin/runtime/module_check.cpp; src:src/scpi/plugin.cpp; src:src/application/remote/plugin.cpp; src:locales/en.json !#}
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
| `Select DC V on the DMM`, or the same with another function | Choose that function with the multimeter's keys. |
| `The DMM is off` | Switch to the multimeter screen. |
| `Waiting for a DMM reading` | Wait for a reading. |
| `Turn REL off on the DMM` | Switch off the relative reading. |
| `The reading is over range` | Choose a higher range, or press {{ key("AUTO") }}. If it stays, take the leads off: the value is more than this function can measure. With resistance it also means that the leads join nothing. |
| `No result for this reading` | The value is outside what the plugin handles. Check its settings. |

While a pass/fail check is on, it takes the place of the plugin's lines.

### No picture on the oscilloscope

| Message | What to do |
|----------|----------|
| `The oscilloscope is off` | Choose {{ says("View") }} to switch over. |
| `Waiting for a Scope record` | Get a capture: check the trigger. |
| `Press HOLD: the records change too fast` | Press {{ key("HOLD") }}. |
| `CH1 is off in this record`, `CH2 is off in this record` | Switch that channel on and capture again, or choose the other one in the row {{ says("Input") }} if it lets you. |

The examples add lines of their own, such as `No video sync found`, `Set the sample rate to 6..36 MS/s`,
`Capture REF in the time view first` or `Too few points for this harmonic`. Do what the line says.

### A key that is refused

| Message | What to do |
|----------|----------|
| {{ says("Press the key on the instrument itself") }} | Press the key by hand. A computer's key press does not count. |
| {{ says("Turn the generator output off first") }} | Switch the output off and send again. |
| {{ says("Generator in use") }} | Finish what is using the generator, such as a Bode sweep. |
| {{ says("AWG memory in use over USB") }} | A computer is loading a shape. Wait until it has finished. |
| {{ says("No data") }} | The shape is not worked out yet. Wait a moment and send again. |
| {{ says("Not loaded: waveform memory or rate unavailable") }} | The generator could not take the shape or its rate. |
| `Cannot save plugin settings` | Wait for a file transfer to end and try again. If it stays, see {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}. |
| {{ says("Finish data transfer first") }}, {{ says("Cannot run: the record is in use") }} | Wait for the save or transfer to end. |
| {{ says("Finish screenshot first") }} | Only on a converted instrument. Wait for the screenshot to end, then open the page again. |
| {{ says("Not enough memory for the file list") }}, {{ says("Cannot switch measurement hardware") }} | Close other work, or restart. |

### From a computer

A computer can ask about the enabled plugin with remote commands, sent as in
{{ ref("computer/remote", "Remote control") }}. `PLUG:ID?` gives its id, or an empty text. `PLUG:COUN?` gives the number of
settings. `PLUG:PAR? 1` reads the first setting and `PLUG:PAR 1,2.5` sets it. `PLUG:CHAN?` and `PLUG:CHAN 2` read and
choose an oscilloscope plugin's channel, if the plugin lets you choose. `PLUG:RES? 1` reads the result, or an oscilloscope plugin's first number (`2`
for its second). Changes are refused with error -221 while actions are allowed. None of these commands chooses a file,
starts a plugin or allows anything. The table with these commands and the others is in
{{ ref("computer/remote-system", "Remote commands: system, status, files and menus") }}.
