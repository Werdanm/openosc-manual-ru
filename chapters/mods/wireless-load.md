{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (First-time USB installation; Wiring; ESP32-S3 SuperMini on the ZT703S and ZT706S); src:src/esp32/README.md (the table of release files; Build and install; Use from the instrument); src:src/esp32/main/ota/web_page.hpp (the two update buttons); src:src/esp32/main/ota/recovery.cpp (the name it answers at, the two minutes); release:v0.24.7 (both sides for the power-off); issue:779; src:src/esp32/main/network_identity.cpp (the password rule); src:src/esp32/main/portal_page.hpp (the Access point password form); src:src/application/companion/menu.cpp (the AP password row); src:include/openosc/companion/protocol.hpp (the default password); wiki:USB-and-Remote-Mode (the instrument's USB port is not isolated) !#}
{#! open: We have not loaded a Wireless Module. Both esptool forms below are the sources' own. They disagree on the esptool version and on the command's spelling, and we have run neither. !#}
{% if board.inside is defined %}**We have not loaded a module.**{% else %}**We have not opened a ZT-703S, and we have not loaded a module.** The project's status table says that both modules support both instruments (`wiki:Hardware-Mods`), and its release notes name a test of the C3 module on a ZT-703S. Nothing in the steps below depends on which instrument the module goes to.{% endif %} What follows is the project's own procedure, from its wiki and its README, written
out here so that the job needs neither of them. One file serves both instruments: the same image works on the ZT-703S and the
ZT-706S for a given chip (`src/esp32/README.md`, line 3). The chip decides which file you take.

**The one rule that matters most: load the module alone.** Load it by its own USB socket, before any wire from it goes
to the instrument. Nothing is soldered yet, and the instrument is not connected to anything. Once a wire joins the
module to the instrument, the module's USB socket must stay unplugged. The reason is in {{ ref("mods/wireless-first", "Why the module stays alone while its USB cable is in") }}.

### What you need

- A computer, and a USB data cable for the module (the wiki's words). A cable that carries power only does not show the
  module to the computer.
- Python 3.10 or newer, and the program **esptool**. It writes a file into the flash memory of the module's chip
  (`wiki:Mod-ESP32-C3-Wireless-Module`, step 3 of the first-time installation).
- The release file for your module's chip. Each release has two ZIP files, one per chip:
  `OpenOSC-ESP32-S3-v{{ version }}.zip` for the ESP32-S3 SuperMini, and `OpenOSC-ESP32-C3-v{{ version }}.zip` for the
  ESP32-C3 SuperMini (`src/esp32/README.md`, lines 5 to 8). Take the ZIP from the project's release page for
  v{{ version }}.
- The file inside that ZIP that is named for the first installation. For the S3 it is `esp32s3-addon-v{{ version }}.bin`;
  for the C3 it is `esp32c3-addon-v{{ version }}.bin` (`src/esp32/README.md`, lines 57 to 59). It holds the chip's
  bootloader, the partition table, the module's program and its Recovery. The other two files in the ZIP are for later
  updates, and you do not use them now (lines 60 and 61).

A module accepts only the application and Recovery files built for its own chip (`src/esp32/README.md`, line 10).

**Bring both sides to v{{ version }}.** Update the instrument first, with the `.OSC` file for your model from the same
release ({{ ref("install/updating", "Updating later") }}), and read its version under {{ menu("Settings", "Device", "About") }}.
Switching the instrument off sends the module to sleep only when both sides know how: an owner of a ZT-703S with an older
version on it found an ESP32-S3 still awake after the instrument was off, drawing about 0.06 A (issue 779).

### Enter the bootloader and write the file

The module starts in its normal program. To write a new one, it must first start in its **bootloader**: a small
program that waits for a computer and writes the file. Put it there with the module's two buttons:

1. Connect the module, alone, to the computer by its USB socket.
2. Hold **BOOT**. The wiki names the pin: **GPIO0** on the S3, **GPIO9** on the C3. A pin is one of the chip's
   connections, and GPIO means a pin that the program can switch on or off.
3. While BOOT is held, press and release **RESET**, then release **BOOT**.
4. Find the module's serial port: the wiki gives `/dev/ttyACM0` on Linux and `COM3` on Windows as examples
   (`wiki:Mod-ESP32-C3-Wireless-Module`, First-time USB installation). Use the one your computer shows for the module.
5. Run esptool with the file, as below. It writes the file at address `0x0`, which is the start of the flash memory.

The sources give two forms of the command, for two versions of esptool. Take the first: it installs its own esptool, so
nothing else on the computer matters.

**Form 1, the wiki's (esptool 5).** Run it in the folder that holds the file. The first two lines install esptool in a
folder of its own. This is the form for an **ESP32-S3**, on Linux, with your module's port in place of `/dev/ttyACM0`:

```
python3 -m venv .venv
.venv/bin/python -m pip install "esptool>=5,<6"
.venv/bin/python -m esptool --chip esp32s3 --port /dev/ttyACM0 \
  --before no-reset write-flash 0x0 "esp32s3-addon-v{{ version }}.bin"
```

In the PowerShell of Windows, with your port in place of `COM3`:

```
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install "esptool>=5,<6"
.\.venv\Scripts\python.exe -m esptool --chip esp32s3 --port COM3 `
  --before no-reset write-flash 0x0 "esp32s3-addon-v{{ version }}.bin"
```

The last command of each block is printed on two lines. The mark at the end of its first line, a backslash on Linux and a
backtick in PowerShell, says that the command goes on: type it, with nothing after it, or leave it out and type the whole
command as one line. For an ESP32-C3, write `esp32c3` in both places of that command: after `--chip` and in the file's
name. The wiki prints these blocks for the C3, and for the S3 it says to use `--chip esp32s3` and the S3's file at `0x0`:
we put the two together.

**Form 2, the README's**, if you have esptool 4.x already. We put the release file's name in it:

```
esptool.py --chip esp32s3 --port <port> write_flash 0x0 esp32s3-addon-v{{ version }}.bin
```

For the C3 the README's command is the same with `--chip esp32c3` and `esp32c3-addon-v{{ version }}.bin`
(`src/esp32/README.md`, lines 67 to 70).

Both forms write the complete initial image. You do not set the flash mode yourself: the file already names it, DIO at
80 MHz with a 4 MiB flash size (`src/esp32/README.md`, line 72).

When esptool has finished and verified the file, release BOOT if it is still held, and press RESET briefly. The module
may now go to sleep and disappear from the computer until the instrument wakes it (`wiki:Mod-ESP32-C3-Wireless-Module`,
step 4).

Then test it, before any soldering: {{ ref("mods/wireless-first", "The module's first start, on its own") }}.

### Updating a fitted module {.checks}

A module that is already wired is updated over Wi-Fi, never by its USB socket. It holds two programs: its application, and
a **Recovery** of its own, which writes a new application. That is not the instrument's Recovery. Use the two files from
the ZIP for your module's chip, and keep this order:

1. Switch the instrument on and leave it on. Open the module's web page, then **ESP32-C3 Update** or **ESP32-S3 Update**.
2. Beside **Update Recovery**, choose the file with `addon-recovery` in its name and press the button. Wait until the page
   says **Recovery verified and installed.**
3. Beside **Update module app**, choose the file with `addon-app` in its name and press the button. The module restarts.
   Keep the browser tab open until the page comes back.
4. Only now change the module's name, if you want to ({{ ref("settings/wireless-module", "Wireless Module") }}).

Meanwhile the instrument can show {{ says("Companion link timed out") }}. Choose {{ says("Power") }} in
{{ menu("Settings", "Wireless Module") }} once the page is back.

The order matters because a Recovery from before the hostname setting answers at `openosc.local` only. If you
changed the name while the old Recovery was still in the module, the page waits at the new name and then says **Recovery did not answer.** Open `http://openosc.local/`, or the
module's IPv4 address, and send the application file there. If you do nothing, the module goes back to the application it
has after two minutes. We have not done any of this.
