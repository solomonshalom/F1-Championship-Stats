# UIBS MUN 2026 — Delegate Handbook

A ten-page A4 conference brochure for UIBS Model United Nations 2026, built as a
single self-contained HTML file and rendered to print-ready PDF.

Unrelated to the F1 stats app in the rest of this repository — it lives here
only because this is where the work was requested.

```
UIBS-MUN-2026-Handbook.pdf     ← print this (A4, 10pp, no margins)
UIBS-MUN-2026-Handbook.html    ← same document, self-contained, opens anywhere
src/brochure.template.html     ← edit this
assets/                        ← crest artwork, background keyed out to alpha
build.py                       ← inlines the artwork, renders the PDF
```

## Editing

Change the content or styling in `src/brochure.template.html`, then:

```bash
python3 build.py            # rebuilds the HTML and the PDF
python3 build.py --no-pdf   # HTML only
```

The build inlines `assets/uibs-crest.png` (cover and back cover) and
`assets/uibs-crest-mark.png` (running heads) as data URIs in place of the
`{{CREST}}` and `{{MARK}}` tokens, so the output HTML needs no other files.
PDF rendering uses headless Chromium; `build.py` looks for it in the usual
places and skips the PDF with a warning if none is installed.

## Placeholders to fill in

- Conference dates — cover and the fact box on page 2
- Secretariat contact — back cover
- Agendas marked *to be announced* — CCC, AIPPM, IPL, ICJ case
- IPC agenda — the source document reads only "Journalism and D"
- CCC third Executive Board member

## Notes on the design

Palette and type are taken from the conference crest: the oxblood of the
shield, the struck gold of the laurel, parchment stock. Cinzel (inscriptional
Roman capitals) sets the mastheads and committee titles, EB Garamond the
running text, Archivo Narrow the labels and Executive Board register.

Two things are deliberate rather than accidental and should stay that way if
the file is edited:

- The masthead is a **solid** gold, not a `background-clip: text` gradient —
  Chromium's print pipeline rasterises clipped-text gradients as a filled box.
- Committee shield tabs use a **solid** oxblood. The same print pipeline drops
  the gradient on every repeat of an element after the first, which left
  committees 2..n rendering as pale pink tabs.
