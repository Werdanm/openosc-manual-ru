{#! sources: release:v0.23.32; src:src/storage/volume_guard.cpp; src:src/storage/block_journal.cpp (which drives keep saved copies); src:src/application/storage_check.cpp; src:src/application/main.cpp; src:src/application/controller.cpp (the notices); src:src/recovery/controller.cpp; release:v0.24.4; src:src/storage/volume_checkpoint.cpp (the folder's name); src:src/data/fat_file.cpp (when a file being written is synced); src:src/storage/fat/directories.cpp; src:src/storage/fat/repair.cpp; src:src/recovery/fat_screens.cpp; src:src/recovery/fat_actions.cpp; wiki:Recovery; release:v0.24.5; issue:463; src:src/usb/msc_storage.cpp (the names the computer reads); src:src/usb/device.cpp (when the drive leaves the computer); web:Microsoft Learn, chkdsk; web:fsck.fat 4.2, its manual page !#}
{#! open: We have not met the read-only state on an instrument of ours, nor watched a saved copy being put back. The notices and Recovery's lines are the firmware's literals. The damage we did see, once, was on one ZT-706S before this protection existed; we did not reproduce its second step (the factory folders made again). We have not tried the repair on a computer either, with Windows' program or Linux's. !#}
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
that the factory software makes had been made again further down. An interrupted write of that kind would explain it, but we
did not make it happen again. {{ ref("install/empty-drive", "If the drive looks empty") }} describes another fault of the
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

On a drive with copies, OpenOSC can also put the name of the `openosc` folder right, if an interrupted write damaged it only
slightly.

If a worn spot in the memory chip keeps a copy from being written, the drive stays writable all the same. What you may lose
is only this putting back.

Making the copies takes time: the first start, and the first restart after settings were saved, can be noticeably slower,
most of all with a language font pack. Leave the power on until the instrument has started. Do not switch it off, or start
it on a nearly flat battery, in the first moments of a start.

### What to do

1. **Copy first.** Start Recovery (hold {{ key("F2") }} while the instrument starts), connect the cable and copy every file
   you can still read to your computer. If a file you cannot replace will not copy, stop, choose nothing that writes, and
   ask in the project's [Discussions](https://github.com/bve/OpenOSC/discussions).
2. Eject the drive.
3. If your Recovery is older than {{ version }}, or you do not know, update it now
   ({{ ref("install/updating", "When Recovery needs updating too") }}). This writes to the drive: the lock is OpenOSC's own,
   and the factory's update mode does not know it. An older Recovery can send you to the format, which erases everything,
   for a drive that this one repairs, and it does not let a computer write to a damaged drive. If the drive is too damaged
   to take the new Recovery, the format of step 6 is what the older one has left.
4. In Recovery choose {{ says("CHECK / REPAIR FAT") }}. The check only reads. Read the report before you
   confirm a repair: a repair writes to the drive, and frees what nothing lists any more. If the question also shows
   {{ says("FILES CUT TO RECORDED SIZE:") }} with a number, that many files hold more than their recorded size. The repair
   keeps each file up to that size and frees the rest, the data written last. Your copy on the
   computer ends at the recorded size too, so that data is lost.
   {{ ref("install/empty-drive", "If the drive looks empty") }} takes you through the report, one choice at a time.
5. If the report says {{ says("REPAIR ON PC REQUIRED") }}, Recovery cannot mend the damage itself, because it cannot tell
   which part of the record is right. A computer can try: {{ ref("troubleshooting/read-only", "Repair on a computer") }},
   below. If the report says {{ says("FAT COPY RESTORE AVAILABLE") }} instead, no computer is needed: the drive keeps two
   copies of its table of used space, and Recovery can put the damaged one right from the other.
6. If the repair ends with {{ says("DISK REMAINS READ ONLY") }}, run the check again and follow its report. If neither
   Recovery nor the computer gets it to {{ says("CLEAN") }}, or every check ends with {{ says("FAT CHECK FAILED") }}, so that
   no repair is offered, what is left is the format:
   {{ says("FORMAT EXTERNAL DISK") }} makes a new drive and **erases every file**, the font pack too. Its steps are in
   {{ ref("troubleshooting/recovery-screens#format", "Formatting") }}.
7. When the drive is whole again, copy back the files that are missing. For a language other than English, after a format,
   install the firmware file of your language again, the localised `.OSC`, as in
   {{ ref("install/updating", "Updating later") }}.

### Repair on a computer

Here the computer's own program for checking drives mends the record. For that, Recovery lets the computer write to the
damaged drive. Then OpenOSC checks the result itself. This **writes to the drive**, and the computer's program may cut or
remove damaged files. So copy first, as in step 1 under *What to do*, and stop where that step says to stop.

You need a Windows or a Linux computer. The instrument names a command for these two and none for a Mac, and we give
none.

::: {.callout .safety}
The command repairs the drive you name, whichever it is. A wrong letter or name changes **another disk of your computer**.
Do not go on until you know which drive is the instrument's.
:::

**Allow it, and find the drive.**

1. Eject and unplug other USB sticks. Eject the instrument's drive if the computer shows it, and leave the cable in. In Recovery
   choose {{ says("CHECK / REPAIR FAT") }} and press {{ key("MENU") }}. If it asks {{ says("DISCONNECT USB DISK?") }},
   press {{ key("F3") }}: the computer cannot write to the drive at this point, so nothing is lost.
2. Under {{ says("REPAIR ON PC REQUIRED") }}, press {{ key("MENU") }} again. The question is
   {{ says("ALLOW REPAIR ON PC?") }}. **PC** means your computer. The screen says
   {{ says("THE PC CAN WRITE TO THE DAMAGED USB DISK.") }}, {{ says("COPY YOUR FILES TO THE PC FIRST.") }},
   {{ says("WINDOWS: CHKDSK X: /F   LINUX: FSCK.FAT") }} and {{ says("OPENOSC CHECKS THE DISK AGAIN AFTERWARDS.") }}
   If the menu comes back instead of the question, your Recovery is an older one: do step 3 under *What to do* first.
3. While the question stands, the computer does not have the instrument's drive. See now what it lists without it: on
   Windows, the letters in File Explorer under **This PC**; on Linux, the names that
   `lsblk -o NAME,VENDOR,MODEL,SIZE,MOUNTPOINT` prints in a terminal.
4. Press {{ key("F3") }} to allow it, or {{ key("F2") }} to cancel. The menu comes back with
   {{ says("USB WRITABLE FOR REPAIR ON PC") }}, and the computer gets the drive again. Look at the same list: the drive that
   has been added is the instrument's. It holds only some megabytes.

From now until Recovery takes the drive back, the computer can write to it. Use that for the repair alone: put no files on the
drive, and choose nothing on the instrument.

**On Windows.**

1. Note the letter that was added, for example `E:`. If Windows offers to format the drive, choose **Cancel**.
2. Press the Windows key, type `cmd`, right-click **Command Prompt** and choose **Run as administrator**.
3. Type `chkdsk E: /F`, with your drive's letter in place of `E`, and press Enter.
   - If it says that the drive is in use, close the windows and files that use it. If it offers to dismount the drive, answer
     `Y`. If it offers to check it when Windows next starts, answer `N` and type the command again.
   - If it asks whether to convert lost chains to files, `Y` keeps these loose pieces as files whose names end in `.chk`, and
     `N` drops them.
4. Wait until it has finished. Right-click the drive in File Explorer, choose **Eject**, and wait until Windows says you can
   remove it.

**On Linux.**

1. Read the line that was added: it says `OpenOSC` under VENDOR and `Recovery Flash` under MODEL. Note its name, for example
   `sdb`. If no line says so, stop: do not guess. If a line under it names a part, such as `sdb1`, use that name in steps 2
   and 3.
2. If MOUNTPOINT shows a folder for it, **unmount** it, which means that Linux stops using its files:
   `sudo umount /dev/sdb`, with your name in place of `sdb`. Run `lsblk` again: the folder must be gone before you go on. Do
   not eject the drive yet.
3. Run `sudo fsck.fat /dev/sdb`, with your name again. It asks with numbered answers, and asks once more before it writes. If
   you do not know an answer, type `q`, then `1` to quit, and run `sudo fsck.fat -a /dev/sdb` instead: it asks nothing, writes,
   and takes the way that destroys least. If the command is missing, install the package `dosfstools`.
4. Run `sudo eject /dev/sdb`, with the name of the whole drive, without a number at its end. Wait for it to finish.

**Let OpenOSC check it.**

1. When the computer has ejected the drive, choose {{ says("CHECK / REPAIR FAT") }} and press {{ key("MENU") }}. This also
   ends the computer's permission to write. If it asks {{ says("DISCONNECT USB DISK?") }}, the computer still has the drive:
   press {{ key("F2") }}, eject it, and choose the item again.
2. {{ says("CLEAN") }}: press {{ key("MENU") }}. The menu reads {{ says("USB DISK AVAILABLE") }}, and the drive can be
   written again. Go on with step 7 under *What to do*.
3. {{ says("REPAIR AVAILABLE") }}: go on with step 4 under *What to do*.
4. {{ says("REPAIR ON PC REQUIRED") }} still: if the computer's program stopped early or wrote nothing, allow it and run it
   once more. If it had finished, first copy to your computer anything that its program brought back, such as files
   whose names end in `.chk`: they are not in the copy you made at the start. Then go to the format, step 6 under
   *What to do*.
5. {{ says("FAT COPY RESTORE AVAILABLE") }}: no computer is needed any more. Go on with step 5 under *What to do*.

We have not tried these steps on a read-only instrument.
