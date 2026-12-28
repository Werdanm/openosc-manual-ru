{#! fingerprint: 605aa2721941738f !#}
{#! open: Settings, Plugins: we have not run a plugin on an instrument, and our emulator and screen test have no plugin engine. Described from src/application/instruments/plugins.cpp and src/ui/editors/plugin_properties.cpp. !#}
{#! sources: wiki:Plugins; src:src/ui/settings/catalog.cpp; src:src/application/settings/actions.cpp; src:src/application/instruments/plugins.cpp; src:src/ui/editors/plugin_properties.cpp; src:src/plugin/catalog.cpp !#}
Opens the panel for **plugins**: small programs, one to a file, that somebody wrote to add one thing to the instrument.

**When to use it.** When you have copied a plugin file onto the instrument and want to run it, see its result, change its
settings or stop it.

1. Open {{ menu("Settings", "Plugins") }}. It is the last row before {{ says("Back") }}.

The panel has the title {{ says("Plugins") }}. Its first row is {{ says("File") }}. The other rows appear after you choose
a file. Opening the panel for the first time makes the folder for the files, `/openosc/PLUGINS`. {{ key("F4") }} leads back to Settings.

{{ ref("plugins/run", "Put a plugin on the instrument and run it") }} takes you through one, step by step.
