{#! sources: docs/PLUGINS.md; wiki:Plugins; src:sdk/plugins/examples/pressure/plugin.json; src:sdk/plugins/examples/pressure/pressure.c; src:sdk/plugins/tools/package.mjs; src:src/application/instruments/plugins.cpp; src:src/ui/editors/plugin_properties.cpp; src:src/plugin/catalog.cpp; src:src/plugin/session.cpp; src:src/plugin/inputs.cpp; src:src/ui/screens/meter_screen.cpp; src:src/application/power_policy.cpp; src:locales/en.json !#}
{#! open: Plugins: we have not downloaded the example pack and have run none of its files. That PRESSURE.OPL has no Save row follows from the source of the example and of the packer (a package of version 0.1), not from the file. !#}
We take one of the project's examples from the computer to a result: **Pressure**. It is for a pressure sensor that gives a
voltage: 0.5 V for no pressure and 4.5 V for 10 bar. (A **bar** is a unit of pressure, about that of the air around you.)
The plugin does the sum, and the multimeter shows bar under the volts.

**We have not tried this on an instrument.**

### Get the file, and copy it on

1. On the computer, download the project's example pack:
   <https://raw.githubusercontent.com/wiki/bve/OpenOSC/downloads/plugins/dab723a8/OpenOSC-Plugin-Examples-v0.2.zip>.
   The project says it holds a folder `openosc/PLUGINS` with ten ready files.
2. Unpack the ZIP file and find `PRESSURE.OPL`.
3. On the instrument, open {{ menu("Settings", "Plugins") }} once. This makes the folder `/openosc/PLUGINS` on the drive.
   Press {{ key("F4") }} to leave.
4. Take every lead off the circuit: the USB port is not isolated. {{ ref("safety/usb-not-isolated#before-cable", "What to do") }} gives
   the order.
5. Open {{ menu("Settings", "Files & USB", "Recovery / USB files") }}. At {{ says("OPEN RECOVERY?") }}, press
   {{ key("↓") }}, then {{ key("MENU") }}. The instrument restarts into {{ ref("troubleshooting/recovery-screens", "Recovery") }}.
   Connect the USB cable. The drive appears on the computer.
6. Copy the files on it that you want to keep to the computer first:
   {{ ref("install/empty-drive#save", "Save your files first") }}. Then copy `PRESSURE.OPL` into `openosc/PLUGINS` on the drive.
7. Eject the drive on the computer, and wait until the computer says you can remove it.
8. On the instrument, highlight {{ says("START APPLICATION") }} and press {{ key("MENU") }}. If it asks
   {{ says("DISCONNECT USB DISK?") }}, the computer still has the drive: press {{ key("F2") }}, eject it, and choose the
   item again. At {{ says("START APPLICATION?") }}, press {{ key("F3") }}.

With a {{ ref("settings/wireless-module", "Wireless Module") }} you can instead upload the file from a web browser. If the
oscilloscope is rolling or waiting for a trigger, press {{ key("HOLD") }} first.

### Choose it and enable it

1. Open {{ menu("Settings", "Plugins") }}. Highlight {{ says("File") }} and press {{ key("MENU") }}.
2. Highlight `PRESSURE.OPL` with {{ key("↑") }} {{ key("↓") }} and press {{ key("MENU") }}. The instrument reads and checks
   the file. **Nothing runs yet.** The panel now has these rows, in this order:

| Row | What it is |
|------|------------|
| {{ says("File") }} | the file chosen |
| {{ says("Enable") }} | starts the plugin; reads {{ says("Disable") }} while it runs |
| {{ says("View") }} | the result, and the way to it |
| `Input low V` (0.5), `Input high V` (4.5) | the sensor's voltage at its two ends |
| `Output low bar` (0), `Output high bar` (10) | the pressure that those two voltages mean |
| `Pressure` | the plugin's name, with `r1`, its revision |
| {{ says("Input") }} | what it reads: DC V |

3. For a sensor with other figures, change the four numbers to the ones on its data sheet. The sensor must be **linear**:
   equal steps of pressure give equal steps of voltage. With another kind the figure is wrong between the ends. Highlight a number, press
   {{ key("MENU") }}, step with {{ key("←") }} {{ key("→") }} (fine) or {{ key("↑") }} {{ key("↓") }} (coarse), and press
   {{ key("MENU") }} to keep it. {{ key("F4") }} brings the old value back.
4. Highlight {{ says("Enable") }} and press {{ key("MENU") }}. The question {{ says("Enable plugin?") }} names the plugin,
   its revision and its **id** (the fixed name its author gave it). {{ says("Cancel") }} is selected.
5. Press {{ key("↓") }} to reach {{ says("Enable") }}, and press {{ key("MENU") }} **on the instrument itself**.

A key press that a computer sends does not count here: code from a file starts only for a person at the instrument.

### Read the sensor

Only ever join this to a low-voltage sensor circuit, never to anything on the mains.

1. Unplug the USB cable from the instrument, and switch the sensor's circuit **off**.
2. Put the black lead in the COM jack and the red lead in the V jack.
3. In the plugin panel, highlight {{ says("View") }} and press {{ key("MENU") }}. The panel closes on the multimeter.
4. Choose {{ ref("dmm-functions/dc-voltage", "DC voltage") }} with {{ key("F1") }}. The top left must read {{ says("DC") }}
   and the unit must be V or mV. If it is A, mA or kA, a {{ ref("dmm-functions/clamp", "current clamp scale") }} is
   set: turn it off first.
5. Join the black lead to the sensor's ground (its minus) and the red lead to its output wire.
6. Switch the circuit on. The big reading stays the voltage. Below it stand the bar figure and the name `Pressure`.
   With the four numbers as they come, 2.50 V reads as 5.00 bar:

$$p = 0 + (2.50 - 0.5) \times \frac{10 - 0}{4.5 - 0.5} = 5.00\ \text{bar}$$

On the trend display and the analog dial there is room only for the figure, in a small label near the top. Below
`Input low V` or above `Input high V`, 0.5 and 4.5 V as they come, the figure is `--`. When something is missing, a line
under the figure says what (with the trend display or the analog dial, look in the plugin panel):
{{ ref("plugins/messages", "When a plugin refuses or shows nothing") }}.

::: {.callout .try}
No sensor is needed to check the plugin. With the four numbers as they come, measure one 1.5 V cell. A
reading of 1.50 V must give
$(1.50 - 0.5) \times \frac{10}{4} = 2.50$ bar. Work it out for the voltage you really read.
:::

### Stop it, and what a restart does

To stop the plugin, open {{ menu("Settings", "Plugins") }}, highlight {{ says("Disable") }} and press {{ key("MENU") }}.
Leaving the panel does not stop it: a multimeter plugin goes on working on the meter screen. An oscilloscope plugin works
only while its panel or picture is open. Choosing another file while one runs asks
{{ says("Stop the running plugin?") }}; {{ says("Load") }} stops it and reads the new file.

After a restart no plugin runs. Choose the file and enable it again. Stopping a plugin does not switch
the generator's output off, and a restart follows that output's own setting
({{ ref("generator/background", "What happens when you switch the instrument on") }}).

### Save and Allow actions

`Pressure` has neither of these rows, so changed numbers last until you choose another file or restart. Some other plugins
have them:

- {{ says("Save") }}, the last row, keeps the plugin's numbers, and the chosen channel, for that file. Press
  {{ key("MENU") }} on the instrument; {{ says("Saved") }} appears. After a restart they come back when you choose the file.
- {{ says("Allow actions") }} is for oscilloscope plugins that ask to act by themselves. Its value names what they ask:
  HOLD, log, files. With the plugin enabled, press {{ key("MENU") }} on it, move to `Allow`, and press {{ key("MENU") }} on the instrument. The
  picture opens. The permission ends as soon as you leave the picture. While it lasts, at most 20 files are saved and
  the instrument does not switch itself off for being idle.
