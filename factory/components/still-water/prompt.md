Build a photo that behaves like the surface of water.

Look
- A photo fills the frame, like object-fit: cover. Water, sky or anything calm works best.
- Rings open where it's touched, cross each other and come back from the sides.

How
- Simulate the water in JavaScript on a small grid, about 26,000 cells. The next height of a cell is the average of its four neighbours, times two, minus its previous height, times 0.986 so it dies slowly. It's five numbers and it gives real waves.
- Run it in steps of 14 ms, so it moves at the same speed on a 60 Hz and a 120 Hz screen.
- Send the heights to a shader as a gray texture. The slope moves the point where the photo is read, and that's the refraction. Slopes that face the sky get light, the others get darker.

Behaviour
- Moving the pointer leaves a trail, stronger when it's faster. A tap is a stone.
- With no input for 2.5 seconds, drops fall on their own.
- Stop when it is off screen.

Accessibility
- role="img" with a description of the photo.
- With prefers-reduced-motion nothing falls by itself, moving does nothing, and a tap makes a small ring.

Plain WebGL, no libraries.
