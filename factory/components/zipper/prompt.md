Build a zipper that opens the frame and shows what's behind it.

Look
- Blue cloth (#2457ff) over a yellow page (#ffd21f) with large black type. Brass teeth, a brass slider with a hanging tab, and a white dashed seam along each edge.

How
- Canvas 2D. Everything comes from one function: half the opening at height y. It's zero below the slider and grows above it, steep at first, then flat.
- Both cloth edges, the seams and every tooth read that function. Teeth from the two sides alternate, and each one turns with the slope of the edge, so they mesh when closed and fan out when open. Get the teeth right and the rest follows.
- The cloth throws a soft shadow on the page. A few folds start at the slider.

Behaviour
- Drag up and down. The slider follows with a little resistance. A phone ticks every few teeth.
- The tab hangs from the slider and swings when it moves or stops.
- Let go and it stays where it is. With no input for 3.5 seconds it opens and closes by itself.

Accessibility
- role="slider". The arrow keys move it.
- With prefers-reduced-motion there is no spring and no swing.

Plain JavaScript, no libraries.
