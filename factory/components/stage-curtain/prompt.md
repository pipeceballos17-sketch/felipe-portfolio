Build a theatre curtain in deep red velvet that opens onto a page.

Look
- Two halves of cloth fill the frame. Behind them, a flat cream stage (#efe6d6) with very large black type.
- The folds are real shading, not a texture: two sine waves of different length along the cloth give a slope, the slope gives a normal, the normal takes one light from the upper left.
- Velvet is brightest where it turns away from you. Add a rim term, pow(1 - normal.z, 2.2), and keep the valleys dark.

How
- One fragment shader that draws the cloth and leaves the stage transparent, over normal HTML.
- Measure folds in cloth coordinates (position / current width of that half), not in screen pixels. Then opening it squeezes the same folds together and they get deeper. This is the whole trick.
- Cast a soft shadow from the cloth on the stage.

Behaviour
- Drag either half to open it. A tap opens or closes it. Let go halfway and it settles to the nearest end.
- It moves like something heavy: a slow spring (pull 0.0042, damping 0.93 per frame). The bottom arrives later than the top, in proportion to the speed.
- The cloth gives a little under the pointer.
- With no input for 6 seconds it opens and closes by itself.

Accessibility
- The canvas is a button with aria-pressed. Enter and Space toggle it. The stage is real text.
- With prefers-reduced-motion it jumps between open and closed.

Plain WebGL, no libraries.
