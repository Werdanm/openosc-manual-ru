{#! sources: wiki:SCPI-Reference; wiki:Third-Party-Applications; docs/SCPI_DESKTOP.md; src:src/scpi/common.cpp; src:src/scpi/system.cpp; src:src/scpi/errors.cpp (the queue of eight, the text of 0); src:src/usb/instrument/class.cpp (the speed of the serial port is stored and not used); src:include/openosc/storage/layout.hpp (the folders); src:src/application/shutdown.cpp (the restart ends every background file user first); the four tables of every command (read from the source by tools/scpi.py) !#}
This section shows how to send a first command by hand and what a few others look like, points to the four sections whose tables list every command this release of the firmware answers, and lists the programs that other people have made to drive the instrument. How a computer connects is in {{ ref("computer/remote", "How the computer connects") }}.

### The first command, in a terminal program

A **terminal program** sends what you type to a serial port and shows what comes back. Any one will do.

1. Take every lead off the circuit ({{ ref("safety/usb-not-isolated#before-cable", "What to do") }}), then plug the cable in. The
   USB controller row must not be on Disabled
   ({{ ref("computer/usb-modes", "USB modes") }}).
2. Find the instrument's port on the computer. Windows lists it as COM and a number, in Device Manager under Ports. Linux
   calls it `/dev/ttyACM0` or a higher number, macOS `/dev/cu.usbmodem` and more characters. If there are several, it is the
   one that goes when you pull the cable out.
3. Open that port in the terminal program. The speed you choose there does not matter.
4. Set the program to send a line feed (LF), or a carriage return and a line feed (CR+LF), when you press Enter. That is
   how a command line ends.
5. Type `*IDN?` and press Enter. One line comes back that begins with `OpenOSC`. If nothing comes, check step 4 first, then the
   port.

Always test with a query, a command with a question mark: it has to answer. A command that sets something is silent when it
succeeds. To see whether it was taken, send `SYST:ERR?`: `0,"No error"` means that it was. A number below zero names an error;
ask again until the answer is `0`, because up to eight can wait there. We have not tried this on an instrument.

### Some commands

A few of the commands in the project's reference show how the language reads:

- `*IDN?` asks for the instrument's identity.
- `SYST:CAP?` lists what the instrument is and can do.
- `SYST:REM ON` and `SYST:REM OFF` enter and leave Remote.
- `DISP:DATA?` returns the screen as a bitmap block of 320 by 240 pixels.
- `SYST:REC` closes the files and restarts the instrument into {{ ref("install/recovery", "Recovery") }}, where its storage shows as a drive. Take every lead off the circuit first, the generator's signal lead before the others.
- `MMEM:CAT? "CAPTURES"` lists the saved waveforms, `MMEM:CAT? "SCREENSHOTS"` the screenshots. The name in the quotation marks is
  a folder's: {{ ref("files", "Screenshots and saved data") }} says what each holds.
- `MMEM:DATA? "CAPTURES/NAME"` downloads one waveform file, and `MMEM:DATA? "SCREENSHOTS/NAME"` one screenshot: the folder that
  you listed, a slash, and a name from its list in place of `NAME`.

The commands that this release of the firmware answers are listed in four sections, each read from the firmware's source:
{{ ref("computer/remote-system", "Remote commands: system, status, files and menus") }},
{{ ref("computer/remote-scope", "Remote commands: the oscilloscope") }},
{{ ref("computer/remote-meter-generator", "Remote commands: the multimeter and the generator") }} and
{{ ref("computer/remote-decoder", "Remote commands: the decoder") }}.

### Programs that work with the instrument

The following programs are made by other people. The project lists them and links to their pages.

- **OpenOSC Panel** by Fyfar: controls the oscilloscope, the multimeter and the generator from a browser over USB, with Bode
  sweeps and multimeter logging. It needs a supported desktop browser and OpenOSC 0.21.4 or later.
- **zoyi_gui** by fletto2: a desktop app for Windows, macOS and Linux, with a live oscilloscope view, measurements and panels
  for the multimeter and generator. It needs OpenOSC 0.21.9 or later.
- **OpenOSC Panel Desktop** by HakDavid: a wrapper around the panel, with test builds for Windows, Linux and macOS. The project describes its device communication as awaiting hardware tests.
- **QtDMM**: plots and logs multimeter readings from the ZT-703S in multimeter mode.
- **ngscopeclient**: oscilloscope acquisition, analysis and decoding on Linux, over USBTMC.
- **OpenOSC** for iPhone and iPad: live waveforms, the oscilloscope, multimeter and generator controls, and export of
  measurements. It needs iOS or iPadOS 17 or later, and for live use a Wireless Module on the same Wi-Fi network.
- **OpenOSC Android** by smokkelaar: the same controls with Bode sweeps and decoding, on Android 8.0 or later, over a USB
  cable or the Wireless Module. The project calls it experimental: most of it awaits tests on hardware.
- **OpenOSC skill for Claude Code** by randomodbuild: lets Claude, an AI assistant for programmers, log readings, capture
  waveforms and set the generator over Wi-Fi or USB. The project calls it experimental.

For the CSV files that the instrument saves from the multimeter and the Recorder, the project also lists **OpenOSC Log Viewer**
by Nikonist, which plots them on Windows.

The **Wireless Module**, an optional add-on for either model, provides SCPI over Wi-Fi or Bluetooth LE, and a browser
file manager: see {{ ref("settings/wireless-module", "Wireless Module") }}.

For the saved files that a program can download, see {{ ref("files", "Screenshots and saved data") }}.
