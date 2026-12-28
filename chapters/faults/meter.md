{#! sources: src:src/acquisition/frontend.cpp (the functions multimeter and multimeterOff: the meter's supply is on only on the meter screen); src:include/openosc/measurement/dmm/link_watchdog.hpp (5 s of silence cuts the supply for 1 s; the silence then doubles up to 80 s); src:include/openosc/ui/format/meter.hpp and src:src/ui/screens/meter_screen.cpp (the status words); src:locales/en.json; board:inside.fuses (markings, places, and the two resistances, each read once on a second meter); board:inside.parts (the meter chip and its crystal); reference/specifications (the allowances of the DC volts and resistance ranges, from the manufacturer's manual); general: how hand-held meters show an over-range !#}
The multimeter part of the instrument has its own chip, the meter chip. It measures volts, ohms and current. It sends its readings to the processor over a serial link, a pair of wires that carry messages one bit at a time. The meter chip has its own supply: the electricity that feeds it, which the processor switches on for the meter screen and off for the oscilloscope screen. {% set meter = board.inside.parts | selectattr("id", "equalto", "meter-chip") | first %}{% set crystal = board.inside.parts | selectattr("id", "equalto", "crystal-4") | first %}Our meter chip is marked {{ meter.marking }}. The metal can marked {{ crystal.marking }} is {{ crystal.where }}: by its shape and its marking a crystal, a part that keeps time for a chip. Whether it is the meter chip's, nothing we have traced shows.

### No reading on the meter screen while the scope works

Press {{ key("MODE") }} to the meter screen. Read the status word at the top of the screen. It tells you what the processor has from the meter chip.

- {{ says("LIVE") }} means that readings arrive from the chip, so its supply and its link work. It does not say that a reading is right: for that see {{ ref("faults/meter", "One function reads wrong, and the rest are right") }}. {{ says("HOLD") }} or {{ says("REL") }} in that place is a setting, not a fault: press {{ key("HOLD") }}, or press {{ key("REL") }} briefly, to end it.
- {{ says("NO VALUE") }} means the chip has no number yet. It is normal for a moment after you change to the meter screen.
- {{ says("STALE") }} means the last reading is old, and no new reading has come for a while. Wait five seconds, and read the screen again.
- {{ says("NO DATA") }} means no message has come from the chip at all.
- {{ says("INVALID") }} means the chip sent digits that this firmware cannot read. It is not a link fault. If you see it, press the key again and note what you see.

For STALE and NO DATA, the firmware watches the chip. If no complete message comes for five seconds, it switches the chip's supply off for one second, then on again. If the chip answers after that, the reading comes back. If it does not, the firmware waits longer before the next cut: 10 seconds, then 20, 40 and 80 seconds. A reading that comes back after each cut, and then goes stale again, points to the supply to the chip or to the chip itself. We have no check that tells the two apart: {{ ref("faults/order#ends", "Where the checks end") }} says what is left to do.

On the scope screen the supply to the meter chip is off by design, unless a program on a computer has switched parallel mode on with the command SYST:PAR ON. Without parallel mode, a blank meter reading on the scope screen is the normal state.

### Volts and ohms are right, but mA and A read nothing: a blown fuse

Each current jack has a fuse behind it. The fuse marked {{ board.inside.fuses.a_jack.marking }} is {{ board.inside.fuses.a_jack.place }}. The fuse marked {{ board.inside.fuses.ma_jack.marking }} is {{ board.inside.fuses.ma_jack.place }}. Each sits in a pair of clips, the two spring holders that grip its ends. You reach them with the back off and the cell out, as in {{ ref("opening/fuse", "Replace a fuse") }}.

First rule out the setup with the case closed: measure a small current in each jack, with the loop of {{ ref("dmm-functions/current", "Current") }}. A jack that gives a reading there has a whole fuse. If one jack reads nothing, its own fuse is the first suspect. If both read nothing, both fuses may have blown, or something that the two jacks share is at fault; the fuses are the quicker thing to check.

1. Take every lead off the circuit, and only then the plugs out of the instrument. Then switch off, take out the USB cable, open the back and take the cell out: {{ ref("opening/before", "Before you open it") }}.
2. Set the good meter to ohms, with the black lead in **COM** and the red lead in **VΩHz**. Ohms measure resistance: how hard it is for a current to pass. Touch the meter's two tips together. It should read next to nothing, which is the resistance of the leads. If it shows no reading, the meter or its leads are at fault, and the fuses cannot be judged yet.
3. Lift one fuse out of its clips, as {{ ref("opening/fuse", "Take a fuse out and fit the new one") }} says. In its clips it has other paths beside it on the board, and a meter can read those through a blown fuse.
4. Lay the fuse on the bench. Hold one tip on each of its two end caps, the metal ends of its {{ board.inside.fuses.a_jack.body }} body, both at the same time. Read the number, and put the fuse back into its clips.
5. Do the same for the other fuse.

We read both fuses {{ board.inside.fuses.resistance_read }}. The first fuse read {{ board.inside.fuses.a_jack.resistance_seen }}, and the second {{ board.inside.fuses.ma_jack.resistance_seen }}. Those figures include the meter's own leads, so they are not the fuses' resistance alone.

What matters is the difference between a low reading and no reading at all. A whole fuse reads close to the leads' own reading, or a little above it. A blown fuse gives no reading: this instrument shows OL, and another meter OL or a lone 1. It must be changed. If both fuses are whole, go on with the joints between the jacks and the fuses: {{ ref("faults/board-path", "The current path at the jack end") }}.

### One function reads wrong, and the rest are right

Measure the same source with both meters, one after the other. Fit the unit's cell and close its back first: nothing goes into the jacks of an open instrument. Then look at the plugs on both meters: the black lead in **COM**, the red lead in **VΩHz**. A red lead left in a current jack shorts the battery of step 1.

1. For DC volts, use a battery you have, such as a 1.5 V cell or a 9 V battery. Select DC volts on both, and check the three things of {{ ref("dmm-first/battery#check", "Measure a battery") }}. Read the battery with one meter, take its tips off, and read it with the other.
2. For ohms, use one loose resistor, joined to nothing, whose marked value you can read: 1 kΩ or 10 kΩ, of 1 %. Read it with one meter, take both its tips off, and only then read it with the other. An ohmmeter sends a current of its own through the part, so two on one resistor upset each other.
3. For frequency, the good instrument is the source, and the unit alone is the meter. Keep the good instrument on its oscilloscope screen, with its generator output off and its 1 kHz reference on ({{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}): on its meter screen there is no reference. Set the unit to AC volts. Clip its black lead to the good instrument's ground terminal, {{ board.generator_terminals.ground }}, and its red lead to the signal terminal, {{ board.generator_terminals.signal }}. OpenOSC shows the frequency beside the reading ({{ ref("dmm-functions/ac-voltage", "The frequency of the signal") }}). It should read close to 1 kHz, the firmware's nominal figure.

**How far apart may two readings be?** Each meter has its own allowance, and two good meters can differ by the two allowances together ({{ ref("reference/specifications", "Reading an accuracy figure") }}). For two ZT-706S that is about 0.002 V on a 1.5 V cell, and about 5 Ω on a 1 kΩ resistor. For a good meter of another make, take the allowance from its own manual. These figures come from the manufacturer's accuracy table: we have not put two of our own meters on one source.

A larger difference that is there again when you repeat both readings says that one of the two meters is off. On the resistor, the one that reads outside its band is the suspect: for 1 kΩ of 1 % the band is about 988 Ω to 1012 Ω, tolerance and allowance together ({{ ref("calibration/check", "Check the instrument against what you know") }}). If both read inside it, or if they differ on the battery, a third meter decides. A resistor of a few ohms has a wider band, because the last digits and the leads count for more.
