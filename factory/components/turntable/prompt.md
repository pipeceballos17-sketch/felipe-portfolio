Build a product turntable: a 3D render you can spin with a finger, made from still frames.

Frames
- In Blender put the product under one empty and turn the empty, not the camera. The lights and the floor stay still, so the reflections slide over the object as it turns. That is what makes it look real.
- 60 frames, one every 6 degrees, 900 px square, white studio floor, WebP. The whole set is under 1 MB.

Behaviour
- Drag sideways: 80 % of a turn for the full width of the frame. The object follows the finger 1:1.
- Let go and it keeps spinning and slows down (time constant 620 ms). If the finger stopped before letting go, it stays there.
- With no input for 2.6 seconds it turns slowly, 8.5 frames per second.
- Draw on a canvas and only when the frame number changes. Vertical scroll must still work on touch: touch-action: pan-y.

Accessibility
- role="slider" with the angle as its value. Left and right arrows turn it 12 degrees.
- With prefers-reduced-motion it only moves when someone moves it, with no spin after.

Plain JavaScript, no libraries.
