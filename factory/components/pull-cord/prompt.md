Build a light switch that is a lamp with a cord you pull.

Look
- A dark blue-gray room (#20242c). A hanging lamp with a cone shade, and a thin cord with an orange handle (#e4532b) hanging from it.
- When it comes on, the whole wall turns warm (#f0d6a0), the shade glows and two cones of light open, one up and one down. The room changes, not just the bulb.

How
- Canvas 2D. The cord is a rope of 15 points: each one keeps its speed and gravity, then 26 passes per frame pull neighbours back to the same distance.
- The lamp hangs too. It's a slow pendulum, and the pull on the cord moves it.

Behaviour
- Grab the handle and pull. It clicks when the cord is 13 % longer than at rest, while you're still pulling, like a real one. It arms again when the cord goes back.
- Let go and the cord whips and swings until it stops.
- The light has a small flash when it comes on and goes out faster than it comes on. A phone vibrates for 12 ms.
- With no input for 4 seconds, something tugs the cord every 3.4 seconds.

Accessibility
- role="switch" with aria-checked. Space and Enter pull the cord.
- With prefers-reduced-motion the light changes at once and the cord stays still.

Plain JavaScript, no libraries.
