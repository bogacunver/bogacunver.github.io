# bogacunver.github.io

Personal website. Plain HTML and CSS, with no build step: GitHub Pages serves the `main` branch as it is.

- `index.html` is the home page. Each project has a page in `projects/`.
- `publications/` lists the papers, newest first. Each one links to its DOI.
- `css/site.css` holds the design: the colours for both themes at the top, then the parts of a page.
- `fonts/` holds the fonts and their licences, and `css/fonts.css` loads them. They used to come from Google Fonts; keep them here so visitors’ browsers don’t contact Google.
- `js/theme.js` picks day or night and runs the button in the header.
- `tools/draw.py` draws every picture as a grid of lit cells and writes it to `img/`. The one exception is `night-city-corner.webp`, a frame from the Night City app.

Preview it from this folder, then open http://localhost:4173:

```bash
python3 -m http.server 4173
```

## Adding a project

1. Draw its sleeve in `tools/draw.py`, a 24 × 24 grid that pictures something true about it. Light one more window in `street_wide` and `street_narrow`: amber if the project is still open, white if it has an answer. Then run `python3 tools/draw.py`.
2. Copy a page in `projects/`, and update the previous and next links on its neighbours.
3. Add it to `index.html`, and correct the number of windows in the street's description.
