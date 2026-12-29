{#! sources: board:inside (the fuses, their print and their maker; measured, the jacks' tabs to the fuse clips; our photographs of one ZT-706S with its board marked V2.7; their size read on photograph 4015 against the cell); our notes of the take-apart, 2026-12-09 (which fuse sits where, no other marking, how the fuses came out); board:markings (the label on the back of the case, the print at the current jacks); zoyi:fuse replacement (ZT-706S manual, page 30, PDF p34), warranty (the page before the contents, PDF p2); general: fuse clips for a circuit board are sold singly and are soldered in !#}
{#! open: Replace a fuse: which jack each fuse serves rests on one reading each, a second meter on ohms with the cell out, from the jack's tab to a clip of the fuse (board:inside measured.a_tab_to_fuse_clip, ma_tab_to_fuse_clip). We have fitted no other fuse than the two that came in the instrument. !#}
{#! open: Replace a fuse, the check afterwards: it uses the loop of the Current page, which draws under 10 mA. It shows that the jack passes a small current. It does not show what the fuse is, nor how well a clip carries several amperes. We have replaced no clip. !#}
A fuse that has blown is replaced, and the two fuses sit in clips so that they can be. This section says what is fitted
and how the change is done. {{ ref("opening/fuse-choice", "Choose a fuse") }} says what the new fuse has to match. The cell comes out before a fuse is touched. If the cell turns
out to be damaged, deal with it first: {{ ref("opening/cell-damaged", "A damaged cell") }}.

What we say about the fuses comes from {{ board.inside.seen }}, board marked {{ board.inside.board.revision }}. Another
unit, or another revision of the board, may hold other fuses, or hold them elsewhere. The print beside the jacks on your
own case is the most that a fuse may be marked, whatever lies in the clips.

The manufacturer's manual says to replace a fuse that blows or malfunctions with a new one of the same model (page 30).
It says its warranty does not cover blown fuses (the page before the table of contents).

### The two fuses

There are two fuses. Each lies in its own pair of clips on the battery side of the board, beside the meter jacks. Both
have a white ceramic body. Here is what is printed on each, and where each sits when you look at the board from the
back with the jacks along the bottom:

| Printed on the fuse | Where it sits |
|:-----------------------|:----------------------------|
| **{{ board.inside.fuses.a_jack.marking }}**, also {{ board.inside.fuses.a_jack.maker_marking }}{% if board.inside.fuses.a_jack.trade_mark %}, {{ board.inside.fuses.a_jack.trade_mark }}{% endif %} and {{ board.inside.fuses.a_jack.approval_mark }} | {{ board.inside.fuses.a_jack.place }} |
| **{{ board.inside.fuses.ma_jack.marking }}**, also {{ board.inside.fuses.ma_jack.maker_marking_part }} (the rest of that print is under the clip) and {{ board.inside.fuses.ma_jack.approval_mark }} | {{ board.inside.fuses.ma_jack.place }} |

We checked on the instrument which fuse sits where.{% if board.inside.measured.a_tab_to_fuse_clip is sameas true and board.inside.measured.ma_tab_to_fuse_clip is sameas true %} Which jack each fuse serves we read on the board
({{ board.inside.measured.current_paths_how }}): the 10 A jack's tab is joined to a clip of the fuse that lies along the bottom
edge, and the mA jack's tab to a clip of the fuse that stands at the right edge. The readings are in
{{ ref("faults/board-path", "The current path at the jack end") }}.{% else %} Which jack each fuse serves we have from the photographs, without a meter
reading that joins each jack to its fuse, as {{ ref("inside/traced", "What can be followed on the photographs") }} says.{% endif +%}

{{ photo("inside-fuse-places", "A photograph of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", the jack end of the board seen from the back, taken with the board out of the case and the cell out. Numbers 1 to 4 are explained below the picture.") }}

When you change a fuse, the board stays in the case and only the cell is out. In this picture, mark 1 is the fuse that lies along the bottom edge, and mark 2 is the fuse that stands along the right edge. Mark 3 is the tab of the third jack from the left, the one the board prints mAuA (the case says mA); that print does not show in this picture. Mark 4 is the forked tab of the jack that the board prints 10A.

### Take a fuse out and fit the new one

Do one fuse at a time. Finish the first before you touch the second, so that the two cannot be mixed up.

1. Take every lead off the circuit, in the order of
   {{ ref("opening/before#rule", "the rule every procedure starts with") }}.
2. Switch the instrument off: hold {{ key("POWER") }} until the bar is full; see
   {{ ref("tour/power", "What is saved when you switch off") }}.
3. Take the USB cable out of the instrument, then the test leads, the probes and the generator's leads.
4. Open the back as in {{ ref("opening/back", "Open the back, and close it again") }}.
5. Take the cell out, from the step "Look at the cell" on, in {{ ref("opening/cell", "Take the cell out") }}.
6. Slide {{ board.inside.case.lever_tool }} under one end cap of the fuse and lift it out of its clip, then the other end.
   A metal tip can bend a clip or chip the ceramic.
7. Read the marking on the fuse that came out. Ours read {{ board.inside.fuses.a_jack.marking }} and
   {{ board.inside.fuses.ma_jack.marking }}. Compare the current on yours with the print beside its jack on the case. A fuse
   marked higher than that print does not belong there, whoever fitted it: go by the print. If it is marked lower, fit
   the lower value again.
8. Check the new fuse against the five points of
   {{ ref("opening/fuse-choice", "Choose a fuse") }}.
9. Look at the clips, then press the new fuse into them until both end caps snap in. Each clip must grip its cap firmly: a
   poor contact heats up at high current. If a clip has opened, press its two sides together a little with the fuse out.
   A clip that still does not grip, that is cracked, or that heat has discoloured, is replaced before the jack is used
   again, even if the fuse snaps in. Clips for fuses of {{ board.inside.fuses.size_name }} are sold singly. With the board
   out ({{ ref("opening/board", "Take the board out") }}), unsolder the old one and solder in one with the same feet. Until
   then, leave that pair of clips empty. We have not replaced one.
10. If the other fuse is to be changed too, do it now, from step 6.
11. Look at both fuses: each lies in its own clips, and nothing loose is left in the case.
12. Put the cell back, last, with its minus end against the spring:
    {{ ref("opening/cell", "Fit the cell") }}.
13. Close the back as in {{ ref("opening/back", "Open the back, and close it again") }}.

The instrument stays off, and nothing is connected to it, until the back is on again.

### Afterwards

With the back closed and the screws in, check the jack you worked on with the walk-through in
{{ ref("dmm-functions/current", "Current") }}: a small circuit of a 9 V battery or six AA or AAA cells in series, a resistor and an LED. Build it and follow
its steps from the first, with the red lead in the jack you worked on, and read the current. If there is no
reading, look at the list "What can go wrong" on that page, and then at the fuse again: is it the one you meant to
change, and does it sit in both clips? The check passes only a few milliamperes. It shows that the path is whole, not what
the fuse is marked, nor how well a clip carries several amperes: step 9 is the check for that.

To learn whether the fuse you took out had blown, test it as in {{ ref("dmm-first/continuity-tests", "Testing a fuse and the leads") }}. A fuse
that blew did so for a reason. Find out what the jack was connected to before you measure there again:
{{ ref("safety/current-jacks", "Measuring current, step by step") }}.

Put the blown fuse with small electrical waste, where your area collects it.
