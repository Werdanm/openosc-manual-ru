{#! sources: circuits/parts.yml (the push button of the kit: six millimetres, with pins; the note that its four pins straddle the centre gap); datasheet:Omron, B3F Tactile Switch, Cat. No. A070-E1-08, copy on Omron's own site, omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf, p4 and p5 (the 6 x 6 mm models from above, their pins at two opposite sides; the terminal arrangement: the pins that face each other across the body are joined, the switch is between the two pairs; no terminal numbers on the switch); practice/bounce (the bounce of contacts); bench/breadboard (its runs of holes and its centre gap); opening/board ("Where the loose parts sit": the rubber keypad and its domes); board:inside.parts (no switch identified by a marking on our board); dmm-first/continuity ("Testing a fuse" and the leads' test); physics: a switch opens and closes a path by hand !#}
### What it does

A switch opens and closes a path for current by hand. Its contacts are two pieces of metal that touch when the switch is closed and part when it is open.

A switch has poles and throws. A pole is one separate circuit that the switch opens and closes. A throw is one position that a pole can connect to. A single-pole single-throw switch joins one circuit when it is closed. A two-way switch, a changeover, connects one pole to either of two outputs. A momentary switch returns to its open position when you let go. A slide or toggle switch stays in the position you set.

### What it looks like

The kit's push button is a small square tactile switch with four pins. Two of them leave it on one side, and two on the opposite side. Inside, the pins are joined in pairs, straight across the body: each pin is joined to the pin that faces it on the other side. In the figure, pin 1 is joined to pin 2, and pin 3 to pin 4. Pressing the button joins the two pairs. The numbers are ours: none is printed on the button. Omron's sheet shows these pairs for its own buttons of this size. We have not opened a button of the kit, so "Measure it" below finds the pairs of yours.

{{ figure("button-pins", "The four-pin push button from above. The two pins that face each other across the body are joined inside.") }}

Two pins at opposite corners, 1 and 4, or 2 and 3, never belong to the same pair. A quarter turn of the button moves the pairs, but opposite corners stay opposite corners, so this is true whichever way round the button stands. A circuit therefore uses two pins at opposite corners: they are apart while the button is released, and joined while it is pressed. The button straddles the centre gap of a breadboard, two pins on each side of the gap, so that each pin has a run of holes of its own.

{% if board.inside is defined %}
Our instrument has a rubber keypad, with its key legends on one face and its domes on the other. We have not identified the switch under any key.
{% else %}
We have not examined the keys of the ZT-703S.
{% endif %}

### Its symbol

{{ figure("switch-pair", "A slide switch and a push button beside their symbols, one way and two way.") }}

A switch is drawn as a pair of contacts with a gap between them, and the symbol shows the position the switch is drawn in. The symbol of a push button shows two contacts with a button above them, drawn as at rest, so open. A push button is momentary by its nature: it returns to rest when it is released.

### How it is specified, and what may replace it

- **Current and voltage of the contacts.** The largest current and voltage the contacts may switch. A replacement must switch at least as much.
- **Poles and throws.** The same number of separate circuits, and the same number of positions for each, as the old switch.
- **Momentary or latched.** A momentary replacement stays open when released; a latched one stays in the position set. Do not swap one for the other if the circuit needs the position to stay.
- **Pins and mounting.** The pins must fit the holes they go into. A push button for a breadboard has pins that straddle the centre gap.

A switch with contacts rated for less current or voltage than the circuit gives is not a replacement, even if it fits its holes.

### How it fails, and how the instrument shows it

- **Dirty contacts** make a high resistance where they touch. The continuity test may stay silent when the switch is closed.
- **Worn or bent contacts** touch unevenly. The reading is not steady when the switch is closed: it moves as the switch is pressed or as the leads are moved.
- **Contacts that stick** stay closed when the button is let go. The continuity test goes on beeping between two pins at opposite corners.
- **Contacts that bounce** open and close several times when they are pressed or released. A circuit that counts presses sees each bounce as a press. {{ ref("practice/bounce", "A push button and its bounce") }} shows the bounce on the oscilloscope.

### Where it sits in the instrument

{% if board.inside is defined %}
We have not identified which switch belongs to which key, or where it sits on the board. The rubber keypad comes out with the board, and {{ ref("opening/board-back", "Where the loose parts sit") }} says how it goes back.
{% else %}
We have not examined the switches of the ZT-703S.
{% endif %}

### Measure it

Find the joined pins of the kit's push button with the continuity function. This follows {{ ref("dmm-first/continuity", "Find a broken wire") }}. You need the button, a breadboard with nothing else in it, two clip leads and two short jumper wires. The pin numbers are those of the figure.

1. Push the button into the breadboard across the centre gap, two pins on each side of it. No supply is connected.
2. Lift both leads. Put the black lead in **COM** and the red lead in **VΩHz**, then select continuity, and check the three things: the speaker symbol, the unit {{ says("Ω") }}, and the hint {{ says("COM+V") }}.
3. Touch the two tips together, and hear the beep. The button is not tested until the beep comes, as {{ ref("dmm-first/continuity", "Find a broken wire") }} step 4 says.
4. With the button released, touch the black lead to pin 1 and keep it there. Touch the red lead to each of the other three pins in turn. One of them beeps: the pin that is joined to pin 1. Lift both leads.
5. Hold the black lead on pin 1's row and the red lead on pin 4's row with the two clip leads, as in {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }}, so that a hand is free. Press the button, and let it go.

The check: in step 4 one pin beeps, and it should be pin 2, the one across the gap from pin 1. In step 5 the opposite corners beep while the button is pressed, and are silent when it is let go. If pin 3 beeps in step 4 and not pin 2, your button has its pairs the other way, and the opposite corners still work.

If the opposite corners beep with the button released, turning it does not help: no turn joins them. Check first that the two clips do not touch each other. Then look at how the button sits. With all four pins on one side of the gap, the breadboard's own runs of holes can join the two pairs. Put it across the gap and test again. If it still beeps, the contacts are stuck, and you take another button.

**Read more.** {{ book() }}.
