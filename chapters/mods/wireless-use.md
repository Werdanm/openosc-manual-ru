{#! sources: src:src/esp32/README.md (line 79: the password; lines 78 to 84; Web interface language; the transports; Bluetooth LE); src:include/openosc/companion/protocol.hpp (the default password); src:src/esp32/main/network_identity.cpp (the password rule); src:src/esp32/main/sleep_timer.hpp (the two minutes); src:src/application/companion/link.cpp (powerOff); wiki:Mod-ESP32-C3-Wireless-Module (Connect from the instrument); release:v0.24.7 (the Panel's version) !#}
{#! open: The module's web page, its password and its sleep: from the README and the module's source; we have not run a module. !#}
This is about a module that is fitted and answers the instrument. We have not run one: what follows is the project's, from the module's README and its source.

### Change the password at once

After the full image, the module's network has the password **12345678** (`src/esp32/README.md`, line 79). Anyone who can join
the network can reach the web page, which opens without a login. Change it as soon as the module runs in the instrument, before you
use the network for anything else. The new password has 8 to 63 characters, and the steps are in
{{ ref("settings/wireless-module#reach", "Who can reach it") }}.

### What the module's web page offers

The page can be read in English, German, Spanish, French, Italian, Russian, Ukrainian or Simplified Chinese: choose in
its header, and the module keeps the choice. The module's
files carry **OpenOSC Panel** 0.58.1, a page that controls the instrument: turn on
{{ says("Wi-Fi SCPI") }} under {{ says("Wi-Fi options") }} on the instrument, then open **OpenOSC Panel** in the web
page. The Panel follows the language you chose in the web page, unless you pick another with its own globe button. It fetches a translation
from the internet once, so on the module's own network it can stay in English. Your own programs reach the remote commands at TCP port 5025 of the {{ says("IPv4 address") }}.

**Bluetooth LE** stays off until you turn it on under {{ says("Bluetooth") }}, and the module keeps that choice too.
Pairing asks for the {{ says("BLE PIN") }}.

### Sleep and waking

Wired to the instrument, the module sleeps when it is idle. {{ says("Sleep when idle") }} offers {{ says("Never") }}, 1, 5, 15 or 30
minutes, and the default is 15 minutes. The countdown starts again after the last client disconnects, or after an action in the
Wireless Module menu. A device joined to its network, a Bluetooth LE link, or an open SCPI or web connection keeps it awake
(`src/esp32/README.md`, line 82). To wake it, choose {{ says("Power") }} in {{ menu("Settings", "Wireless Module") }}.

Two things end that at once. The instrument, when you switch it off, asks the module to sleep. And a module that has
heard nothing from the instrument for two minutes sleeps by itself, whatever the setting says and whoever is joined to
it. Only its Development Mode, or an update in progress, keeps it awake.
