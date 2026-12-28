Build a split-flap board, like the ones in old airports, that you can type on.

Look
- 3 rows of 11 cards on near black (#141414). Cards #262625, letters warm white (#f2efe6), semibold, almost filling the card. A 2 px black line across the middle of each card.
- The bottom half is one step lighter than the top half. That small difference makes the hinge visible.

How
- Each card has four halves: the next top (behind), the current bottom (behind), a falling top and a landing bottom.
- One step: the falling top turns from 0 to -90 degrees and gets darker. Then the landing bottom turns from 90 to 0 with the next letter.
- The cards only go forward through the alphabet, one at a time, like the real machine. To go from B to A it passes through everything. Never jump to the letter.

Behaviour
- 17 ms per half while it's far from the letter. The last three cards slow down, 46, 72 and 98 ms, and the last one bounces a little.
- Each column starts 34 ms after the one before, each row 90 ms.
- Click and type: the board follows you letter by letter and wraps whole words. Enter clears the line.
- With no typing for 12 seconds it goes back to its own messages, one every 6 seconds.

Accessibility
- A real input with a label. The board is role="img" and its label is the current message.
- With prefers-reduced-motion the letters change without turning.

HTML, CSS and the Web Animations API, no libraries.
