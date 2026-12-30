{#! sources: wiki:Mod-Battery-Charger (the project's page, which calls itself work in progress); wiki:Hardware-Mods; board:inside (charger: marking 4086B, where, photograph 4031; ZT-706S only); src:include/openosc/power/battery.hpp:30-31 (FullMv 4200, TopMv 4120); web:Micro One (Nanjing Micro One Electronics), the list of its Li-ion charger parts, https://www.microne.com.cn/en/li-ion-battery-charger, read 2026-12-09 by editor-4 (ME4086A at 4.2 V; no ME4086B); web:Micro One (Microne), "ME4086, 24V Input Voltage Switch Mode Battery Charger", version V03, a distributor's copy at onwaytech.com reached through the wiki's link, read 2026-12-10 by senior-b (page 2: the typical circuit for ME4086A/B; page 4: the pin assignment and the charge current; page 6: the charge voltage ranges); reference/specifications (DC volts near 4.6 V); zoyi:battery charging (ZT-706S and ZT-703S manuals, page 29, PDF p33) !#}
{% if board.inside is defined %}This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.{% else %}This is work on the board, for a change you have decided to make. Work on a board out of curiosity can upset the instrument's calibration, and a slip can add a fault that was not there.{% endif +%}

This is the work of {{ ref("mods/charger", "A charger that stops at 4.2 V") }}: the change itself and the check afterwards. We have not made it on any instrument.

### Hazards, and how the work is done

- **The cell comes out first.** A soldering iron held near a lithium cell can heat it, and a solder bridge between two pins of a
  small package can short the cell's supply to ground. Take the cell out before the iron is switched on, and put it where nothing
  metal can reach it.{% if board.inside is defined %} The steps for the cell are in {{ ref("opening/cell", "Replace the cell") }}.{% else %} The way in, from the leads off the circuit to the battery out, is in
  {{ ref("safety/battery", "Replacing the battery") }}, steps 1 to 3.{% endif +%}
- **The USB cable is out, and stays out.** A cable to a computer's USB port charges the cell too (the manufacturer's manual,
  page 29), so it feeds the charger part as well. Take it out before the iron or the hot air is on the board, and keep it out
  until the work is done and the case is closed.
- **Have the maker's sheet before the iron is used,** with its pin table and package drawing, and the cell's own data sheet.
  The project's page says to confirm the fitted part, the package and the pinout on the board. The sheet (Micro One, "ME4086", version V03)
  gives both versions of the part one pin assignment (page 4) and one typical circuit (page 2). So if the old part is the one in the sheet, the new one sits
  the same way round. Photograph the old part before it comes off, with the corner of its lead 1, which a dot or a notch in the
  body marks as a rule. The package is so small that a wrong pin is easy to make, and we have not tried the change.{% if board.inside is defined %} What
  our board joins to each pin has not been traced.{% endif +%}
- **Take one reading before the work.** With the cable and the cell out, check that the board's capacitors have emptied
  ({{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}). Then measure the resistance between the two
  contacts of the cell holder and write it down: you need it afterwards.
- **The exposed pad.** This is general practice for such a package, not a step from the project's page. The pad under the
  body is soldered too, and a soldering iron cannot reach it, so the part comes off with hot air, or with the board heated
  from below, and the new one goes on the same way. Hot air also loosens the small parts around the charger and softens
  plastic: keep the air on the part, and keep the cell, its holder and the case far away.
- **The old part is disposed of as electronic waste,** not put in household waste.

### Check afterwards

The page asks for one check: the charge voltage and current against the limits in the cell's own data sheet. A wrong part or
a solder bridge shows itself only now, so do not let the first charge run to its end on trust.

1. **The second meter, before the work starts.** You will read a cell near 4.2 V, where the ranges of the two parts come
   within 0.065 V of each other. Put three fresh 1.5 V cells in a row in a battery holder, and read the row, somewhat over
   4.5 V, with the second meter and with this instrument's DC volts, which is good to
   {% if board.id == "zt706s" %}±0.003 V{% else %}±0.006 V{% endif %} there ({{ ref("reference/specifications", "Specifications") }}). A larger difference is
   the second meter's error. If that is more than 0.02 V, use a better meter. One 1.5 V cell shows only that the meter works.
2. **The contacts, before the cell goes in.** Measure the resistance between the two contacts of the cell holder again, in
   the same way. If it is far below the figure from before the work, look for a solder bridge first.
3. **The current, in the first minutes of the charge.** Put the cell back, close the case, and take every lead off the
   circuit ({{ ref("safety/usb-not-isolated#before-cable", "What to do") }}). Compare the figure from
   {{ ref("mods/charger", "How much current it can give") }} with the cell's data sheet. Stay with the instrument during
   every charge of this check, and take the cable out if the case gets hot.
4. **The voltage.** Charge in steps and measure the cell,
   {% if board.inside is defined %}as {{ ref("opening/charger-test", "The charge in steps") }} says. The table there says what each reading means.{% else %}not in one go. Set {{ menu("Settings", "Display", "Status bar", "Battery") }} to **Volts**, and use the instrument until it
   reads under 3.9 V. Charge for five minutes, take the cable out, wait a minute and read the figure. Repeat until it reads
   4.05 V. From there on the figure, an estimate, is not good enough: after every step take the battery out
   ({{ ref("safety/battery", "Replacing the battery") }}, steps 1 to 3) and read it on the second meter, with the black lead in **COM**, the red
   lead in the jack for volts, because in a jack for amperes it shorts the battery, and both tips away from the rim around the
   button. Then fit it and close the case for the next step. If the battery still lacks four times what the last step added,
   or more, to 4.20 V, make the next step twice as long; if it lacks less than twice that, half as long, but two minutes at least;
   between the two, as long again. Stop if it reads 4.20 V or more while the indicator still showed charging. While it charges, the
   battery stands higher than you read it afterwards, with the wrong part up to 4.393 V. If {{ says("CHG") }} stays with the cable
   out, as it did on one ZT-703S, measure the battery itself after every step.{% endif +%}
   A charge that you had to stop says that the new part is the wrong version, is not joined as it should be, or stops at the top of
   its own range, up to 4.242 V. A full charge of a cell whose data sheet allows up to 4.393 V tells which: only the right part
   ends at 4.242 V or less.
5. **The end.** The new part has done its work when the indicator stops showing charging by itself, and the cell, measured
   within a few minutes, reads a little under 4.20 V, or at most 4.242 V, the top of the part's range. In Volts or Percent the text {{ says("CHG") }} goes; with the icon, the plus sign
   goes and the bars come back. The firmware reads the charger's own status line for this, not a voltage, so it is the meter
   that decides.

We have not made these readings after a change, so we give none of ours to compare. We have not fitted a charger of either version.
