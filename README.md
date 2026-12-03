# Billfold

A private, offline invoice and receipt maker. One page, no account, no upload — everything
you type stays in the browser's local storage on the device you typed it on.

Billfold produces a real print-ready document (A4 or US Letter) that you can send to a PDF
via the browser's own print dialog, and it can put a drawn or typed signature on it.

## Features

- **Invoice or receipt** in one form, with separate numbering for each type.
- **Line items** — add, delete (swipe left or tap ×, both undoable) and reorder by dragging
  the ⠿ handle or with the up/down arrow keys. Any item can be **locked**: a locked row
  cannot be moved, deleted or edited, so a line you have agreed with a client cannot be
  changed by a stray swipe or keypress mid-scroll. On phones the rows lay themselves out as
  cards, with a visible Qty / Unit price label above each field.
- **New items start empty.** A fresh row has no numbers in it — Qty and Unit price show
  `1` and `0.00` as grey placeholders, so you type straight in instead of clearing a value
  first. Leaving Qty empty means 1, leaving Unit price empty means 0.
- **Money that behaves** — tax with a custom label, percent or fixed discount, shipping or
  extra fee, rounded to 2 decimal places at every line and in the totals.
- **Any currency** — USD, EUR, GBP, CAD, AUD, or a custom code and symbol before/after the
  amount, with a choice of number formats (`1,234.56`, `1.234,56`, `1 234,56`).
- **Four templates** — Minimal, Classic, Bold, Compact — plus accent colour (swatches or
  any hex), a sans/serif/mono document font, logo upload with position and size, and eight
  show/hide switches for the parts you do not need — including the **logo itself**, so you
  can print a plain letterhead. Turning the logo off also pulls the business block flush to
  the right margin, so the header stays deliberate rather than showing an empty notch.
- **Signature** — draw with a finger or pen, or type a name. Either way the mark sits above
  the rule with "Authorised signature" beneath it; a typed name shrinks to fit one line
  (down to 16px, then wraps) and a drawn image keeps its aspect ratio instead of overflowing
  the block.
- **Saved documents** — save, duplicate, edit and delete copies on the device, and move them
  between devices as JSON: export the whole list in one file, export a single document from
  its card, or drop a `.json` file anywhere on the saved page to import it.
- **Autosave** — the document you are editing is written to local storage as you type, so a
  reload, a crash or the OS killing the tab does not lose your work.
- **Brand preset** — keep your business details, logo, colours, template and labels as the
  default for every new document.
- **Accessible** — real labels on every field, a focus trap and Escape handling on the
  customise sheet, `aria-pressed` segmented controls, and `aria-invalid` on bad numbers.

## Line items on a phone

![Line items on a 360px phone](docs/line-items-phone.png)

Each item is a card: drag handle on the left, description across the top, the padlock and ×
stacked on the right, then **Qty** and **Unit price** side by side with a visible label above
each, and the line amount right-aligned under a dashed rule.

- Every control is at least 44×44px, and the layout is measured clean at 320, 360, 414 and
  768px wide: no horizontal scrolling, nothing clipped at the right edge.
- Tap the padlock to freeze a row. A locked row gets a dashed border, muted fields and a
  filled padlock, and it refuses to be dragged, swiped, deleted or edited — the attempt says
  why rather than failing silently. **Lock all items** freezes the whole list.
- Locks are part of the document: they persist through autosave, saved documents, duplicates
  and JSON backups. A backup written before locks existed still imports — rows without the
  flag come back unlocked.
- Swiping only starts after 12px of mostly-horizontal movement, so scrolling no longer drags
  a row sideways by accident.
