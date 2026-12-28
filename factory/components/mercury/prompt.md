Build a line drawing made of liquid metal that reacts to the pointer.

Look
- A drawing with thick strokes, in mercury, on flat light gray (#ccccc8). Use your own drawing as an SVG path.
- It has to look like metal, and metal is only what it reflects. Reflect a studio: bright ceiling, dark floor, a hard black line at the horizon, two strip lights. A gray gradient won't do it.
- A soft shadow, down and to the right.

How
- Draw the path once on a hidden canvas with a stroke around it and a small blur. The blur turns the lines into a field: high in the middle, low at the edge.
- In a fragment shader, metal is where the field is over 0.5. The direction of the field gives the side the surface leans to, and the height gives how much: round at the edge, flat on top. Reflect the view on that normal and read the studio.
- Add soft round fields for the drops. They join the drawing by themselves because fields add up.

Behaviour
- One drop of 30 px follows the pointer like a weight on a spring. Eight small ones orbit it, each a little later.
- When they touch the drawing they melt into it, and pull a neck when they leave.
- The drawing moves 3 or 4 px all the time, like something liquid held in place.
- With no input for 2.5 seconds the drops travel over the drawing alone.

Accessibility
- role="img" with a description.
- With prefers-reduced-motion the drawing is still, and drops appear only with the pointer.

Plain WebGL, no libraries.
