{#! sources: web:US EPA, "Used Lithium-Ion Batteries", https://www.epa.gov/recycle/used-lithium-ion-batteries; web:US EPA, "Tip Sheet: End-of-Life Household Small Format Damaged and Defective Batteries" (EPA 530-F-26-004, June 2026), https://www.epa.gov/system/files/documents/2026-05/collecting_household_small_format_damaged_and_defective_batteries.pdf (the signs of damage, gloves, tape over the terminals, one battery to a bag, sand or cat litter in a plastic container, the household hazardous waste site, no air transport); zoyi:battery storage and replacement (ZT-706S manual, page 30, PDF p34); board:inside (case.lever_tool); general practice for handling a damaged lithium cell, and for cleaning a board that a cell has leaked on !#}
{#! open: A damaged cell: we have not had a damaged cell in this instrument. The steps are the ordinary change of the cell, with the care that the US EPA's two sheets ask for and general practice. Rules for waste differ between countries and towns; the text names the kinds of place and tells the reader to ask. !#}
If it is hot, smoking or hissing now, read {{ ref("opening/cell-hot", "A cell that is hot, smoking or hissing") }} first.

A cell is damaged if it is swollen, leaks, shows rust or a crust at its ends, smells, or gets hot when nothing is asking
much of it. A damaged cell is not charged again and not used again, because it can vent or catch fire when it is
charged. It comes out, a new one goes in, and the old one goes to a place that takes damaged lithium batteries. The manufacturer's manual says it in one sentence: such a battery
should be removed at once and disposed of (page 30).

The job is the ordinary change of the cell in {{ ref("opening/cell", "Replace the cell") }}, with the differences below.

### What to have ready

- Safety glasses and nitrile gloves. The liquid inside a cell irritates the skin and the eyes.
- {{ board.inside.case.lever_tool | capitalize }}.
- Tape that does not conduct, such as electrical tape, and a plastic bag that closes.
- A plastic tub or bucket with dry sand or cat litter in it. Plastic, not metal: a metal container can short a cell
  whose end touches it.
- Paper towels, isopropyl alcohol, a soft brush and a magnifier, if the cell has leaked.

Work outdoors or at an open window, on a surface that does not burn.

### Take it out

1. Take every lead off, switch the instrument off, take out the USB cable and open the back: steps 1 to 4 of
   {{ ref("opening/cell", "Take the cell out") }}.
2. Lift the cell out at its plus end, with the plastic tool only. If it sits tight, work on the holder and not on the
   cell: press the coil spring back with the tool, which gives the cell room, and lift the button end lightly.
3. Do not lever against the side of the cell, do not squeeze it with pliers or bend it, and never pierce it or cut its
   sleeve. A lithium cell that is pierced or shorted can catch fire at once. If it still does not come with light force,
   stop. Leave it in the holder, set the open instrument in the tub with the sand under it, keep it outdoors under cover,
   and take it whole to the place named below.
4. Put tape over both ends of the cell, put it into the bag by itself, and set the bag into the sand.
5. If the cell has leaked, wipe the holder, its two contacts and the board around it with a dry paper towel, and then
   with one moistened with isopropyl alcohol. The contacts must be bright metal again: a crust left on a contact makes
   a poor connection. Let everything dry, and look over the board as below. The towels and the gloves go into a second bag, to the same place as the cell.
6. Wash your hands.

### If the cell has leaked on the board

Clean contacts do not show that the board is clean. What stays between two tracks or under a part goes on eating the
metal, and can carry a current where none should flow.

1. Look along the board under a strong light with the magnifier: round the holder, beside and under the small parts, and
   toward the meter jacks. White or green crust, a dull film, dark tracks and loose parts are what you look for.
2. Brush every such place with isopropyl alcohol, wipe it, and let it dry for a day. Look again, and repeat until
   nothing is left.
3. With a sound cell in and the case closed, check the meter on a battery you know, and with its leads apart on ohms: it
   must read open.

These checks do not show that the insulation holds at a high voltage. If the liquid reached the parts round the meter
jacks, or a track or a part is eaten away, use the instrument on low-voltage battery circuits only.

### Get rid of it

- Take the cell to a household hazardous waste site, or to a collection point that says it accepts damaged lithium
  batteries. Ask before you go: some collection points take only undamaged batteries.
- It never goes into household waste or a recycling bin. There it gets crushed, and a crushed lithium cell starts fires.
- Until you take it away, keep it in the sand, in the plastic container, away from other batteries and from anything
  that burns. Outdoors under cover is a good place.
- Do not send it by post. The US EPA's sheet says that damaged lithium batteries may not be carried by aircraft, and
  that shipping them at all takes packaging made for it.

### Before you charge the new cell

Something damaged the cell: a charger that charges too high, a long time left empty, heat, a hard knock, or age. The
charger is the one you can check. If the old cell swelled or got hot, do not trust it, whatever its marking says: a
matching data sheet helps only when the charger still holds its voltage.

1. Charge the new cell outside the instrument, in a charger set for the voltage in its data sheet, until you have tested
   the one inside.
2. Test it with {{ ref("opening/charger-test", "The charge in steps") }}, even if the data sheet allows 4.35 V: a charger at
   fault may stop nowhere. For a cell that is allowed 4.393 V, both stops there are 0.15 V higher: 4.40 V for the first
   figure, 4.35 V for the second. If one of them stops you, charge nothing in this instrument: a sound charger at the top of
   its range can end there too, and this test cannot tell the two apart. If the charge ends by itself, the table there says
   what the reading means.
3. If the charger goes higher than the new cell may, or does not end even with the instrument switched off
   ({{ ref("faults/charging", "Charging never ends, or ends too soon") }}), keep every USB cable out, and go on charging outside.
