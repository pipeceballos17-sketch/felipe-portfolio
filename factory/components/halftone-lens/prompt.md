Build a photo printed in halftone dots that turns back into the real photo around the pointer.

Look
- One black ink (#0e0e0e) on warm paper (#f1efe9). Round dots on a grid turned 45 degrees, about 96 dots across.
- Dark areas have dots so big that they join. Light areas are almost bare paper.
- Around the pointer the colour photo comes through. There is no circle with an edge: every dot opens on its own, a full window near the pointer and a pinhole further out.

How
- One fragment shader. For each pixel find its cell, read the photo once at the centre of the cell, and draw a dot with radius sqrt(1 - brightness) * 0.74.
- For the reveal, measure the distance from the centre of the cell to the pointer, not from the pixel. That value is the radius of the window in that cell.

Behaviour
- The lens follows the pointer with easing, 11 % per frame.
- Press and hold: the lens grows until the whole photo is back. Let go and it returns to ink.
- With no input for 2.5 seconds it wanders on a slow curve.

Accessibility
- role="img" with a description of the photo.
- With prefers-reduced-motion it doesn't wander.

Plain WebGL, no libraries.
