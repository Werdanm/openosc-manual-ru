{#! sources: board:inside (case.back_screws, case.back_screws_stay, case.clips, case.clip_tool, case.lever_tool, case.screw_head, case.driver_case, case.stand_comes_off, case.powered_while_open); our notes of the take-apart of 2026-12-09, word for word (the screws, the clips, the closing); photographs 4015, 4016 and 4017 (read by the project lead); photographs 4015, 4052 and 4143 as cut for this manual (the insert in its place and the cover loose, seen; how the cover's tail lies, read off the shape of the two parts) !#}
This section opens the back and closes it again. Start with
{{ ref("opening/before#rule", "the rule every procedure starts with") }}: take every lead off the circuit, switch off, take
out the USB cable, and take the test leads, the probes and the generator's leads out of the instrument. Only then open the back.
On {{ board.inside.seen }}, board marked {{ board.inside.board.revision }}, the back had {{ board.inside.case.back_screws }}
screws and {{ board.inside.case.clips }} clips.{% if not board.inside.case.powered_while_open %} We kept it switched off the
whole time it was open.{% endif %}{% if board.inside.case.stand_comes_off %} The tilt stand on the back comes off, as our
photographs show. No step below needs it off.{% endif +%}

**Open the back.**

1. Lay the instrument face down on a clean, flat surface, on a soft cloth.
2. Loosen the back screws with the {{ board.inside.case.driver_case }} screwdriver, until each one turns freely. On the
   ZT-706S we opened, the screws stayed in the back half, because the plastic holds on to them: they are not true captive
   screws. If one comes out, put it in the tray: a screw that drops inside the case can lodge on the board, where the cell
   is still connected. If a screw will not turn, press the screwdriver firmly into its head and turn with steady pressure.
   A screwdriver of the wrong size, or one that is not pressed in, slips and rounds out the cross in the head.
3. Release the {{ board.inside.case.clips }} clips, at about the middle of the case's length, with
   {{ board.inside.case.clip_tool }}. The clips are tight: we could not release them by hand. Work the tool's tip into the
   seam beside one clip, and lever it gently until the clip lets go. Then do the other clip. If a clip does not give:
   - check that every back screw turns freely, because a screw that still holds keeps the halves together as firmly as a
     clip;
   - leave the tool in the seam at the clip that has let go, so that it cannot snap back, and work the other clip with a
     second plastic tool, such as {{ board.inside.case.lever_tool }};
   - work along the seam from the nearest corner towards the clip, instead of prising at one point.

   Use plastic, not metal, on the seam. The cell is still in its holder at this point, and a metal blade that slips through
   the seam onto the board can short it; a metal edge also scars the plastic of the seam.
4. Lift the back half away from the front half, once both clips are free. With the back off, the cell is in its holder on
   the board, and the two fuses are in their clips beside the meter jacks. Take the cell out before you touch anything else,
   as in {{ ref("opening/cell", "Replace the cell") }}. The fuses are described in {{ ref("opening/fuse", "Replace a fuse") }}.
5. Look at the edge of the front half beside the USB socket. Two small parts belong there: a flat black insert, through
   which the socket and the generator's two terminals reach the outside, and the rubber cover. We see no screw hole
   in either. In the picture of our tools ({{ ref("opening/before", "Before you open it") }}) the insert is still in its
   place, and the cover lies loose between the two halves. Leave the insert where it sits, and look how it sits. A part
   that has come out goes in the tray.

{{ photo("inside-opened", "A photograph of one ZT-706S that we opened, board marked " ~ board.inside.board.revision ~ ", with the front half and the back half side by side. Marks 1 to " ~ board.inside.case.back_screws ~ " show the back screws, one in each corner of the back half. Mark 5 shows the cell, which comes out first.") }}

**Close it again.**

6. Check the insert and the rubber cover. The insert's long opening goes over the USB socket, and its two short slots over
   the two terminals; {{ ref("opening/board-back", "Where the loose parts sit") }} has a picture of both parts. An insert that
   has come out goes back the way it came. Then lay the narrow neck of the cover's tail in the notch in the insert's edge,
   with the arrow-shaped end inside the case, before the back half closes over it. We read the cover's place off the shape
   of the two parts; go by yours if it sat otherwise.
7. Fit the cell back last, as in {{ ref("opening/cell", "Replace the cell") }}, just before the back goes on.
8. Put the back half onto the front half, with the clips lined up with their seats. Look all round the edge. The two halves
   must seat all round before any screw goes in. If a gap shows at any point, lift the back half, find what holds it apart,
   and try again: pressed together over a gap, a clip or the edge can crack. Press each clip into its seat.
9. Tighten the screws, each one until it is snug. Tighten without force, and stop as soon as the back is snug. If a screw
   does not turn easily, stop, take it out, and check that it is straight in its hole before you try again.
10. Check the tray. It should be empty. A screw that is left over goes in the corner of the back half that has none. If the
    insert or the rubber cover is still there, open the back again and put it in its place.
