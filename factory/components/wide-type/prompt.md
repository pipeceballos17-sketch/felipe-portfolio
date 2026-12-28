Build a poster of three short words that always fills the frame. The letters near the pointer grow and the others make room.

Look
- Black bold capitals on flat red (#e4371b), edge to edge, with a small even gap (8 to 16 px) between letters and lines.
- No empty space anywhere, at any moment. That is what makes it feel solid.

How
- Three rows in a column flexbox. Each row is a flexbox of letters. Only flex-grow changes, so the browser does the sharing.
- Each letter is an SVG with preserveAspectRatio="none" and a viewBox cut exactly to the ink of that letter. Measure it with canvas measureText. With the normal line box there would be gaps above and below.
- An I and a space get a smaller share.

Behaviour
- The share of each letter depends on its distance to the pointer, in a bell curve: 0.34 far away, 3.1 under it. Rows do the same with height.
- Every share is a spring (stiffness 120, damping 13), so letters overshoot a little and settle.
- With no input for 2.5 seconds a slow curve moves through the words.

Accessibility
- role="img" with the sentence as its label. The arrow keys move the big spot.
- With prefers-reduced-motion all letters are equal until someone moves the pointer.

HTML, CSS and a little JavaScript, no libraries.
