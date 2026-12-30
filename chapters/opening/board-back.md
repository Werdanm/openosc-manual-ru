{#! sources: board:inside; our notes of the take-apart (2026-12-09), both sections: the three pairs of black screws, the PH1 and PH2 screws, the washers of the terminal screws; photographs of one ZT-706S, both sets, read by the lead editor and editor-2, not in this manual; photographs 4052 and 4143 as cut for this manual (the slotted insert: its shape, and where it sits; which face points outwards, when it goes on, and how the cover's tail lies are read off the shape of the parts, not off our notes); this manual: safety/battery !#}
This section follows {{ ref("opening/board", "Take the board out") }}: the cell is out, the board is out of the front half, and the
display is still joined to the board by its flat cable. It says where each loose part sits, how the board goes back, and
what to check afterwards.

{% set case = board.inside.case %}{% set rev = board.inside.board.revision %}
### Where the loose parts sit

- **The rubber keypad** goes in the front half, below the window opening. Its key legends are on one face, and its domes are on the other. Put it back the same way round as it came out.
- **The clear window** is a separate clear piece. It sits in its own black frame, which has two lugs with holes on one of its long edges. The window is seated in the frame, and the frame sits in the top opening of the front half.
- **The two black frames**: one holds the clear window, the other holds the display. Our photographs show which is which: the frame with two lugs holds the clear window, and the frame with a notch in its top edge holds the display. They do not settle which frame is in front of the display, or whether the display goes in before or after the board: your own photographs from the take-apart do.
- **The frame around the two oscilloscope sockets** sits at the top end of the case, around the two sockets. Our photographs do not settle whether it goes on before or after the board.
- **The slotted insert** sits round the USB socket and the generator's two terminals: its long opening over the socket, its two short slots over the terminals. By its shape, the pocket that the two slots lie in faces outwards.
- **The rubber cover** of the USB socket and the generator terminals. By its shape, the narrow neck of its tail lies in the notch in the edge of the slotted insert, with the arrow-shaped end inside the case.

{{ photo("inside-small-case-parts", "One ZT-706S, board marked " ~ rev ~ ", three small case parts, laid out on white paper. Numbers 1 to 3 are explained below the picture.") }}

In this picture, mark 1 is the rubber cover, lying on its side. Mark 2 is the flat part with slots: {{ board.inside.case.slotted_part }}, with its pocket towards you. The picture of the tools in {{ ref("opening/before", "Before you open it") }} shows it in its place: the ends of the two terminals stand out of it, below the USB socket. Mark 3 is the frame around the two oscilloscope sockets, with the holes marked CH1 and CH2.

### Put it back

Our photographs show where the loose parts sit. They do not show the order in which the parts go back. The steps below put the keypad
and the window in first, because both sit in the front half itself. They put the slotted insert onto the board before the board goes in,
because its openings are closed all round: we read that off its shape, so go by how yours came off. For the other parts, see the list above.

1. Put the rubber keypad in the front half, below the window opening, the same way round as it came out.
2. Put the clear window into its frame, and the frame into the top opening of the front half. The orientation holes point towards {{ case.window_frame_holes_toward }}. The frame lies flat.
3. Put the frame that holds the display and the frame around the two sockets back where they came from.
4. Slide the slotted insert sideways onto the board, over the USB socket and the two terminals, its pocket outwards.
5. Leave the front half as it lies, with its face down on the cloth and its open side towards you. Lower the board into it with both hands, keeping the flat cable clear of the edge of the front half, and guide the insert into its opening. If the board does not sit flat, lift it out again and look at the insert and the two frames before you go on. Then look at the cable, without holding it, and check that it lies without a sharp fold and that nothing pulls on it.
6. Put back the {{ case.terminal_screws }} terminal screws, each with its washer, one through the tab of each meter jack. That is {{ case.terminal_washers }} washers in all.
7. Put back the {{ case.board_screws }} black screws, in their {{ case.board_screw_pairs | length }} pairs: {{ case.board_screw_pairs | join(", ") }}. Start each one by turning it backwards until you feel it drop into its thread, then tighten it until it is snug. If a screw does not turn easily, take it out and start it again, straight: a screw forced in at an angle cuts a new thread and no longer holds.
8. Lay the neck of the rubber cover's tail in the notch of the insert, the arrow-shaped end inside the case.
9. Check before the back goes on:
   - every key moves;
   - the window and the display's frame lie flat;
   - the slotted insert and the rubber cover of the USB socket and the generator terminals are in place;
   - no screw and no washer is left over.
10. Fit the cell last, just before the back goes on, as in {{ ref("opening/cell", "Replace the cell") }}.
11. Close the back, as in {{ ref("opening/back", "Open the back, and close it again") }}.

### Afterwards

The {{ case.terminal_screws }} terminal screws carry what the meter jacks measure, and the display and every key were
apart. With the back closed and the screws in, check the instrument before you rely on it:

1. With no cable connected, switch on ({{ ref("tour/power", "Switching on and off") }}). Look at the whole screen, and
   press every key once.
2. Measure a battery you know, as in {{ ref("dmm-first/battery", "Measure a battery") }}.
3. Touch the two test leads together on the continuity function, as in
   {{ ref("dmm-first/continuity", "Find a broken wire") }}.
4. Check each current jack with the walk-through in {{ ref("dmm-functions/current", "Current") }}: a 9 V battery or six
   AA or AAA cells in series, a resistor and an LED.

If a reading is missing, or jumps when you move a lead in its jack, its readings cannot be relied on until that is put
right. Open it again in the order of {{ ref("opening/board", "Take the board out") }} and look at the {{ case.terminal_screws }} terminal screws, each tight
on its jack's tab with its washer. If part of the screen is missing or a key does not answer, open it again and look at
the display's flat cable for a sharp fold or a pull, and at the keypad, which sits the same way round as it came out.
