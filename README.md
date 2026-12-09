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
- **Eight templates** — Minimal, Classic, Bold, Compact, Ledger, Frame, Split and Stripe —
  plus accent colour (swatches or any hex), a sans/serif/mono document font, and ten
  show/hide switches for the parts you do not need.
- **An alternating logo slot, not a placeholder.** Nothing is drawn until you upload a logo:
  the header simply starts with the business block, so no invented monogram ever reaches a
  client. Hiding the logo pulls the business block flush to the right margin, so the header
  stays deliberate rather than showing an empty notch.
- **Watermark** — upload an image and set its opacity, size and placement (centred, top,
  bottom or tiled). It is greyscaled and sits on its own layer behind the content, and it
  repeats on every printed page rather than only the first.
- **Payment links** — up to two labelled links (Stripe, PayPal, Wise, a bank page, `mailto:`
  or `tel:`) printed with the payment details. They stay clickable in the PDF, and the bare
  address prints underneath so a paper copy still tells the client where to pay. Only
  `http(s)`, `mailto` and `tel` are accepted; anything else is flagged on the field and left
  out of the document rather than written in as a live link.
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
- **MIT licensed** — read it, fork it, sell it, self-host it. The app is a folder of static
  files with no build step, so the licence is the only thing between you and running it
  yourself.
- **Following and sharing** — an RSS 2.0 feed generated from the same table as the cards, so
  it cannot go stale, and a share row on every post: copy link, Email, X and LinkedIn as plain
  links. No share widgets, so no third-party requests.
- **A blog** — thirty posts on invoicing and privacy, in a card grid that is three columns on
  a desktop, two on a tablet and one on a phone. Every card has a 16:9 cover, a title, a
  two-line excerpt and **Read more**, and the feed reveals six at a time behind **Load more**.
  All the cards are in the markup, so the page is crawlable and works with JavaScript off.
- **Three more pages** — About, Privacy and Contact are plain static HTML. About explains
  what the tool does and, more usefully, what it deliberately does not do; Privacy names every
  storage key and every third party; Contact is a Formspree form with a no-JavaScript path.
- **Findable, and honestly described** — canonical URLs, Open Graph and Twitter cards, a
  `robots.txt`, a `sitemap.xml`, and schema.org JSON-LD. No invented aggregate ratings, no fake
  review counts: the schema says what the app is, that it is free, and where the source lives.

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
index.html          markup, <style id="pg"> (the print page-size rule), head links and JSON-LD
blog.html           the feed: a responsive card grid with Load more
blog-*.html         thirty posts, one static file each
feed.xml            RSS 2.0, generated from the same table of posts
about.html          what the tool is, what it does not do, and seven questions answered
privacy.html        every storage key, every third party, and how to delete all of it
contact.html        the Formspree form, with a plain-POST path for no-JavaScript
css/app.css         all app and document styling, including the print rules
css/pages.css       styling for the three static pages (separate, so the app is unaffected)
css/fonts.css       @font-face declarations pointing at fonts/
js/app.js           all behaviour: state, totals, templates, storage, print, install, SW
js/contact.js       progressive enhancement for the contact form only
js/blog.js          the Load more behaviour for the feed
js/share.js         copy-link and native share on a post
img/blog/           thirty 16:9 SVG covers, hand-authored, about 1.5 KB each
manifest.webmanifest  name, colours and icons for installing to a home screen
sw.js               service worker: precaches all four pages and serves them offline
robots.txt          inert at this path: robots.txt is only read at the host root, which this
                    deployment does not own. Kept to document intent; move it to the root on
                    your own domain
sitemap.xml         the four public URLs
icons/              icon-192/512, a maskable 512, apple-touch-icon and icon.svg source
LICENSE             MIT
docs/og-card.png    1200x630 social card, rendered from tools/og.html
tools/build-blog.py  generates blog.html and blog-*.html from one table of posts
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
  back to the cached copy only when the network fails. There are thirty-five documents now, and
  they are cached *by their own URL*: the earlier version stored every navigation under the key
  `index.html`, which would have made `/about.html` open the editor once offline. The app shell
  is still the last resort, for a page that was never cached.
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

