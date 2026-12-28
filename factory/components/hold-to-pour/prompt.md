Build a press-and-hold button that fills with liquid. The whole frame is the button.

Look
- Warm paper (#e9e2d2) with one word filling the width: "Hold", dark red (#5a0a1e). The liquid is flat hibiscus red (#b3123d).
- Under the surface the same word turns to paper colour, cut exactly along the wave.

How
- Canvas 2D. The surface is a row of 110 springs. Each one is pulled back to level and towards its two neighbours. Three passes per frame. That is all it takes for real ripples that bounce off the sides.
- Draw the word twice: dark over the paper, then light inside a clip with the shape of the liquid.

Behaviour
- Hold: a thin stream falls where the pointer is, pushes the surface down there and sends waves both ways. It takes 2.4 seconds to fill. Move while you hold and the stream leans and follows.
- Bubbles rise from where it lands.
- Let go early: it stops and drains slowly, so you can carry on.
- Full: the word changes to "Full", a phone vibrates for 20 ms, and that is when the action runs. After 1.5 seconds it empties.
- Moving the pointer through the liquid stirs it.

Accessibility
- One real button. Hold Space or Enter. Losing focus counts as letting go. "Full" is announced with role="status".
- With prefers-reduced-motion the level goes up as a straight line, with no waves or bubbles.

Plain JavaScript, no libraries.
