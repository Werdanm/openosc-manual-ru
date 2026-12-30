{#! sources: circuits/parts.yml (breadboard, wires, clip-leads); this manual: dmm-first/continuity, bench/kit, practice/divider (the two resistors of the drawing); figure breadboard-rows; datasheet:BusBoard Prototype Systems, BB830-KIT Product Datasheet Rev 2, p1 (where the usual board prints its letters and numbers). Moved from practice/building (job 9). !#}
A breadboard is a board of holes with springs inside that hold a wire or a part's leg and join it to its neighbours. It lets you build a circuit without soldering, and take it apart again.

{{ figure("breadboard-holes", "Which holes of a breadboard are usually joined inside it. Test your own board: the pattern is not the same on every one.") }}

### Find which holes are joined

{{ place("holes") }}Most holes on a breadboard are joined in short runs, and the long rails at the edges carry the supply and the ground.
The pattern is not the same on every board, and a split rail or a gap in the wrong place spoils a circuit. So test your
own board before you trust it.

1. With nothing in the breadboard, turn the multimeter to the continuity function, as in
   {{ ref("dmm-first/continuity", "Find a broken wire") }}. It beeps when the resistance between the leads is below
   its threshold: here, that the two holes are joined.
2. Touch the leads to two holes in the same short run, then to one hole on each side of the centre gap, and then
   to two holes in the same long rail. If a tip does not go into the holes, push a jumper wire into each of the two and
   touch the wires' free ends. Write down which pairs beep and which do not.
3. Check each long rail along its length. Some boards split a rail in the middle. If yours does, a circuit that uses
   both halves needs a wire across the split.

Keep the list you wrote. Every circuit assumes the pattern you found, and the drawings show the joints as dots.

### Rows have names here

{{ place("rows") }}One short run of joined holes is called a **row** in this part. On the usual board that is five holes on one side of the
centre gap. Whatever is pushed into one row is joined; two rows are apart until a part or a wire joins them.
To touch a row with a meter's tip, touch a bare leg or wire end that is in it. If none shows, push a short jumper wire
into the row before the supply goes on, touch that, and take it out when the supply is off again.

The steps of a build give each row a name that says what it is for: the plus row takes the battery's red wire, the ground
row its black wire, the middle row the joint between two parts. You choose which run of holes becomes which row, a
different run for each name, and the drawing prints the same names in grey beside its joints.

A row can fill up, the ground row most of all, because five holes take five legs and wires. Join a second free run to it with
a jumper wire before the last hole is taken. The two are then one row with one name, and either will do wherever a step names it.

{{ figure("breadboard-rows", "Two resistors on a breadboard, seen from above, one half of the board. Each shaded run of five holes is one row, and its name is the one that the steps and the drawings use. The letters and numbers at the edge are the board's own.") }}

Many boards print letters along one edge and numbers along the other. They only help to find a hole again. On the usual
board the holes a to e beside one number are one row, already joined: two wires that must stay apart never go into holes
with the same number on the same side of the gap. No step of this manual names a row or a hole by such a letter.

### Hold the meter's tips with clip leads

{{ place("clip-leads") }}Many steps need the meter's two leads on two rows while your hands do something else: press a
button, turn a knob, cover a part, connect the battery. Two clip leads from the kit hold them
({{ ref("bench/kit", "What to buy") }}).

{{ figure("clip-lead-tip", "A clip lead holding a test lead's tip on a row: a short jumper wire stands in the row, one clip of the clip lead grips the jumper wire's free end, the other grips the test lead's tip. Beside it, the way without clip leads: the bare end of a jumper wire wound round the tip.") }}

1. Push a short jumper wire into the row, so that its other end stands up free.
2. Clip one end of a clip lead on the free end of the jumper wire, and the other end on the tip of the test lead.
3. Do the same for the other test lead in its own row. Check that neither clip touches the other clip or any other wire.

A clip lead's own colour does not matter. When a step says "clip the black lead on the ground row", it means a jumper
wire in the ground row and a clip lead from it to the tip of the black test lead; "the red lead" is the same with the red
test lead. The black lead goes on first, as in every measurement here. The clips go on, move and come off with the
supplies off. The jumper wire comes out with its clip, so that no bare end is left standing on the circuit. A tip held in
the hand may touch a row while the circuit runs, to read a voltage. Without clip leads, wind the bare end of a jumper
wire tightly round the tip, a few turns, and push its other end into the row.

Every circuit in this part is built on a breadboard, as {{ ref("practice/building", "How to build a circuit") }} describes.

**Read more.** {{ book() }}.