The social card is the same trick, at 1200×630:

```sh
chromium-browser --headless=new --hide-scrollbars --force-device-scale-factor=1 \
  --window-size=1200,630 --virtual-time-budget=4000 \
  --screenshot=docs/og-card.png "http://127.0.0.1:8833/tools/og.html"
```

It is a static document on purpose — no animation and self-hosted fonts — so it renders the
same on any machine.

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

## Templates

Eight, chosen from the swatch grid in Customise. They share one layout, so everything below
applies to all of them — only the type, rules and header treatment change.

![Template picker](docs/templates.png)

| Template | Reads as |
| --- | --- |
| Minimal | Light and quiet: thin rules, no filled blocks |
| Classic | A double rule under the header, serif title |
| Bold | A solid accent header band and a very large title |
| Compact | Tighter type and padding, for short documents |
| Ledger | Ruled and serif, small-caps business name, double rule over the total |
| Frame | A border around the sheet, title centred |
| Split | An accent rail beside the header, totals ruled off full width |
| Stripe | An accent edge down the left, zebra rows |

## Watermark

Customise → **Watermark** takes any image and four controls: **opacity** (0–100%, default
12%), **size** (10–100% of the sheet width), **placement** (centred, top, bottom, tiled) and
a switch to turn it off without losing the file.

The mark is greyscaled and drawn on its own layer *behind* the content — it cannot sit over
a number and make an invoice unreadable, and the totals bar still paints above it. In print
the layer switches to `position: fixed`, which is what makes it repeat on every page; an
absolutely positioned layer would be stranded on page 1.

![Watermark on a printed page](docs/watermark-print.png)

## Payment links

The *Payment info* card takes two links. Each is a label plus a URL; the label becomes a pill
and the URL prints beneath it in small type.

Links are validated rather than trusted: only `http://`, `https://`, `mailto:` and `tel:`
survive. Anything else — `javascript:`, a bare `example.com`, a `data:` URI — is marked
invalid on the field and left out of the document, so a hostile or mistyped value can never
become a clickable button in someone else's PDF. Download PDF keeps the links as real PDF
link annotations, so they are tappable on screen as well as readable on paper.

## Clearing everything

**Clear all data** is in two places, because a privacy control nobody can find is not a
privacy control:

- **⋮ menu → Clear all data…**, one tap from the editor whatever you are doing.
- **Saved on this device**, in its own bordered card at the bottom of the list — deliberately
  not in the same row as Save / Export / Import, where a destructive control next to three
  safe ones is a trap.

Both open the same confirmation dialog (`role="alertdialog"`, focus on **Keep my data**, Escape
and a scrim tap to cancel). **Delete everything** is the outlined red button, never the filled
primary — the safe choice is the one that looks like the obvious next step.

Confirming disables autosave first (`ready = false`) so the debounced write cannot put the
document back on the way out, removes every Billfold key, then reloads into an empty form and
says so. The dialog spells out what goes — the document being edited, every saved document,
the brand preset, logo, watermark and signature — and that there is no copy to restore,
because there is no server.

## The other three pages

Static HTML, no framework, no build step. They share `css/pages.css` and the same tokens as the
app, so they read as the same product, and they carry the same header and footer navigation as
the ⋮ menu — every page can reach the editor in one tap.

- **about.html** — why the tool exists, how it works in about fifteen lines, and *what it does
  not do*: no payment processing, no accounting, no sync, no recovery, no archive of what you
  made, no tax advice. Then seven questions answered in `<details>` accordions.
