# VERAS

A watch brand concept. A hand-forged silver watch turns in the light as you scroll: the film moves with your scroll, a dial is chosen from four colourways, and a small store takes you through checkout.

## Features

- **Scroll-driven film:** the watch turns frame by frame with your scroll, with one sequence for desktop and one for portrait screens.
- **Four dials:** Viper, Obsidian, Abyss and Crimson, each with its own photo and note.
- **Workshop section:** close-up photographs of the spiked case and bracelet.
- **Bag and checkout:** add a dial to the bag, then go through a demo checkout.
- **Prices in rupees (₹).** Every dial is priced at ₹3,20,000. Checkout is a demo and does not take real payments.

## Run it

Requires Node.js 18 or newer. There is nothing to install.

```
npm start
```

Then open http://localhost:3006. Set `PORT` to use another port.

## Project layout

| Path | What it is |
| --- | --- |
| `index.html` | Page markup, styles and the film engine. |
| `framemap.js` | Maps scroll position to film frame. |
| `frames/`, `frames-hi/` | Desktop film frames at two sizes. |
| `frames-p/` | Portrait film frames. |
| `catalog/` | Dial, detail, mask and thumbnail images. |
| `checkout.js`, `checkout.css` | Bag and demo checkout. |
| `lenis.min.js` | Smooth-scroll library. |
| `server.js` | Small static server with range-request support. |

## Notes

- The film is about 500 MB of frames, so the first visit takes a moment to load.
- The "ÉPINE" name and the word-mask images were replaced with VERAS in the page text and logo. Any text baked into the film frames would still show the old name; a sample frame was checked and shows no text, only a star on the dial.
