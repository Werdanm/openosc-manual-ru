{#! sources: release:v0.23.32; src:src/storage/volume_guard.cpp; src:src/storage/block_journal.cpp (which drives keep saved copies); src:src/application/storage_check.cpp; src:src/application/main.cpp; src:src/application/controller.cpp (the notices); src:src/recovery/controller.cpp; release:v0.24.4; src:src/storage/volume_checkpoint.cpp (the folder's name); src:src/data/fat_file.cpp (when a file being written is synced); src:src/storage/fat/directories.cpp; src:src/storage/fat/repair.cpp; src:src/recovery/fat_screens.cpp; src:src/recovery/fat_actions.cpp; wiki:Recovery; release:v0.24.5; issue:463 !#}
The {{ board.label }} keeps its settings, its saved pictures and waveforms, and the fonts of other languages on a small
drive of its own. When OpenOSC finds that the drive's record of which files are where is damaged, it stops writing to it,
so that a damaged record is not made worse. The drive is then **read-only**: what can still be read stays there, and nothing
new is saved. Or the damage has been done already, and files you had are no longer listed.

::: {.callout .jargon}
The **file system** is that record. **FAT** is the kind this instrument uses, and its **root directory** is the list at the
top of the drive, from which every folder is found.
:::

### How it shows

- At switch-on the screen says {{ says("Disk read-only. Run Check FAT in Recovery") }}. Settings you change are not kept, and
  the notice comes back while changes wait to be saved.
- In Recovery the menu reads {{ says("USB READ ONLY. CHECK FAT") }}, and your computer can read the drive but not write to
  it. A choice that would have to write answers {{ says("DISK READ ONLY") }}, {{ says("RUN CHECK FAT") }}.
- The `openosc` folder or files in it are gone, the settings are back at their first values, or an instrument set to
  another language starts in English.

The factory calibration is not on this drive. It is stored inside the processor, so none of this touches it.

### Why it happens

A **bootloader** is the small program that runs first at switch-on. The instrument's factory bootloader writes the drive's
name, `FLASH`, into the root directory at every start, even when the name has not changed. The memory is erased a block at
a time before it is written. If the power drops after the erasing and before the writing is finished, that block of the list
is blank, and the whole `openosc` folder can vanish with it.

We have seen this pattern once, on one of our own ZT-706S: the first block of the root directory was blank, and the folders
that the factory software makes had been made again further down. An interrupted write would explain it, but we did not make it happen again. {{ ref("install/empty-drive", "If the drive looks empty") }} describes another fault of the
factory's: new units whose drive was never completely written.

Power lost while the meter or the Recorder writes a file can lock the drive too: the drive then holds more for that file
than the size it recorded. Version {{ version }} records the size sooner, so this is less likely than before, and its
Recovery can repair such a drive. An older Recovery cannot.

### What protects your files

Before it writes anything, OpenOSC checks the whole file system, both when the firmware starts and in Recovery. How much it
can then do depends on how the drive was made:

- A drive made by Recovery's {{ says("FORMAT EXTERNAL DISK") }} also keeps two saved copies of the root directory and of
  chosen files, the settings and calibration files among them. From such a copy OpenOSC can put back one damaged block, if
  the copy was made before the damage and the drive checks out with it.
- A drive in the factory's layout has no copies. There the protection is that nothing is written while the check fails.

On a drive with copies, OpenOSC can also put a slightly damaged name of the `openosc` folder right. If a worn spot in the
memory chip keeps a copy from being written, the drive stays writable, without this putting back.

Making the copies takes time: the first start, and the first restart after settings were saved, can be noticeably slower,
most of all with a language font pack. Leave the power on until the instrument has started, and do not start it on a nearly
flat battery.

### What to do

1. **Copy first.** Take every lead off the circuit ({{ ref("safety/usb-not-isolated#before-cable", "What to do") }}). Start
   Recovery (hold {{ key("F2") }} while the instrument starts), connect the cable and copy every file you can still read to your
   computer. If a file you cannot replace will not copy, stop, choose nothing that writes, and ask in the project's
   [Discussions](https://github.com/bve/OpenOSC/discussions).
2. Eject the drive.
3. In the Recovery you have, choose {{ says("CHECK / REPAIR FAT") }}. The check only reads. Its report says one of these:
   - {{ says("CLEAN") }}: press {{ key("MENU") }}, and go on with step 6.
   - {{ says("REPAIR AVAILABLE") }}: press {{ key("MENU") }} and read the question before you confirm. A repair writes to the
     drive, and frees what nothing lists any more. If the question also shows {{ says("FILES CUT TO RECORDED SIZE:") }} with a
     number, that many files hold more than their recorded size. The rest of each, the data written last, is freed. It is not in
     your copy on the computer either, so it is lost.
   - {{ says("FAT COPY RESTORE AVAILABLE") }}: the drive keeps two copies of its table of used space, and Recovery can put the
     damaged one right from the other. Press {{ key("MENU") }}, confirm, and read the report that follows.
   - {{ says("REPAIR ON PC REQUIRED") }}: Recovery cannot tell which part of the record is right. Press {{ key("MENU") }}. If it
     asks {{ says("ALLOW REPAIR ON PC?") }}, go on with
     {{ ref("troubleshooting/repair-on-computer", "Repair the drive on a computer") }}. If the menu comes back, your Recovery is
     an older one: go on with step 4.

   {{ ref("install/empty-drive", "First, try the repair") }} has the keys of the first three.
4. **Only when step 3 sends you here:** update Recovery
   ({{ ref("install/updating", "When Recovery needs updating too") }}) and run the check again. An older one can send you to a
   format, which erases everything, for a drive that the one of {{ version }} repairs. The update writes to the drive: the
   factory's update mode does not know OpenOSC's lock. If the drive does not take the file, repair it on a computer
   first: {{ ref("troubleshooting/repair-on-computer", "If Recovery is older, or not installed") }}.
5. If a repair ends with {{ says("DISK REMAINS READ ONLY") }}, run the check again and follow its report. If neither
   Recovery nor the computer gets it to {{ says("CLEAN") }}, or every check ends with {{ says("FAT CHECK FAILED") }}, what is
   left is the format, which **erases every file**, the font pack too:
   {{ ref("troubleshooting/recovery-screens#format", "Formatting") }}.
6. When the drive is whole again, copy back the files that are missing. For a language other than English, after a format,
   install the firmware file of your language again, the localised `.OSC`, as in
   {{ ref("install/updating", "Updating later") }}.
