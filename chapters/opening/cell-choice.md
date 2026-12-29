{#! sources: board:inside (cell, the charger part; one ZT-706S with its board marked V2.7); wiki:Mod-Battery-Charger; web:Micro One (Microne), "ME4086, 24V Input Voltage Switch Mode Battery Charger", version V03, a distributor's copy at onwaytech.com reached through the wiki's link, read 2026-12-10 by senior-b (page 4: the charge current is set by a resistor; page 6: the charge voltage ranges); zoyi:battery storage and replacement (ZT-706S manual, page 30, PDF p34); general: the kinds of 18650 cell that makers' data sheets describe (nominal voltage, charge voltage, button top and flat top, protected cells) !#}
{#! open: Choose a cell: the voltage that our board charges its cell to is not measured yet (inside.cell.full_charge_v). The wiki gives 4.35 V for the part that the marking on ours matches, and says to confirm the fitted part. Whether the fitted cell has a protection circuit, and whether the board has one of its own, is not known. We have fitted no other cell. !#}
{% set charger = board.inside.parts | selectattr("id", "equalto", "charger") | first %}
The manufacturer's manual says to fit "the same model of 18650 lithium battery" (page 30) and names no model. We found no
data sheet and no seller for the marking on ours, {{ board.inside.cell.maker_marking }}. So choose the new cell by what it
has to match. One point is open, the voltage at which your charger stops, and two ways lead round it.

### What the new cell has to match

**The kind.** A rechargeable lithium-ion cell with a nominal voltage of 3.6 V to 3.8 V. Ours is printed
{{ board.inside.cell.nominal_marking }}. A lithium iron phosphate cell, sold as
LiFePO4 or IFR with 3.2 V, is the wrong kind: this charger would overcharge it.

**The charge voltage.** The data sheet of every cell gives the voltage it may be charged to: 4.20 V for most cells of
this kind, 4.35 V for some. The charger must not go higher than that, and we do not know which of the two yours does.

**The charge current.** The data sheet also gives the highest current to charge the cell with. We have not measured what
our charger gives, but you can find a figure that it stays under: {{ ref("mods/charger", "How much current it can give") }}. A
cell that allows less than that is charged outside the instrument.

**The size and the ends.** An 18650 with a raised button on its plus end, about {{ board.inside.cell.length_mm }} mm long
like ours. Sellers call that a button top. A flat top has no button and is {{ board.inside.cell.name_length_mm }} mm long.
We have fitted no other cell: stay close to the length of the one you take out.

**Protection.** Protected cells carry a small circuit under the sleeve that cuts the cell off when it is shorted,
overcharged or run flat, and are usually a little longer. We do not know whether ours has one, or whether the board has.
A protected cell of the right length is the careful choice.

**The seller.** Buy where the maker of the cell is named and its data sheet is at hand. A capacity far above what the
known makers print on this size is a reason to go elsewhere. Ours is printed 3400 mAh, which we have not measured.

### Two ways that need no test

- **Fit a cell whose data sheet allows up to 4.393 V**, which is 4.35 V and the charger part's tolerance on it. It suits either
  kind of charger. One that stops at 4.20 V only leaves it a little less than full.
- **Charge the cell outside the instrument**, in a charger set for the voltage in its data sheet, and keep USB power off the
  instrument: a computer's cable charges the cell too. If you need the cable for files, plug it in for a few minutes, with
  the battery figure at 3.9 V or less.

To charge a cell made for 4.20 V in the instrument, find out first where your charger stops:
{{ ref("opening/charger-test", "Measure what your charger does") }}. The old cell, if it is sound, can tell you before you buy.
Until you know, take one of the two ways.

### What our charger part is

The cell is charged from the USB port. On our board the charger is a part marked **{{ charger.marking }}**,
{{ charger.where }}. The OpenOSC wiki lists two versions of such a part, {{ charger.wiki_part }} for {{ charger.wiki_charge_voltage }}
and {{ charger.wiki_other_part }} for {{ charger.wiki_other_charge_voltage }}. The maker's sheet gives them 4.307 V to 4.393 V and
4.158 V to 4.242 V ({{ ref("mods/charger", "The two versions of the charger part") }}). The marking on ours ends in B, like the
higher one, but we have not confirmed the part.{% if board.inside.cell.full_charge_v %} We measured the cell straight after a full charge: {{ board.inside.cell.full_charge_v }}.{% else %} We have not
measured what our board charges its cell to, and the sleeve of the cell that came in it gives only the nominal voltage.{% endif +%}

A charger that stops too high can be changed for the other version ({{ ref("mods/charger", "A charger that stops at 4.2 V") }}). That is
soldering work.
