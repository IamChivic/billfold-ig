# Content plan

Working backlog for the blog. Thirty posts are live; the list below is what is worth writing
next, ordered by what I would do first rather than by how good the idea sounds.

None of this is measured. There are no keyword volumes in here — these are judgements about what
someone is trying to do when they type a phrase, not data. Search Console will be a better guide
than this file after four weeks, so read it, then go and look at impressions.

**One warning before adding anything.** `blog-online-invoice-maker.html`,
`blog-free-invoice-generator.html` and `blog-best-free-invoice-generators.html` all target the
head term "free invoice generator / online invoice maker" and therefore compete with each other.
Do not add a fourth. New pages should carry a modifier: a profession, a device, a format, a
country, or an alternative-to. At some point two of those three want merging or re-angling.

## Bucket 1 — professions

Each one exists because the profession's invoice does something structurally different. Ten pages
that all say "here are six fields an invoice needs" is a doorway pattern and reads as filler, so
write three or four of these properly rather than the whole list thinly.

| Status | Slug | Angle that makes it a real post |
|---|---|---|
| live | `invoice-for-photographers` | Booking fee vs deposit, a licence line, cancellation language, why the balance is a second invoice |
| live | `invoice-for-tradespeople` | Materials and labour as separate lines, quote number reused as the job reference, the "not VAT registered" line |
| live | `invoice-for-consultants` | Retainer vs project, milestone billing, pass-through expenses, day rates need a stated period |
| live | `invoice-for-tutors` | Monthly recurring, prepaid lesson packs, a no-show line, the payer is often not the student |
| next | `invoice-for-web-designers` | Deposits, third-party costs passed through, maintenance as its own recurring line |
| live | `invoice-for-therapists` | Session date vs invoice date, minimum clinical detail, a receipt an insurer will accept |

## Bucket 2 — education

| Status | Slug | Why it pulls |
|---|---|---|
| live | `payment-terms-explained` | Net 7/14/30, due on receipt, deposits. Searched the week people start freelancing; links to the late-payments post |
| live | `credit-notes` | The correction mechanism nobody explains plainly; feeds the document-types post |
| live | `late-fees` | "Can I actually charge this?" — sequel to `blog-chasing-late-payments.html` |
| live | `international-invoices` | Currency, an exchange-rate line, tax when the client is abroad |
| live | `invoice-required-fields` | Shipped as the **structural** version — the seven near-universal fields, five things that vary, six questions for your own authority — and deliberately **no country lists**. A per-country version needs verified sources per jurisdiction and a decision about which ones matter; guessing them is the one place in this backlog where being wrong costs a reader money |

## Bucket 3 — tool intent (long-tail only)

| Status | Slug | Intent it catches |
|---|---|---|
| live | `invoice-template-google-docs` | Enormous. Honest answer: it works, then page breaks and no arithmetic do the damage |
| live | `invoice-template-excel` | Same shape, different audience: print area, totals that do not update, one row spilling to page 2 |
| live | `invoice-in-canva` | Very high volume. Be fair: Canva makes it pretty, it does not add up your totals |
| live | `no-signup-no-watermark-invoice` | Modifier page matching the product's promise point for point |
| live | `offline-invoice-app` | The real differentiator; almost no good competition |
| next | `invoice-template-by-country` | Cheapest traffic in this niche, but each page needs genuinely correct local fields — four pages, not one |

## Publish checklist

Publishing is cheap but it is **not** one edit. Six places still count posts by hand, and they
drift the moment one is missed:

1. Add the entry to `POSTS` in `tools/build-blog.py` (newest first). Needs `slug`, `cover`,
   `topic`, `date`, `shown`, `mins`, `title`, `seo` (unique), `kw`, `lede`, `excerpt`, `alt`,
   `body`. Each dict must close with `'''),` — the entries are a comma-separated list and a
   missing comma is a `SyntaxError` at the next `dict(`, which is at least loud rather than
   silent, but it has caught me three times now.
2. Author `img/blog/<cover>.svg` — 1280×720, `#eef2e9` background, dot pattern, `#163300`
   strokes, ~1.5 KB, wordless like the others.
3. `python3 tools/og-covers.py` to render every cover to a PNG, and commit the new PNG. The
   page shows the SVG; `og:image` and the JSON-LD point at the PNG, because no social platform
   renders an SVG preview and Google does not accept one for structured data.
4. `python3 tools/build-blog.py` — regenerates every post, `blog.html` and `feed.xml`. The
   feed, the JSON-LD and the count in the index description ("30 short pieces…") read from the
   same table, so they cannot go stale.
5. Add the URL to `sitemap.xml` by hand (`<lastmod>` = the post date).
6. Add the post **and** its cover to the precache list in `sw.js`, and bump `VERSION`.
7. Update the post count in `README.md`. The `blog.html` lede and description are generated from
   `len(POSTS)` now, so they look after themselves.
8. Push, wait for Pages, then submit the URL in Search Console by hand — `robots.txt` is inert at
   this path, so manual submission is the only discovery route.

Steps 5–8 are the ones that get forgotten. If a script grows a `--new` mode that touches all
six at once, this checklist can go.

## Known overlaps to resolve

- **`blog-free-tools-cost` (Oct) and `blog-no-signup-no-watermark-invoice` (Dec) argue the same
  thing.** The older post asks four questions about a free tool; the newer one runs five checks on
  one. They now cross-link, which is the minimum, but they compete for the same queries. Either
  merge them, or re-angle the older one toward privacy specifically — "who reads your invoices" is
  a sharper question than "what does free mean" — so the pair becomes why and how rather than two
  versions of how.
- **Three posts target the head term** (see the warning at the top). Still unresolved.

## Date hygiene

`date` drives three things at once: the visible `<time>`, `article:published_time` in the JSON-LD,
and the RSS `pubDate` (converted to RFC-822 by the script).

Two rules, both learned the hard way:

- **Never date a post in the future.** Four posts were dated 11–29 December while it was still the
  5th, and Google rendered “in 6 days” as the snippet date instead of a date. It looks like a
  countdown, not a publication date. Every post is now ≤ today.
- **Spread them anyway.** Ten posts currently share 5 and 4 December, because batches get written
  in one sitting. That is truthful, and it still makes the index look machine-generated. One a week
  is the shape to aim for; the fix is writing fewer at a time, not back-dating them into a fake
  history.
