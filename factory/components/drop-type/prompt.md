Build large type made of ink that drips.

Look
- Two lines of very large, tight, semibold type, black (#111) on off-white (#efeeec). A thin pool of the same ink at the bottom.
- Everything is one flat colour. No shine, no gradient, no shadow. The shape does the work.

How
- Draw the words once on a hidden canvas with a small blur (1.7 % of the font size) and use it as a texture. The blur turns the letters into a field.
- In a fragment shader add up the field of the letters, one soft round field per drop (exp(-d² / r² * 0.69)) and the pool. Paint ink where the sum is over 0.5. Because the fields add up, a drop grows a neck before it leaves the letter and joins the pool when it lands.
- Read the hidden canvas to find the lowest ink in each column. Drops can only hang from there.

Behaviour
- A drop swells on the edge of a letter, sags, lets go and falls with gravity (2300 px/s²). Landing sends one ripple through the pool and raises it a little.
- Move the pointer across the word and drops follow it. Press for three at once.
- On its own, a drop falls every 0.3 to 1.2 seconds. 14 drops at most.

Accessibility
- The canvas is a button, and its label includes the words. Enter and Space release a drop.
- With prefers-reduced-motion nothing drips until someone asks.

Plain WebGL, no libraries.
