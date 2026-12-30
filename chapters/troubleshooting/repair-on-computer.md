{#! sources: src:src/recovery/controller.cpp; src:src/recovery/fat_screens.cpp; src:src/recovery/fat_actions.cpp; src:src/usb/msc_storage.cpp (the names the computer reads, and when it may write); src:src/usb/device.cpp (when the drive leaves the computer); wiki:Recovery; release:v0.24.5; issue:298 (chkdsk on a ZT-703S; our two ZT-706S repaired from Linux, one of them in the factory's update mode); issue:744 (the lock of an older Recovery); web:Microsoft Learn, chkdsk; web:fsck.fat 4.2, its manual page, and our trials of it on copies of our ZT-706S' drives, 2026-12-28 !#}
Recovery cannot mend every kind of damage to the instrument's drive. The computer's own program for checking drives can then try.
Come here when Recovery's check says {{ says("REPAIR ON PC REQUIRED") }}, or when a damaged drive takes no new file.
{{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }} says what comes before.

You need a Windows or a Linux computer: the instrument names a command for these two only, and we give none for a Mac. If you
have only a Mac, borrow one of these, or format: {{ ref("troubleshooting/recovery-screens#format", "Formatting") }}.

### Before you begin

1. Take every lead off the circuit before a cable goes in: {{ ref("safety/usb-not-isolated#before-cable", "What to do") }}.
2. The repair **writes to the drive**, and may cut or remove damaged files. So first copy every file you can still read to the
   computer. If one you cannot replace will not copy, stop, and ask in the project's
   [Discussions](https://github.com/bve/OpenOSC/discussions).
3. Eject every other USB stick, and unplug it.

::: {.callout .safety}
The command repairs the drive you name. A wrong letter or name changes **another disk of your computer**.
Do not go on until you know which drive is the instrument's. If Windows offers to format a drive, choose **Cancel**.
:::

### Allow it in Recovery, and find the drive

1. Eject the instrument's drive if the computer shows it, and leave the cable in. In Recovery choose
   {{ says("CHECK / REPAIR FAT") }} and press {{ key("MENU") }}. If it asks {{ says("DISCONNECT USB DISK?") }}, the computer
   still has the drive: press {{ key("F2") }}, eject it, and choose the item again.
2. Under {{ says("REPAIR ON PC REQUIRED") }}, press {{ key("MENU") }} again. The question is
   {{ says("ALLOW REPAIR ON PC?") }}. **PC** means your computer. The screen warns that
   {{ says("THE PC CAN WRITE TO THE DAMAGED USB DISK.") }}, and names the commands:
   {{ says("WINDOWS: CHKDSK X: /F   LINUX: FSCK.FAT") }}. If the menu comes back instead, your Recovery is an older one:
   {{ ref("troubleshooting/read-only", "What to do") }} says when to update it.
3. While the question stands, the computer does not have the instrument's drive. See now what it lists without it: on
   Windows, the letters in File Explorer under **This PC**; on Linux, the names that
   `lsblk -o NAME,VENDOR,MODEL,SIZE,MOUNTPOINT` prints in a terminal.
4. Press {{ key("F3") }} to allow it. The menu comes back with
   {{ says("USB WRITABLE FOR REPAIR ON PC") }}, and the computer gets the drive again. Look at the same list: the drive that
   has been added is the instrument's. It holds some megabytes, never gigabytes. If nothing was added, stop: do not guess.

Until Recovery takes the drive back, put no files on it, and choose nothing on the instrument.

### If Recovery is older, or not installed

An older Recovery does not ask that question. If the drive does not take the file of a newer one either, do *Before you begin*,
then this:

1. Eject the drive, unplug the cable, and look at the computer's list as in step 3 above.
2. If Recovery's menu says {{ says("USB DISK AVAILABLE") }}, the computer can write to the drive there: stay in it. If it says
   {{ says("USB READ ONLY. CHECK FAT") }}, or if there is no Recovery, use the factory's update mode: switch the instrument off,
   hold {{ key("F1") }} while you switch on, and let go at {{ says("USB: Disk Driver") }}.
3. Plug the cable in and look at the list again: the drive that has been added is the instrument's. If nothing was added, stop.
4. Do the part for your computer below. Under Recovery, go on with *Let OpenOSC check it*. In the update mode, first unplug the
   cable, switch off and install Recovery: {{ ref("install/recovery", "Step 1: install Recovery") }}. If the drive still does
   not take the file, what is left is a format: with the Recovery you have, or, without one, from the factory firmware, as that
   section says.

### On Windows

1. Note the letter that was added, for example `E:`. Below, type it in place of `X`.
2. Press the Windows key, type `cmd`, right-click **Command Prompt** and choose **Run as administrator**.
3. Type `chkdsk X: /F`, with your letter, and press Enter.
   - If it says that the drive is in use, close the windows and files that use it. If it offers to dismount the drive, answer
     `Y`. If it offers to check it when Windows next starts, answer `N` and type the command again.
   - If it asks whether to convert lost chains to files, `Y` keeps these loose pieces as files whose names end in `.chk`, and
     `N` drops them. If you do not see them later, type `X:\FOUND.000`, with your letter, in the address line of File
     Explorer: that folder is hidden.
   - If it says that it is not available for RAW drives, it cannot help, and has written nothing.
4. Wait until it has finished. Right-click the drive in File Explorer, choose **Eject**, and wait until Windows says you can
   remove it.

### On Linux

1. Read the line that was added. In Recovery it says `OpenOSC` under VENDOR and `Recovery Flash` under MODEL; if not, stop. In
   the update mode it says something else. Note the name, for example `sdb`, and type it below in place of `sdX`. If a line
   under it names a part, such as `sdb1`, type that in place of `sdX1`. If there is none, as on a drive that Recovery formatted,
   leave out the `1`.
2. If MOUNTPOINT shows a folder for it, **unmount** it, which means that Linux stops using its files: `sudo umount /dev/sdX1`.
   Run `lsblk` again: the folder must be gone before you go on. Do not eject the drive yet.
3. Run `sudo fsck.fat -a /dev/sdX1`. It asks nothing, and takes the way that destroys least. If the command is missing, install
   the package `dosfstools`. If it says `Logical sector size is zero`, you left out the `1` of a drive that has a part.
4. Look for the line `*** Filesystem was changed ***`.
   - While it appears, run the same command again: one round may not mend everything.
   - If it did not appear even the first time, nothing was written. Run `sudo fsck.fat /dev/sdX1`, without `-a`, and answer
     each question with `1`, also the last one, whether to write the changes. Repeat this until it asks nothing.
5. Run `sudo eject /dev/sdX`, with the name of the whole drive, and wait for it to finish.

### Let OpenOSC check it {.checks}

1. When the computer has ejected the drive, choose {{ says("CHECK / REPAIR FAT") }} and press {{ key("MENU") }}. This also
   ends the computer's permission to write. If it asks {{ says("DISCONNECT USB DISK?") }}, do as in step 1 of
   *Allow it in Recovery*.
2. Read the report:
   - {{ says("CLEAN") }}: press {{ key("MENU") }}. The menu reads {{ says("USB DISK AVAILABLE") }}, and the drive can be
     written again. The computer's program may have left loose pieces, `.chk` files from Windows or `.REC` files from Linux:
     copy them to your computer and delete them from the drive, for they take up its room. Then copy back what is missing.
   - {{ says("REPAIR AVAILABLE") }} or {{ says("FAT COPY RESTORE AVAILABLE") }}: no computer is needed any more. Recovery can do
     the rest: {{ ref("troubleshooting/read-only", "What to do") }}.
   - {{ says("REPAIR ON PC REQUIRED") }} still: if the computer's program stopped early, run it once more. If it had finished,
     first copy those loose pieces to your computer: they are not in the copy you made at the start. Then what is left is the
     format: {{ ref("troubleshooting/recovery-screens#format", "Formatting") }}.

What we know of it: two rounds of `fsck.fat` mended the drive of one of our own ZT-706S, under an older Recovery. In the update
mode we repaired another one's drive with a program of our own, which is in issue 298 of the project, and it then took the
Recovery file; we have not run `fsck.fat` in that mode. We have not seen {{ says("ALLOW REPAIR ON PC?") }} on an instrument, nor
run `chkdsk`: in issue 298 an owner of a ZT-703S reports that it mended theirs.

We also tried `fsck.fat` on damaged copies of our drives. `-a` mended a file cut short and two files that shared their data. On a
new ZT-706S's drive it wrote nothing, and the command without `-a` mended it. A drive whose tables had never been written could
not be mended: that one needs the format.
