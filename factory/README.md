# Component Factory

Interactive pieces, and the prompt to rebuild each one.

| Piece | What it does | Made with |
|---|---|---|
| Fluted glass | A ribbed pane you slide over a photo | WebGL |
| Agent eye | One mark that listens, thinks and speaks | SVG |
| Turntable | A Blender render you can spin | Canvas |
| Stage curtain | Velvet that gathers when you pull it | WebGL |
| Peel a sticker | Grab an edge, lift it, put it somewhere else | Canvas |
| Receipt | It prints, it hangs, you tear it | HTML and CSS |
| Drop by drop | Type that drips and pulls itself together | WebGL |
| Hold to pour | A button you fill | Canvas |
| Halftone lens | The print turns back into the photo | WebGL |
| Split-flap board | Type on it and the flaps turn | HTML and CSS |
| Pull cord | Pull the string, the light goes on | Canvas |
| Zipper | Every tooth lets go in its turn | Canvas |
| Mercury | A drawing in liquid metal | WebGL |
| Machined dial | A knob with weight and clicks | Canvas |
| Still water | Touch the photo and it's a pond | WebGL |
| Elastic type | Letters make room for the pointer | HTML and CSS |
| Pile of tags | Filters you can pick up and throw | Canvas |
| Scratch foil | Silver that comes off under your finger | Canvas |

## Use one

Each folder in `components/` has:

- `prompt.md`: paste it into Claude or any coding assistant.
- `index.html`: the finished piece. No libraries and no build step.
- `meta.json`: name, colours and references.

Some pieces also have an image. Swap in your own.

## Run it

```
python -m http.server 8090
```

Open http://localhost:8090. Use a server, because WebGL can't read images from `file://`.

## Add one

1. Make a folder in `components/` with those three files.
2. Add it to `ORDER` in `tools/build.py`.
3. Run `python tools/build.py`.

What a piece needs: it works with touch, mouse and keyboard, it respects `prefers-reduced-motion`, it stops when it's off screen, and the prompt is enough to rebuild it without seeing the code.

Mobbin and 21st.dev are references. Nothing here is copied from them, and copied code won't be accepted.

## Licence

Code and prompts: MIT.

Not included in the MIT licence, all rights reserved: the photos, the Gota Fría and Kipu drawings, the eye logo and the band renders, by Felipe Ceballos. The fonts keep their own licences: Special Gothic (`assets/special-gothic-OFL.txt`) and Just Me Again Down Here.
