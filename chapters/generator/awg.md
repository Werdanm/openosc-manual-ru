{#! sources: docs/AWG.md; docs/PLUGINS.md; docs/GENERATOR_SWEEP_BURST.md; wiki:Signal-Generator; wiki:Recovery; locales/en.json; src:include/openosc/generator/waveform.hpp; src:include/openosc/generator/module_wave.hpp; src:src/ui/editors/generator_editor.cpp; release:v0.24.3; docs/WAVEFORM_CLONE.md; src:src/application/data_actions.cpp; src:src/application/awg_restore.cpp; src:src/application/instruments/awg_keys.cpp; src:src/generator/module_wave.cpp; src:src/application/instruments/plugins.cpp; src:sdk/plugins/examples/bars/plugin.json; src:sdk/plugins/examples/harmonics/plugin.json; screenshot generator-wave-arbitrary-706; screenshot generator-wave-arbitrary-703; screenshot generator-browser-703 !#}
An arbitrary waveform is a shape you draw yourself. You write one number for each point of it in a text file, and the
generator plays the shape over and over. Each number is a **code** from 0, the lowest point the wave can have, to 4095,
the highest.

{{ board.status }}

**What it is for.** Making a repeating shape that the six built-in ones cannot give.

**When would I use it?** Your circuit needs a ramp with a bump, or the pulse of a sensor you do not have. To copy a signal
that the oscilloscope shows, you need no file: {{ ref("scope-measure/waveform-clone", "Waveform clone") }} makes the wave.

::: {.callout .jargon}
A **sample** is one point of the shape. The **sample rate** is how many points the generator moves through each
second. The **repetition frequency** is the sample rate divided by the number of points: the whole table is played that
many times a second. With one wave in the table, that is the frequency of the signal. Two equal waves in it give twice that.
:::

{% if board.id == "zt706s" %}
{{ shot("generator-wave-arbitrary-706", "The WAVEFORM panel with Arbitrary chosen, before a file is loaded. The AWG file row says None, and the sample rate is shown.") }}
{% endif %}{% if board.id == "zt703s" %}
{{ shot("generator-wave-arbitrary-703", "The WAVEFORM panel with Arbitrary chosen, before a file is loaded. The AWG file row says None, and the sample rate is shown.") }}
{% endif %}

### Make the file

Use a spreadsheet or a text editor, and save the file as CSV, which is plain text.

- Each line holds one code: a whole number, with no spaces or units.
- The first line may be a column heading, such as `code`.
- Blank lines, and lines that start with `#`, are skipped.
- The line endings of Windows (CRLF) and those of Linux and the Mac (LF) both work.

This file has a heading and 20 points, which both models accept. It rises from the lowest code to the highest in even steps.

```csv
code
0
216
431
647
862
1078
1293
1509
1724
1940
2155
2371
2586
2802
3017
3233
3448
3664
3879
4095
```

At a sample rate of 20 000 S/s, this table repeats 1000 times a second.

The file's name can carry its rate, as a number and `Sps`, `kSps` or `MSps` before the `.csv`. `Sweep_8192Sps.csv` and
`Sweep_8.192kSps.csv` both make the instrument suggest 8192 samples per second when you load them.

### Put the file on the instrument

1. Hold {{ key("MODE") }} to open the generator screen. Press {{ key("F1") }} to open the Wave panel, and open the
   {{ says("AWG file") }} row once. This creates the folder for the files, which is named `/openosc/AWG`.
2. Take every lead off the circuit, the generator's signal lead first, before the USB cable goes in and the instrument
   restarts: {{ ref("safety/usb-not-isolated#before-cable", "What to do") }}.
3. Open {{ ref("install/recovery", "Recovery") }}. Either hold {{ key("F2") }} while you switch the instrument on, or choose
   {{ menu("Settings", "Files & USB", "Recovery / USB files") }} from the application. Connect the USB cable to the
   computer: Recovery shows the storage as a USB drive.
4. Copy your `.csv` file into `/openosc/AWG`, or into a folder inside it, on that drive. Eject the drive on the computer,
   wait until it says you can remove it, and unplug the cable. Then start the application again.

### Play the file

::: {.callout .safety}
Keep the generator's signal lead off the circuit until you have measured the wave. The codes alone set its height: the
generator's {% if board.id == "zt706s" %}amplitude{% else %}level{% endif %} setting does not change it, and the highest code can give more volts than
your last signal did. What we know of the volts is in
{{ ref("scope-measure/waveform-clone#how-high", "How high the output goes") }}.
:::

1. Hold {{ key("MODE") }} to open the generator screen, and press {{ key("F1") }} to open the Wave panel.
2. Choose the {{ says("AWG file") }} row and press {{ key("MENU") }}. The file list opens. Press {{ key("MENU") }} on a folder
   to open it, or on `../` to go up. Highlight a CSV to see its name, its curve and its point count, or the error in the
   file. Browsing leaves the loaded table and the running output as they are.

{% if board.id == "zt703s" %}
{{ shot("generator-browser-703", "The AWG FILES list on the ZT-703S, with a file highlighted and its curve in a small box beside it.") }}
{% endif +%}

3. Press {{ key("MENU") }} on your CSV to load it. The shape becomes {{ says("Arbitrary") }}, which the Wave card shows as
   AWG. With the output off, it stays off.
4. If the file's name gives a rate, the screen offers it: choose it, or {{ says("Use current rate") }}. With the output on,
   the screen asks {{ says("Change live output?") }}: {{ says("Arbitrary") }} or a rate replaces the wave that is playing,
   {{ says("Cancel") }} keeps it.
5. Press {{ key("F4") }}, which reads {{ says("Back") }} here, to go back to the generator screen. {{ key("F2") }} changes the
   sample rate there.
6. Press {{ key("F4") }}, which reads {{ says("Output") }}, if the output is off. The shape starts to repeat.
7. Measure it with the probe, as in {{ ref("generator/what-for", "Feed the signal into the oscilloscope") }}. If the circuit
   takes its lowest and its highest voltage, clip the generator's signal lead on, last, as
   {{ ref("generator/what-for#own-circuit", "On a circuit that is not one of ours") }} says.

### A waveform that a plugin calculates

A plugin, a small program that you copy to the instrument, can calculate a table: two of the project's examples do
({{ ref("plugins/examples", "The ten example plugins") }}). With the plugin enabled and the generator output off, choose
{{ says("Send to generator") }} in the plugin's rows. The table becomes the {{ says("Arbitrary") }} waveform, and the output
stays off. A row of the plugin, `Level %` or `Amplitude %`, sets the height. Measure the wave before a circuit gets it, as
above. We have not tried this on an instrument.

### The limits for each model

{% if board.id == "zt703s" %}
| | ZT-703S |
| --- | --- |
| Points in one file | 2 to 1024 |
| How the codes are sent | 12-bit DAC, one code for each output update |
| Sample rate | 1 S/s to 6.25 MS/s at 200 or 250 MHz; 10 MS/s at 280 or 360 MHz |

The rate that the instrument applies can be a little different from the one you set, because the DAC timer has steps.
{% endif %}{% if board.id == "zt706s" %}
| | ZT-706S |
| --- | --- |
| Points in one file | 20 to 255 |
| How the codes are sent | Each code is sent as the nearest 8-bit value, from 0 to 255 |
| Sample rate | 1 S/s to 200 MS/s, nominal |

The firmware's authors ran this on a ZT-706S whose processor had been replaced by a GD32H737: 32 points at 32 and 64 kS/s
gave about 1 and 2 kHz. The volts and the highest rate are not verified, and no run on the instrument as sold is recorded.
{% endif %}

### What happens at a restart

Take the generator's signal lead off the circuit first:
{{ ref("generator/background", "What happens when you switch the instrument on") }}.

- **A file that you loaded is read again** from `/openosc/AWG`, and the sample rate is kept. Leave the CSV there. If you
  replace it by another of the same name, that one is loaded.
- **Any other table is lost**: one sent over SCPI with `SOUR:ARB:DATA`, by a plugin or by Waveform clone. The
  {{ says("AWG file") }} row shows it as {{ says("USB data, {points} pts") }}, with your number of points. The file you had
  loaded before does not come back either. A cloned wave is kept if you save it as an AWG file straight after sending,
  before you leave the panel.
- **The output stays off** unless {{ menu("Settings", "Device", "Power", "Generator", "Generator at startup") }} is set to
  {{ says("Restore last") }} and the output was on. Even then, an Arbitrary output comes back only after the file passes its check.

### When it goes wrong {.checks}

- **The file is refused.** The instrument says why: for example, a line is not a code from 0 to 4095, the model takes more
  or fewer codes, the file is not a text file, or it is larger than 64 KiB. Fix the file and copy it again.
- **Nothing comes out.** Check that the output reads {{ says("On") }} on the generator screen, and that the AWG file row
  shows a table: a file's name, or {{ says("USB data, {points} pts") }}. {{ says("None: MENU to load") }} means that none is
  loaded.
- **The warning AWG file not loaded appears at start-up.** The saved file was moved, renamed or made invalid, so
  an Arbitrary output stays off. Copy the file back, or load another.
- **The signal is too fast or too slow.** Count the waves in one table: two equal waves give twice the repetition
  frequency. Then change the sample rate with {{ key("F2") }}, or the file's number of points.

::: {.callout .try}
Copy the 20-point file of {{ ref("generator/awg", "Make the file") }} to the instrument and load it. Set the sample rate to
20 000 S/s and turn the output on. Look at it on the oscilloscope, with the probe on the output as in
{{ ref("generator/what-for", "Feed the signal into the oscilloscope") }}. The wave should repeat 1000 times a second.
:::