- Both scrollers declare `scroll-padding-bottom` for the sticky total bar, so focusing a field
  near the bottom scrolls it clear of the bar instead of leaving it hidden underneath.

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
index.html          markup, <style id="pg"> (the print page-size rule) and the head links
css/app.css         all app and document styling, including the print rules
css/fonts.css       @font-face declarations pointing at fonts/
js/app.js           all behaviour: state, totals, templates, storage, print, install, SW
manifest.webmanifest  name, colours and icons for installing to a home screen
sw.js               service worker: precaches the shell and serves it offline
icons/              icon-192/512, a maskable 512, apple-touch-icon and icon.svg source
fonts/              Inter, Source Serif 4 and JetBrains Mono as local .woff2 files
tools/icon.html     renders the PNG icons (see "Regenerating the icons")
.nojekyll           tells GitHub Pages to serve the files as-is
```

There is no framework, no bundler and no runtime dependency. `js/app.js` is a single script
that must stay after the markup in `index.html`.

## Install it on your phone

Open the site once in Chrome, Edge or Samsung Internet on Android, or in Safari on iOS.

- **Chromium browsers** show an install prompt, and the **Install app** button (in the ⋮ menu
  and on the banner) opens the real browser dialog. Once installed it launches standalone,
  without an address bar, and works with no connection.
- **iOS Safari** has no install API, so the button explains the manual route instead: Share →
  *Add to Home Screen*. The `apple-touch-icon` and Apple's standalone meta tags are in place.

Both paths use `manifest.webmanifest`, and the menu pill reads **Offline ready** once the
service worker is caching the app.

## Offline behaviour

`sw.js` precaches the whole shell (markup, CSS, JS, fonts, icons, manifest) on the first
visit, so the app opens and works with no network. It is also what makes the PWA installable.

- **Pages** are network-first, so an ordinary reload always picks up a new deploy and falls
  back to the cached copy only when the network fails.
- **Assets** are stale-while-revalidate: served from cache immediately, refreshed in the
  background.
- To force a clean refresh of everything at once, change `VERSION` at the top of `sw.js`; the
  previous cache is deleted on activate.

The app itself never needs a connection: documents live in `localStorage`, not on a server.

## Regenerating the icons

`tools/icon.html` draws one icon from its query parameters; it is screenshotted headlessly:

```sh
python3 -m http.server 8833 &
chromium-browser --headless=new --hide-scrollbars --default-background-color=00000000 \
  --force-device-scale-factor=1 --window-size=512,512 --virtual-time-budget=4000 \
  --screenshot=icons/icon-512.png "http://127.0.0.1:8833/tools/icon.html?s=512&r=0.22&g=0.58"
