Build a pile of filter tags with weight. You can pick them up, throw them and press them.

Look
- Twelve flat, bright capsules with large semibold text on warm paper (#ece9e1). They fall in and pile up at the bottom. No shadows: the colours and the overlaps are enough.
- A chosen tag gets a double ring, dark outside and light inside.

How
- Canvas 2D and a small physics loop, no engine. Each tag is a rigid body with speed and spin. For contact, treat it as a row of circles.
- For each pair find the two closest circles. If they're too close, push the tags apart at that point, with friction and a little bounce. Bounce only above 160 px/s, or the pile never rests.
- Fixed steps of 8 ms, 5 contact passes per step.

Behaviour
- Grab a tag and it hangs from the exact point you grabbed. Let go while moving and it flies.
- A tap (less than 6 px of movement) turns the filter on or off, and the tag hops.
- With no input for 5 seconds the whole pile jumps.

Accessibility
- Canvas text can't be read, so there are twelve real buttons behind it with aria-pressed. Both change the same state.
- With prefers-reduced-motion the pile is already settled and nothing jumps.

Plain JavaScript, no libraries.
