# Billfold

A private, offline invoice and receipt maker. One page, no account, no upload — everything
you type stays in the browser's local storage on the device you typed it on.

Billfold produces a real print-ready document (A4 or US Letter) that you can send to a PDF
via the browser's own print dialog, and it can put a drawn or typed signature on it.

## Features

- **Invoice or receipt** in one form, with separate numbering for each type.
- **Line items** — add, delete (swipe left or tap ×, both undoable) and reorder by dragging
  the ⠿ handle or with the up/down arrow keys.
- **Money that behaves** — tax with a custom label, percent or fixed discount, shipping or
  extra fee, rounded to 2 decimal places at every line and in the totals.
- **Any currency** — USD, EUR, GBP, CAD, AUD, or a custom code and symbol before/after the
  amount, with a choice of number formats (`1,234.56`, `1.234,56`, `1 234,56`).
- **Four templates** — Minimal, Classic, Bold, Compact — plus accent colour (swatches or
  any hex), a sans/serif/mono document font, logo upload with position and size, and seven
  show/hide switches for the sections you do not need.
- **Signature** — draw with a finger or pen, or type a name.
- **Saved documents** — save, duplicate, edit and delete copies on the device, and export or
  import everything as JSON.
- **Autosave** — the document you are editing is written to local storage as you type, so a
  reload, a crash or the OS killing the tab does not lose your work.
- **Brand preset** — keep your business details, logo, colours, template and labels as the
  default for every new document.
- **Accessible** — real labels on every field, a focus trap and Escape handling on the
  customise sheet, `aria-pressed` segmented controls, and `aria-invalid` on bad numbers.

## Run it

No build step and no dependencies:

```sh
# either open the file directly
open index.html          # macOS   (xdg-open index.html on Linux, start index.html on Windows)

# or serve the folder, which is closer to how it is deployed
python3 -m http.server 8000
# then visit http://localhost:8000
```

## Structure

```
index.html          markup, and the <style id="pg"> page-size rule the print path rewrites
css/app.css         all app and document styling, including the print rules
css/fonts.css       @font-face declarations pointing at fonts/
js/app.js           all behaviour: state, totals, templates, storage, print
fonts/              Inter, Source Serif 4 and JetBrains Mono as local .woff2 files
```

There is no framework, no bundler and no runtime dependency. `js/app.js` is a single script
that must stay after the markup in `index.html`.

## How the output works

There is no PDF library. "Download PDF" sets `@page` to the chosen paper size and calls
`window.print()`; pick **Save as PDF** in the print dialog. On screens narrower than 1024px
the app switches to the preview pane first so the printed result matches what you see.

The preview is a real 794×1123px (A4) or 816×1056px (Letter) page element, scaled with a CSS
transform to fit the viewport, so what is measured for print is what is displayed.

## Where the data lives

Everything is in this browser profile's `localStorage`, under three keys:

| Key | Contents |
| --- | --- |
| `billfold.current` | the document being edited, written by autosave |
| `billfold.docs` | the saved documents list |
| `billfold.brand` | the brand preset applied to new documents |

Clearing site data removes all three. **Export all as JSON** in *Saved on this device* is the
only backup — take one before clearing browser data or moving to another device.

## Number input

Amount fields accept the separators you actually type: `1234.56`, `1,234.56`, `1.234,56`,
`1 234,56`, `12,5` and `.5` all parse. The last separator wins when both appear. Anything
that cannot be read is flagged with a red border and treated as zero instead of being
silently accepted, values below zero are clamped, and a percentage discount above 100% is
flagged.

## Known limitations

- There is no `manifest.webmanifest` or service worker yet, so the browser will not offer a
  real "Install app", and the **Offline ready** label relies on the browser's normal cache.
  The Install buttons only point at the browser's own *Add to Home Screen*.
- Long documents spill onto a second page; multi-page breaks are not tuned (the totals block
  and signature can land awkwardly).
- An uploaded logo is stored at its original resolution in every saved document. A large
  phone photo can exhaust the `localStorage` quota — resize it before uploading.
- The undo toast is single-slot and expires after a few seconds, so only the most recent
  delete can be undone.
- The JSON import input is not reachable by keyboard.
- Currency amounts always show two decimals, so zero-decimal currencies are formatted with
  `.00`, and month names in the default date format are English.

## Credits

Typefaces: **Inter** (Rasmus Andersson), **Source Serif 4** (Frank Grießhammer / Adobe) and
**JetBrains Mono** (JetBrains). All three are licensed under the SIL Open Font License 1.1 —
see [`fonts/README.md`](fonts/README.md). The app code itself has no license yet; add one
before you rely on it.
