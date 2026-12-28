Build a pane of fluted (ribbed) glass that slides over a photo.

Look
- The photo fills the frame, like object-fit: cover. Use a dark photo with one clear subject.
- The pane is full height and 56 % of the width, 860 px at most, with vertical ribs about 46 px wide.
- Each rib is a half cylinder, so it repeats a flipped, squeezed slice of what is behind it. That repetition is what makes it read as glass. A plain blur doesn't.
- Where two ribs meet there is a dark line. Each rib catches a thin light on its left side. The pane has a bright 1.5 px edge and throws a soft shadow on the photo.

How
- One fragment shader on a full-screen triangle. For a pixel at position u (-0.5 to 0.5) across its rib, sample the photo at rib centre - (2u * |2u|) * rib width * 1.9.
- Average 7 samples along x for the thickness of the glass.

Behaviour
- The pane follows the pointer with easing: 9 % of the distance per frame.
- With no input for 3.5 seconds it drifts from side to side on its own.
- Stop drawing when it is off screen.

Accessibility
- The canvas is role="slider" with a label. Left and right arrows move the pane.
- With prefers-reduced-motion it doesn't drift.

Plain WebGL, no libraries.
