{#! sources: docs/PLUGINS.md; wiki:Plugins; wiki:Writing-a-Plugin; src:src/application/instruments/plugins.cpp; src:src/plugin/runtime/module_check.cpp; src:src/plugin/package.cpp; src:src/plugin/block_job.cpp; src:src/plugin/inputs.cpp; src:src/ui/components/meter_reading.cpp !#}
{#! open: Plugins: we have not run a plugin on any instrument. The emulator and the screen test have no plugin engine, so no screen is pictured; the panel is described from src/application/instruments/plugins.cpp, src/ui/editors/plugin_properties.cpp and src/ui/components/plugin_view.cpp. !#}
{#! open: Plugins: what a plugin cannot reach is read from the module check and the host code. Nobody on the manual has tried to get past it. !#}
A **plugin** is a small program that somebody wrote to add one thing to the instrument. It is a single file whose name ends
in `.OPL`. You copy the file onto the instrument's drive, choose it, and say that it may run. One plugin runs at a time.

With one, the multimeter can show a sensor's voltage as a pressure, or the oscilloscope can compare each capture with a
good one. A third kind works out a shape for the signal generator.

**We have not run a plugin on an instrument.** This chapter follows the firmware's source and the project's pages, and
describes the screens in words.

**What a plugin can reach.** This is what the firmware's source says. We have not tested these limits.

- The plugin is given **copies**: a reading, or a block of samples, and its own settings. It hands back numbers, a small
  picture, a shape for the generator, or a request.
- It has no way to call the firmware itself. A file whose program asks for anything from outside is refused. So it does
  not open files, move controls or switch the generator's output on.
- An oscilloscope plugin may ask for HOLD, a line in a log or a saved file. The firmware does these only after you allow
  it on the instrument, and only while the plugin's picture is on the screen.
- It is small and watched: the program is at most 16 KiB, it gets 64 KiB of memory, and one that runs too long is stopped.

What a plugin can still do is **be wrong**: show a wrong number or a wrong picture. One of the examples even draws the
digits of the multimeter's main reading, so a faulty one of that kind could make a digit look like another. When a
result matters, check the plugin with an input you know, or disable it and read again.

**Whose files to copy.** Each file carries a **checksum**: a number worked out from all the bytes of the file. The instrument works it out again
and refuses a file where the two differ. That finds a damaged copy. It says **nothing** about who wrote the file or what
it does. Copy only files from people you trust.

On a converted instrument, whose processor was replaced by a GD32H737, plugins run with some differences:
{{ ref("mods/gd32", "Another processor: the GD32H737") }}.

**Writing your own.** Plugins are written in the C language and built on a computer with the project's **SDK** (software development kit: the
tools and files a writer needs). The project explains it on its page
[Writing a Plugin](https://github.com/bve/OpenOSC/wiki/Writing-a-Plugin) and in `docs/PLUGINS.md` with the firmware.

To use one, start with {{ ref("plugins/run", "Put a plugin on the instrument and run it") }}.
