{#! sources: board:inside (measured, fuses, traced, cell); the readings are ours, seen once each, and each says so !#}
This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.

These readings are made as {{ ref("faults/board", "On the open board") }} says: the back off, the cell out, the instrument switched off, no voltage left between the points, and the second meter checked first by touching its two leads together.

{% set m = board.inside.measured %}
{% if m.leads_shorted_ohms is defined and m.leads_shorted_ohms %}
### What the current path read

On ours, the readings along the current path were taken with {{ m.current_paths_how }}. The meter's own leads read {{ m.leads_shorted_ohms }} touched together. All three joints read a fraction of an ohm, so they are joined. The 10 A joint read {{ m.a_tab_to_fuse_clip_ohms }}, close to the leads' own reading. The mA joint read {{ m.ma_tab_to_fuse_clip_ohms }}, and the bare wire's end read {{ m.wire_end_to_com_tab_ohms }}: more than the leads' own reading. We do not know how much of that is the tips' contact and how much is the path. {% if m.ma_fuse_to_com_ohms %}The standing fuse's upper clip read {{ m.ma_fuse_to_com_ohms }} to the COM tab, also more than the leads' own reading. Something lies between that clip and COM. We do not know what, and we name no part for it. {% endif %}With a good fuse, a current range that reads nothing may have its fault in one of these joints: read each against the same pair on the good instrument. {% endif +%}

### The fuses

The two fuses are in clips on the battery side, beside the meter jacks. The fuse that lies along the bottom edge is
below the mA jack, and it is marked {{ board.inside.fuses.a_jack.marking }}. The fuse that stands along the right edge,
above the 10 A jack, is marked {{ board.inside.fuses.ma_jack.marking }}. Both have white ceramic bodies and the UL
recognized-component mark.

What matters on ohms is whether a fuse reads a small figure or no reading at all.

**In its clips, a quick look.** Put one tip on each of the fuse's two clips. A small figure says that current can pass from
clip to clip: through the fuse, or by another path on the board. No reading says that the fuse is open, or that a clip does
not touch its cap. So this reading does not decide.

**Out of its clips, the test.** Take the fuse out, with the cell out, as {{ ref("opening/fuse", "Replace a fuse") }} says. Hold
the two tips on its two end caps at the same time. A small figure says that the fuse is whole; no reading says that it has
blown. Then test the clips: put a whole fuse back and read from each clip to the cap that it grips. It reads next to
nothing. A clip that reads more, or whose figure jumps when you touch the fuse, grips badly.

Ours were read {{ board.inside.fuses.resistance_read }}. Nor did we note whether the fuses were in their clips. So our two
figures tell you little on their own: on the 10 A fuse {{ board.inside.fuses.a_jack.resistance_seen }}, and on
the 600 mA fuse {{ board.inside.fuses.ma_jack.resistance_seen }}.

Before you fit a new fuse, look for what blew the old one. A new fuse that blows again at once shows a fault that is still
there. {{ ref("opening/fuse-choice", "Choose a fuse") }} says what the new one has to match.

{% set m = board.inside.measured %}
{% if m.ss34_diode_test is defined and m.ss34_diode_test is not none %}
### A diode on the board

The meter's diode test ({{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}) sends a small
current through a part and shows the voltage across it. A diode lets that current through one way only. On ours, the
part printed SS34, above and to the left of the part printed 4086B (pictured in
{{ ref("mods/charger", "A charger that stops at 4.2 V") }}), read {{ m.ss34_diode_test }} with
{{ m.ss34_diode_test_leads }}, and {{ m.ss34_diode_test_reversed }} with the leads the other way round. That is our one reading of that part, with the cell out.

The diode is still on the board, and we have not traced what else is joined to it, so the reading belongs to everything
between its two ends. Near zero both ways says that something joins them: the diode may be shorted, or a part beside it.
No reading either way points to an open diode, or to a tip that does not touch. Compare with the good instrument's same part
first; a reading a little different from ours is not, on its own, a fault. If yours is far off, only the diode by itself
decides: unsolder it with the cell out, note at which end the printed lines lie, and test it again off the board.

{% endif %}