```

`s` is the size, `r` the corner radius as a fraction of the size (`0` is full bleed, which
maskable icons need) and `g` the glyph size as a fraction of the size. The shipped files use
`192 r=0.22 g=0.58`, `512 r=0.22 g=0.58`, `512 r=0 g=0.44` (maskable) and `180 r=0 g=0.58`
(apple-touch-icon). `icons/icon.svg` is the same artwork as vector source.

## Printing to PDF

There is no PDF library. **Download PDF** sets `@page` to the chosen paper size and calls
`window.print()`; pick **Save as PDF** in the print dialog.

Two dialog settings decide whether the browser decorates your invoice:

- **Margins: None.** The app already asks for `@page{margin:0}`, which is what suppresses the
  browser's own header and footer — the web address along the top and the date, page number
  and URL along the bottom. If you override the margin, the browser has room to add them back.
- **Headers and footers: off.** Belt and braces; the first time you print, Billfold shows a
  reminder of both settings.

The document file name comes from the invoice number, so a saved PDF arrives as
`INV-0042.pdf` rather than the site name. Only the page itself is printed: the app bar,
buttons, hints and toasts are all hidden by the print stylesheet.

### Long documents

A document that runs past one page is paginated deliberately rather than left to the browser:

- **Column labels repeat.** The items table is a real `<table>` with a `<thead>`, set to
  `display: table-header-group` in print, so *Description / Qty / Unit price / Amount* sit at
  the top of every continuation page.
- **A running strip repeats.** The table carries a print-only `<tfoot>` with
  `display: table-footer-group` holding the invoice number and business name
  (`INV-0042 · Alder & Finch Studio`). It is `display: none` on screen, so it never shows in
  the app or the preview. A table footer group is the cross-browser way to repeat a strip on
  every page — Chrome, Safari and Firefox all repeat header and footer groups, unlike
  `position: fixed` content, which not every engine repeats.
- **Blocks stay whole.** Rows, the header band, the title, the totals, payment details, notes
  and the signature all declare `break-inside: avoid`, section headings `break-after: avoid`,
  and the signature `break-before: avoid`, so page 2 never opens on half a totals bar or a
  split signature.

### Tight spacing

**Customise → Tight spacing** shaves ~90px of vertical air (sheet padding, block margins, cell
padding). When a document runs a few rows past one sheet, this pulls it back onto the page
instead of printing a near-empty second one. Measured with the real paginator: A4 at 6 rows
goes 2 pages → 1, A4 at 30 rows 3 → 2, Letter at 5 rows 2 → 1.

The preview line above the buttons says which side of the line you are on — *"This runs past
one page — turn on Tight spacing"*, *"Tight spacing: this fits on 1 page"*, or *"Tight spacing
is on, but this still runs past one page"*.

**Why it is a switch rather than automatic.** The automatic version was built first: measure
the document, and if it lands within ~60px of a page boundary, tighten it. Two things make that
prediction unreliable exactly at the boundary, both measured with the real paginator over CDP:

1. `.doc`'s `min-height` floors the height the screen reports, so a document that overruns the
   sheet looks identical to one that fits — 5 rows and 3 rows both measure 1123px on A4.
2. The print-only running strip is absorbed by that floor on some documents and not others: on
   A4 a three-row document still prints one page with the strip, while on Letter a five-row
   document at the same height relative to its sheet prints two.

A height-per-page formula calibrated on 24 measured documents matched 22 of them; both misses
were at the boundary. Guessing wrong silently changes the spacing of an invoice, so the
decision stays yours and the note reports the consequence instead.

## How the preview works

The preview is a real 794×1123px (A4) or 816×1056px (Letter) page element, scaled with a CSS
transform to fit the viewport, so what is measured for print is what is displayed. On screens
narrower than 1024px, pressing **Download PDF** switches to the preview first, so you see the
page exactly as it will print before the dialog opens.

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

- **iOS Safari** cannot be prompted to install: use Share → *Add to Home Screen*. The Install
  buttons say so rather than doing nothing, and the app detects standalone mode so the prompt
  is not offered twice.
- A document that overruns its sheet by a few rows prints a short second page unless **Tight
  spacing** is on. Nothing shrinks automatically — a wrong automatic decision would change the
  spacing of a real invoice without saying so, so it stays your call.
- An uploaded logo is stored at its original resolution in every saved document. A large
  phone photo can exhaust the `localStorage` quota — resize it before uploading.
- The undo toast is single-slot and expires after a few seconds, so only the most recent
  delete can be undone.
- Import merges by document id: importing the same file twice updates in place rather than
  duplicating, but two different files that contain the same id will overwrite each other.
- Currency amounts always show two decimals, so zero-decimal currencies are formatted with
  `.00`, and month names in the default date format are English.
- A locked line still has a visible padlock and a dimmed ×, but it is not a security boundary:
  anyone can unlock it. It exists to stop accidents, not to enforce anything.
- After you change `css/app.css` or `js/app.js`, hard-reload while the service worker is
  registered — it serves the cached copy first (stale-while-revalidate), so an ordinary
  reload can appear to ignore your edit.

## Credits

Typefaces: **Inter** (Rasmus Andersson), **Source Serif 4** (Frank Grießhammer / Adobe) and
**JetBrains Mono** (JetBrains). All three are licensed under the SIL Open Font License 1.1 —
see [`fonts/README.md`](fonts/README.md). The app code itself has no license yet; add one
before you rely on it.
