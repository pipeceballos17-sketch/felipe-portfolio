Build a receipt that prints out of a slot and has to be torn off.

Look
- Flat orange (#fe5200), a black slot 20 px tall near the top, and a warm white receipt (#fbfaf6) coming out of it. The bottom edge is cut in 14 px teeth, made with a CSS mask.
- Set it like a real receipt: a big title, small lines with dashed rules, one huge total, a barcode made of stripes.

Behaviour
- Printing isn't smooth. The paper moves 9 to 18 px, stops for 34 ms, moves again, and about one line in ten waits longer. It shakes a third of a degree. A steady slide looks like a drawer. The stops make it a printer.
- When it's done it hangs from the slot like a pendulum (stiffness 46, damping 2.6).
- Pull sideways and it swings, up to 13 degrees. Pull down and it only gives 16 px, because paper doesn't stretch.
- Past 74 px it tears and stays in your hand. Let go and it falls with the speed you gave it, turning. The next one starts to print.
- With no input it tears by itself after 2.6 seconds. That is only for the demo.

Accessibility
- The receipt is real text and can be focused. Enter tears it.
- With prefers-reduced-motion the receipt is just there. No printing, no swing.

HTML, CSS and a little JavaScript, no libraries.
