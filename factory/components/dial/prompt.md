Build a metal knob that feels machined: weight, notches and a click.

Look
- Warm gray (#d8d5cd). A turned aluminium knob, about half the frame, with a knurled grip and one orange mark (#e8380d).
- 41 lines around it. The ones up to the current value are orange. The number is below.

Material
- Turned metal reflects light in two bright fans opposite each other. Use a conic gradient with two light and two dark areas, and thin rings of light and dark on top.
- The fans stay still while the knob turns. Only the mark and the grooves move. If the reflection turns too, it looks like a sticker.
- The grip is 90 grooves. Each one gets its brightness from the direction it points to.

Behaviour
- Drag around the centre. It follows the change of angle, so it never jumps to the finger.
- 40 notches over 280 degrees. The knob sticks to each notch, then jumps to the next: distance to the notch, to the power of 1.9.
- Every notch gives a click (30 ms, made with Web Audio), a 4 ms vibration, and its line grows and settles.
- Let go fast and it keeps turning, loses speed and falls into a notch. It bounces a little at the ends.
- No sound before the first touch. With no input for 4 seconds it moves alone, in silence unless it was touched.

Accessibility
- role="slider". Arrow keys move one notch. The wheel works only when it has focus, so it never traps the page.
- With prefers-reduced-motion there is no spin after letting go.

Canvas 2D, no libraries.
