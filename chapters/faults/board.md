{#! sources: board:inside (measured, fuses, traced, cell); the readings are ours, seen once each, and each says so !#}
This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.

Every reading on this page is made with the back off, the cell out and the instrument switched off: nothing on the board is powered. A reading on the board while it runs is a different job, with its own rules, in {{ ref("opening/live", "Measure on the open board while it runs") }}: nothing in the jacks or the sockets, no USB cable, one sleeved probe tip, and the cell in last.

**What you need.** A second meter, its black lead in **COM** and its red lead in the jack for volts and ohms, never in a current jack; and the good instrument to compare with. Open the back as
{{ ref("opening/back", "Open the back, and close it again") }} says, and take the cell out as
{{ ref("opening/cell", "Take the cell out") }} says, before anything else. The cell comes out first because a metal
probe that slips on a board with its cell in short-circuits the cell, and a lithium cell that is shorted can catch fire.
With the cell out, nothing on the board is powered.

**Before each reading.** Keep the USB cable out, and nothing plugged into any jack or socket. The probe tips touch the
metal tabs of the jacks inside the case, and the clips and the pads on the board. They do not go into the jacks.

**No voltage left.** A capacitor on the board can hold its charge after the cell comes out. It falsifies a reading in ohms, also one that stands still, and no voltage may meet a meter that is set to ohms or continuity. So begin on DC volts: go through {{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}, with the tips on the pairs of points that you are going to read. Only when a pair reads close to 0 V, change to the function that its row asks for.

Set the meter to continuity, the beeper, as {{ ref("dmm-functions/continuity-diode", "Continuity") }} describes, for the beep rows. Set it to ohms, as {{ ref("dmm-functions/resistance", "Resistance") }} describes, for the rows that give a figure in ohms. In either, lift both leads, check the symbol and the unit on the screen before you touch the board, put the black tip on the first point and the red tip on the second, hold both there together while you read, and then lift both.

Before the first reading, touch the two tips together. On continuity the meter beeps; on ohms it shows the leads' own resistance, the floor that every ohms reading below must rise above. If it does not show a near-zero figure, the leads or the function are wrong, and no reading
after it is trustworthy yet. If a figure drifts while the tips are still, lift them, go back to DC volts and read the same two points: a charge that
is still there is the usual reason.

The current path at the jack end, with its picture and the readings to compare, is in {{ ref("faults/board-path", "The current path at the jack end") }}.

The fuses, and a diode with a reading of ours, are in {{ ref("faults/board-parts", "The fuses and a diode, on the open board") }}.

### What is not measured yet

A row that says "not measured" has no reading on our instrument yet. When a reading is in, it prints in place of those words.
