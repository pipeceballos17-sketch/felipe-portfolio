Turn an eye logo into the state indicator of an AI assistant. One mark, no text needed: rest, listen, think, speak.

Look
- Three flat shapes in off-white (#f4f4f2) on charcoal (#1d1d1c): an upper lid, a lower lid and an oval pupil. Use the paths below. No glow, no gradient, no particles.
- It fills most of the frame. The four states are plain text buttons underneath.

Behaviour
- Rest: the pupil follows the pointer. A blink every 1.8 to 5 seconds, 95 ms shut.
- Listen: the lids open and the pupil grows and shrinks with the microphone level.
- Think: the lids half close and the pupil jumps between five places on a line, every 240 to 660 ms, like someone reading or remembering. Jumps, not a smooth sweep.
- Speak: the lids move apart with the voice level and the pupil stretches with them, so the eye works as a mouth.
- Every value (lid positions, pupil position, pupil width and height) is its own spring. States only change the targets, so any state can interrupt any other.
- With no input for 9 seconds it goes through the states alone. That is only for the demo.
- Read the level from an AnalyserNode. Ask for the microphone when the person presses Listen, never on load.

Accessibility
- The states are buttons with aria-pressed. The drawing is aria-hidden. In a real assistant announce the state with role="status".
- With prefers-reduced-motion each state is a still pose.

Paths, viewBox 0 0 56.4 46.5
Upper lid: M56.3946 19.9946C56.3946 31.0374 43.7703 10.1933 28.1973 10.1933C12.6244 10.1933 0 31.0374 0 19.9946C0 8.95191 12.6244 0 28.1973 0C43.7703 0 56.3946 8.95191 56.3946 19.9946Z
Lower lid: M0 26.448C0 15.4052 12.6244 36.2493 28.1973 36.2493C43.7703 36.2493 56.3946 15.4052 56.3946 26.448C56.3946 37.4907 43.7703 46.4426 28.1973 46.4426C12.6244 46.4426 0 37.4907 0 26.448Z
Pupil: ellipse, centre 28.2 23.2, radius 10.97 by 8.29

SVG and plain JavaScript, no libraries.