- **privacy.html** — the short version first, then a table of the six `localStorage` keys, the
  two things that ever leave the device (the contact form, and GitHub's host logs), the list of
  what we do not do, and how to delete everything without asking anyone.
- **contact.html** — the form, what to expect, and a note that no document can be attached
  because the app has no network code at all.

All three print as plain prose: the header, the footer nav and the buttons are hidden in print
and outbound links print their URL in brackets so a paper copy still tells you where to go.

## The contact form

The form posts to **Formspree** at `https://formspree.io/f/xnpvabdp`, and that string appears in
exactly one place: the `action` attribute in `contact.html`. A fork changes it there and nowhere
else.

- **No JavaScript, still works.** The markup is a plain `<form method="POST">`; `js/contact.js`
  only intercepts it to avoid the page reload. Native validation runs either way, and Formspree's
  `_next` sends people back to `contact.html?sent=1`, where a thank-you is shown.
- **It refuses rather than pretends.** If the endpoint is missing or still a placeholder, the
  button is disabled and says *Form not connected yet*, and the status line explains where to set
  it. The guard checks the id against a deny list, not just its shape — `REPLACE_ME` matches a
  naive "looks like an id" test, which is exactly how a fork would otherwise ship a form that
  accepts a message and quietly drops it.
- **Errors come from Formspree, not from us.** A 422 body is read as `{errors:[{field,message}]}`
  and the messages are shown as given, with the named field marked `aria-invalid`. A network
  failure says so plainly and re-enables the button.
- **A honeypot** (`_gotcha`, hidden, `tabindex="-1"`, `aria-hidden`) absorbs naive spam bots.
- **The privacy cost is stated on the page**, not buried: Formspree receives what you typed plus
  your IP address and browser details, and the page asks you not to put invoice or client details
  in a message. This is the only part of Billfold that sends anything anywhere.

## The blog

`blog.html` lists thirty posts; each post is its own static file (`blog-invoice-number.html` and
so on). There is no Jekyll, no generator at runtime and no dependency: the pages are generated
once, committed, and served as-is.

**The grid.** Three columns above 1024px, two to 680px, one below. Each card is a 16:9 SVG
cover, a date and topic, a title, an excerpt clamped to exactly two lines, and a **Read more**
link pinned to the bottom so every card in a row is the same height. The excerpt uses
`-webkit-line-clamp`, so it degrades to full text rather than clipping mid-sentence.

**The covers** are hand-authored SVGs in `img/blog/`, about 1.5 KB each — one geometric motif
per post, in the app's own palette. They stay sharp at any density, print cleanly, need no
network and add nothing meaningful to the cache.

**Load more, not pagination.** All nine cards are in the markup and visible; `js/blog.js` then
hides all but the first six, so with JavaScript off the page simply shows everything. Pressing
**Load more** reveals the next batch in place: no reload, no second URL to keep in sync, nothing
to fetch, so it works offline. A status line under the button says *Showing 6 of 9 posts*, the
button disappears with the last batch, and focus moves to the first newly revealed card rather
than being dropped on the body.

**Adding a post** is either three manual edits — copy a `blog-*.html`, change the head, add a
card to `blog.html`, add the URL to `sitemap.xml` — or one edit in `tools/build-blog.py`, which
holds every post's text in one table and writes all fifteen files:

```sh
python3 tools/build-blog.py
```

Use one or the other, not both: the generated files are the deployed truth, and re-running the
script overwrites hand-edits to them. The script is an authoring tool, not part of the site —
nothing at runtime depends on it.

Each post carries a `BlogPosting` with a published date, section, publisher and cover, plus a
`BreadcrumbList`; the index carries a `Blog`, a `CollectionPage`, a `BreadcrumbList` and an
`ItemList` of every post, which is what gives a search engine the ordering.

## Follow the blog (RSS)

`feed.xml` is RSS 2.0, written by the same `tools/build-blog.py` run that writes the pages, from
the same table of posts. That matters: a hand-maintained feed goes stale silently the first time
someone adds a post and forgets it, and a stale feed is worse than none because reader users
stop seeing new writing.

- **Absolute URLs and RFC-822 dates.** Feed items cannot use the ISO dates the page and the
  JSON-LD use — `pubDate` has to be `Fri, 04 Dec 2026 09:00:00 +0000`. The script converts, so
  the two formats cannot drift.
- **`<guid isPermaLink="true">`** is the post URL, which is the same identifier the canonical tag
  uses. Change a slug and readers will correctly show it as a new item rather than an edit.
- **Discovery.** Every one of the thirty-five pages carries
  `<link rel="alternate" type="application/rss+xml">`, so a reader can find the feed from any
  post, and the blog index has a visible *Subscribe via RSS* line.
- **Not precached.** `feed.xml` is not in the service worker shell. Reading a feed offline is
  not a thing anyone wants, and it keeps the cache to what the app actually needs.

**Why a feed and not a newsletter.** A feed needs no email address, has no subscriber list to
leak, and there is nothing to unsubscribe from — the subscription lives in the reader. That is
the same posture as the rest of the site. If you ever pipe the feed into an email service,
`privacy.html` becomes wrong, not just incomplete: the service would be collecting addresses,
and the policy currently says there is no newsletter and no email capture.

## Sharing a post

Every post has a share row under the call to action: **Copy link**, **Email**, **X**,
**LinkedIn**, and **Share…** where the browser supports `navigator.share`.

- **Plain anchors, no widgets.** A share button that loads an embedded script would be a
  third-party request and a tracker on a page that promises neither. These are links; nothing is
  loaded and nothing is sent until you choose to click one.
- **The copy button is hidden until the script runs**, so a browser with JavaScript off never
  sees a button that cannot copy. It uses the clipboard API, falls back to the
  select-and-`execCommand` trick on an insecure context or an old browser, and when both are
  refused it hands the URL over in a pre-selected field instead of pointing at an address bar
  that an installed app does not have.
- **The result is announced**, not just coloured: a `role="status"` line changes to *Link
  copied to the clipboard*, and the label reads *Copied* for two seconds before reverting.
- **Icons are drawn in the repo, not licensed in.** Each button carries a 17px monoline mark —
  chain link, envelope, the X glyph, LinkedIn's `in`, share arrow — as inline `<svg>` paths in
  `tools/build-blog.py`. One CSS rule paints them all (`.share-row .btn svg`), so they inherit
  the button ink rather than carrying brand colours that would fight the sage and forest palette.
  Two stock sets were tried first and both were wrong here: the free SVG sheet offered
  Facebook, Instagram, Twitter, Pinterest, WhatsApp, YouTube, Twitch and Discord — and no
  LinkedIn, X or mail, which are the three this row actually links to — while its EPS twin was
  half embedded bitmaps and needed a PostScript interpreter (and a Ghostscript install) to read
  at all. Both also come with an attribution requirement, which sits badly beside a repository
  that tells you the code is MIT. Drawing them keeps the licence answer to one sentence.
- **On a phone the row is a two-column grid**, and one line above 520px. A flex row put the last
  pill alone on its own line, which reads as a bug; columns don't leave an orphan. There is
  deliberately no "last button spans both columns" rule — the row shows anywhere from three to
  five buttons depending on whether copy and native share are available, and `nth-child` counts
  the hidden ones, so that rule lands on the wrong button in some state.
- **No Mastodon or Bluesky buttons.** Both need an instance before a share URL can be built, so
  a generic button would either mis-route people or ask them to type a domain. Copy link is the
  answer that works everywhere.

## Being found (SEO and schema)

Each page has a unique `<title>`, a description, a canonical URL, Open Graph and Twitter card
tags, and a 1200×630 image rendered from `tools/og.html` into `docs/og-card.png`.
`sitemap.xml` lists all thirty-five public URLs.

**Post covers are shipped twice, in two formats, on purpose.** The article shows
`img/blog/<cover>.svg` — vector, ~2 KB, crisp at any zoom. The `og:image`, the `twitter:image`
and the `BlogPosting` image all point at `img/blog/<cover>.png`, because an SVG preview image
silently does not work: the file returns 200 with `image/svg+xml`, Facebook, LinkedIn, X, Slack,
WhatsApp and Discord all decline to rasterise it, and the card renders with no picture at all and
no error anywhere. Google's structured-data guidance has the same gap — the accepted formats are
BMP, GIF, JPEG, PNG and WebP, and SVG is not among them. `tools/og-covers.py` regenerates the
PNGs from the SVGs with cairosvg, at the 1280×720 that `og:image:width` and `og:image:height`
declare. **Run it whenever a cover changes**, and commit the PNG with the SVG — it is the only
third-party dependency in the repository, and only for that step.

Both previews still cache hard. After changing one, re-scrape it in the Facebook Sharing Debugger
and the LinkedIn Post Inspector; Slack and WhatsApp cache per message, so the only refresh there
is a new link.

**The `robots.txt` in this repo is inert, and that is worth knowing before you rely on it.** A
robots file is only honoured at the **host root** — `https://iamchivic.github.io/robots.txt` —
and GitHub Pages site paths are not a host root. `https://iamchivic.github.io/` currently
returns 404, so nobody owns that root and our `/billfold-ig/robots.txt` is never read as a robots
file. Its `Sitemap:` line therefore does nothing; the file is kept only because it documents the
intent, and a fork on its own domain should move it to the root where it starts working.

The consequence: **submitting `sitemap.xml` by hand in Search Console is the only discovery
path this deployment has.** Nothing else points a crawler at it.

The JSON-LD is a `@graph` per page, and it is deliberately conservative:

| Page | Types |
| --- | --- |
| index | `WebSite`, `Organization`, `SoftwareApplication` |
| about | `AboutPage`, `BreadcrumbList`, `FAQPage` |
| privacy | `WebPage`, `BreadcrumbList` |
| contact | `ContactPage`, `BreadcrumbList` |
| blog | `Blog`, `CollectionPage`, `BreadcrumbList`, `ItemList` |
| each post | `BlogPosting`, `BreadcrumbList` |

`SoftwareApplication` carries `applicationCategory: FinanceApplication`, `isAccessibleForFree`,
a zero-price `Offer`, `featureList`, `codeRepository` and the browsers it needs. There is **no
`aggregateRating` and no `review`** — nobody has rated this tool, and inventing a rating to win
a star in search results would be the precise opposite of what the app promises. The `FAQPage`
on about.html mirrors questions that are visible on the page, which is what search engines
require.

If you fork this to your own domain, the absolute URLs live in one place per page — the
canonical/`og:url` tags and the JSON-LD `@graph` — plus `robots.txt` and `sitemap.xml`. Search
for `iamchivic.github.io` and replace all of it.

## How the preview works

The preview is a real 794×1123px (A4) or 816×1056px (Letter) page element, scaled with a CSS
transform to fit the viewport, so what is measured for print is what is displayed. On screens
narrower than 1024px, pressing **Download PDF** switches to the preview first, so you see the
page exactly as it will print before the dialog opens.

## Where the data lives

Everything is in this browser profile's `localStorage`, under four keys:

| Key | Contents |
| --- | --- |
| `billfold.current` | the document being edited, written by autosave |
| `billfold.docs` | the saved documents list |
| `billfold.brand` | the brand preset applied to new documents |
| `billfold.assets` | logos, watermarks and signatures, one copy each, addressed by content id |

Documents and the brand preset refer to images by id rather than carrying their own
copy, so the same logo on twelve invoices costs one entry and the watermark is no
longer duplicated per document. Documents written by an earlier version are migrated
to this form on the first load after the update, and an export expands the ids back
into image data so a backup still stands on its own on another device.

Clearing site data removes all four. **Export all as JSON** in *Saved on this device* is the
only backup — take one before clearing browser data or moving to another device. **Clear all
data** in the ⋮ menu wipes the same four keys plus the two flags in one confirmation.

The contact form is the one exception to "nothing leaves this device": it posts to Formspree,
never to a server of ours, because there is no server of ours. See
[The contact form](#the-contact-form) and `privacy.html`.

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
- An uploaded logo or watermark is stored at its original resolution, once, and shared by
  every document that uses it. A large phone photo can still exhaust the `localStorage`
  quota — resize it before uploading.
- The watermark repeats on every printed page, so its position is per-sheet, not per-document;
  a mark placed at the bottom of the page appears at the bottom of each page.
- A tiled watermark uses `background-image` and therefore loses its own transparency settings
  beyond the opacity slider — the tint comes from the layer, not the file.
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
  reload can appear to ignore your edit. `css/pages.css` and `js/contact.js` are precached, so
  they need the same treatment, or a `VERSION` bump in `sw.js`.
- The contact form needs a connection — the rest of Billfold does not. Messages sent through it
  are stored by Formspree and forwarded by email; deleting your copy of a message means asking
  us, because there is no server of ours to delete it from.
- `robots.txt`, `sitemap.xml` and the canonical URLs hardcode `iamchivic.github.io/billfold-ig`.
  They are correct for this deployment and wrong for yours until you change them.
- The `robots.txt` here is at `/billfold-ig/robots.txt`, which is not a host root, so no crawler
  reads it — see *Being found*. The sitemap has to be submitted to Search Console by hand. To
  fix it properly, either put a robots.txt in a repo named `iamchivic.github.io` (which creates
  the host root) or move the whole site to its own domain.
- `docs/og-card.png` is a screenshot of `tools/og.html`. If the design changes, re-render it —
  the command is at the end of *Regenerating the icons*.
- The licence covers the code, not the fonts: Inter, Source Serif 4 and JetBrains Mono stay
  under the SIL Open Font License 1.1 — see `fonts/README.md`. Both licences allow this
  combination; if you fork for commercial use, keep the font licences intact.
- The blog is hand-generated static HTML, so there is no RSS feed and no "latest post" widget
  anywhere on the site — a new post is a card, a file and a sitemap line, and nothing discovers
  it automatically.
- Blog post dates are the publishing date, and they are written into the visible page, the
  `article:published_time` tag, the `BlogPosting` and the RSS `pubDate`. Change one and you
  should change all four, or the page contradicts itself. The feed is the one that uses
  RFC-822 (`Fri, 04 Dec 2026 09:00:00 +0000`) rather than ISO, which is easy to get wrong by
  hand and is why the feed is generated rather than maintained.
- The FAQ answers, the SEO copy and the privacy policy are accurate as of the date on the
  privacy page. Nothing enforces that they stay accurate; if you change what the app stores or
  sends, those pages are yours to update.

## Credits

Typefaces: **Inter** (Rasmus Andersson), **Source Serif 4** (Frank Grießhammer / Adobe) and
**JetBrains Mono** (JetBrains). All three are licensed under the SIL Open Font License 1.1 —
see [`fonts/README.md`](fonts/README.md). The fonts keep their own licence; everything in this
repository that is not a font file is MIT, below.

## Licence

**MIT.** See [`LICENSE`](LICENSE). Short version: use it, copy it, change it, sell it, host it —
keep the copyright notice and the warranty disclaimer, and that is the whole deal.

The app is a folder of static files, so the licence is the only thing standing between you and
self-hosting it. That is on purpose: a tool that keeps your data on your own device should also
let you keep the tool. The privacy promise only holds if you can read the code that makes it,
and a licence that forbids reading it would defeat the point.

The same licence is declared in the JSON-LD on every page
(`"license": "https://opensource.org/licenses/MIT"`) and stated in the footer of the site.
