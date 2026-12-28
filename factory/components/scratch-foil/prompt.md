Build a scratch card. The whole frame is covered in silver foil that comes off under the finger.

Look
- Under it, a prize in huge red type (#c0143c) on pink (#f7c5d8).
- On top, silver foil (#b9bbbf) with the word "scratch" printed all over it, a shade darker, and a fine grain.
- One band of light crosses the foil and moves with the pointer, as if the card were tilting. It only falls on foil that is still there.

How
- The foil is a hidden canvas. Scratching erases from it (destination-out). Every frame, copy it to the screen and paint the light on top with source-atop.
- Don't erase with a round brush. A nail leaves torn edges, so draw nine uneven lines side by side, with a random width and offset each time.
- Keep a 26 by 26 grid of what is still covered. Never read pixels back to measure it.

Behaviour
- Crumbs of foil jump out in the direction of the scratch, spin, shine and fall.
- When 58 % is gone, the rest fades in 700 ms, a phone vibrates, and "Another one" appears.
- With no input it scratches itself in a zigzag, waits 3 seconds and starts over.

Accessibility
- The prize is real text. Enter uncovers it all at once and the label then says what was under it. "Another one" is a real button.
- With prefers-reduced-motion there are no crumbs, no fade and no demo.

Canvas 2D, no libraries.
