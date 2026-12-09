import json, os
from datetime import datetime
from email.utils import format_datetime
from html import escape
from urllib.parse import quote

BASE = 'https://iamchivic.github.io/billfold-ig'
LIC = 'https://github.com/IamChivic/billfold-ig/blob/main/LICENSE'

NAV = ''' <nav aria-label="Site">
  <a href="./">Editor</a>
  <a href="blog.html"%(cur)s>Writing</a>
  <a href="about.html"%(about)s>About</a>
  <a href="privacy.html"%(priv)s>Privacy</a>
  <a href="contact.html">Contact</a>
 </nav>'''

def nav(cur=''):
    return NAV % {'cur': ' aria-current="page"' if cur == 'blog' else '',
                  'about': ' aria-current="page"' if cur == 'about' else '',
                  'priv': ' aria-current="page"' if cur == 'privacy' else ''}

FOOTNAV = ''' <nav aria-label="Site">
  <a href="./">Editor</a><a href="blog.html">Writing</a><a href="about.html">About</a><a href="privacy.html">Privacy</a><a href="contact.html">Contact</a>
 </nav>
 <p>Billfold is free and open source, <a href="%s">MIT licensed</a>. Your data never leaves this device.</p>''' % LIC

HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#eef2e9">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="%(url)s">
<link rel="license" href="%(lic)s" title="MIT License">
<link rel="alternate" type="application/rss+xml" title="Billfold — Writing" href="%(base)s/feed.xml">
%(social)s
<link rel="icon" href="icons/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<link rel="stylesheet" href="css/fonts.css">
<link rel="stylesheet" href="css/pages.css">
<script type="application/ld+json">
%(ld)s
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
 <a class="brand" href="./"><img src="icons/icon-192.png" alt="" width="26" height="26">Billfold</a>
%(nav)s
</header>
'''

TAIL = '''<footer class="site">
%(footnav)s
</footer>
%(script)s</body>
</html>
'''

def social(title, desc, url, image, alt, kind='article', extra=''):
    return f'''<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="Billfold">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="720">
<meta property="og:image:alt" content="{alt}">{extra}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{image}">
<meta name="twitter:image:alt" content="{alt}">'''

# ----------------------------------------------------------------------------- posts
POSTS = [
 dict(
  slug='invoice-for-tutors', cover='invoice-for-tutors', topic='Basics',
  date='2026-12-05', shown='5 Dec 2026', mins=6,
  title='Invoicing for Tutors: Monthly Billing, Lesson Packs and No-Shows',
  seo_title='Tutor Invoice: Billing Lessons Monthly, Packs and No-Show Fees',
  seo='Tutoring invoices are recurring, the payer is often not the student, and a lesson pack is not a month. How to bill both, what to put on the invoice, and how to handle a cancellation policy in writing.',
  kw=['tutor invoice', 'tutoring invoice template', 'invoice for lessons', 'lesson pack invoice', 'private tutor billing'],
  lede='Tutoring is billed in two rhythms at once — a month of lessons and a pack paid up front — and the invoice has to make it obvious which one it is, or the family will pay for the same hours twice.',
  excerpt='Tutoring is billed in two rhythms at once — a month of lessons and a pack paid up front — and the invoice has to make it obvious which one it is.',
  alt='A stack of prepaid lesson cards beside a monthly invoice',
  body='''
<p>Tutoring has a billing shape that catches people out: the work is regular, the payer is often
somebody else, and money frequently arrives before the lessons do. Two of those are ordinary. The
third is where invoices go wrong.</p>

<h2>Two rhythms, and the invoice must say which</h2>
<ul>
<li><b>Monthly arrears</b> — a family is billed at the end of the month for the lessons that
happened. The invoice lists dates, each line is a delivered lesson, and the total is the sum.</li>
<li><b>A pack paid up front</b> — ten lessons bought in advance and drawn down weekly. The invoice
is for the pack, and each lesson afterwards is not a new charge.</li>
</ul>
<p>Both are legitimate, and mixing them without saying so is how a family who paid for ten lessons
in September receives a September invoice as well. If a pack is being used, the invoice should
carry the state of it: <i>pack of 10, 6 used, 4 remaining</i>. That one line answers the question
they are about to ask.</p>

<h2>Who is the payer, and who is the student</h2>
<p>Often not the same person. Invoice the adult who is paying, name the student as the person the
lessons were for, and keep them linked but distinct:</p>
<blockquote><p>Billed to: R. Okafor · Lessons for: J. Okafor, Year 10 maths · 4 sessions, November</p></blockquote>
<p>If a grandparent or an employer is paying, invoice them, and get the parent’s written agreement
before you send anyone’s name to a third party. For a student over 18, invoice the student.</p>

<h2>What belongs on a tutoring invoice</h2>
<ul>
<li><b>Lesson dates</b>, individually — not “8 lessons”. The dates are the evidence a lesson
happened, and they are the thing a parent checks.</li>
<li><b>Duration and subject</b>: 60 minutes, A-level chemistry.</li>
<li><b>Rate and basis</b>: per lesson, per hour, or per pack.</li>
<li><b>Location or channel</b>, if it varies: in person at their home, or online.</li>
<li><b>The period</b> for a monthly invoice; the <b>pack state</b> for a prepaid one.</li>
<li><b>Payment status</b>, since the next invoice often depends on it.</li>
<li><b>Materials and exam fees</b>, as separate lines, if you buy them on the family’s behalf.</li>
</ul>

<h2>Siblings on one invoice, or not</h2>
<p>Two children, one payer. One invoice with a section per student is usually better than two
invoices — fewer documents to lose, one payment — as long as the split is obvious, because some
employers and childcare schemes reimburse per child and need to see each child’s share.</p>

<h2>No-shows and late cancellations</h2>
<p>Every tutor has a policy; fewer have it where a parent can see it. Put it on the invoice as its
own line when it applies, and state the rule in the terms rather than the middle of a
conversation:</p>
<ul>
<li><i>Late cancellation — 24 hours’ notice required, charged at 50%.</i></li>
<li><i>No-show, no notice — charged in full.</i></li>
</ul>
<p>Charging it is much easier if the invoice names it as a cancellation rather than presenting it as
a lesson. A lesson line for a lesson that did not happen invites a dispute about whether it
did.</p>

<h2>The monthly habit that saves the most time</h2>
<p>Bill the same day each month, for the same period, with the same wording. Families reconcile
monthly patterns; a changing invoice shape every month generates questions, and questions delay
payment. If a term has holidays in it, state the term dates on the invoice so an absence is not
mistaken for a missed lesson.</p>
<p>If you invoice several families on the same rhythm, the numbering and file-naming discipline in
<a href="blog-invoice-number.html">the invoice number is a record, not a detail</a> matters more
than it looks: January’s invoice is easier to argue about when it is findable.</p>

<h2>When the family wants receipts</h2>
<p>Some parents claim tutoring against a childcare or education scheme, and then they need a
receipt rather than an invoice — a document showing the money arrived, on a date, for a period.
<a href="blog-invoice-vs-receipt.html">Invoice vs receipt</a> sets out the difference; the
practical answer is to send a receipt when the payment lands, every time, without being asked.</p>

<p class="caveat">Whether tutoring is taxed, whether it is exempt, and what a valid invoice must
contain depend on where you are and sometimes on whether the student is a child. Check your own
rules before relying on any of the wording above.</p>'''),
 dict(
  slug='invoice-required-fields', cover='invoice-required-fields', topic='Basics',
  date='2026-12-05', shown='5 Dec 2026', mins=7,
  title='The Fields an Invoice Must Have, and Why They Differ by Country',
  seo_title='What Must Be on an Invoice: The Fields, and What Varies by Country',
  seo='Seven fields appear on almost every valid invoice, and a handful vary by country and by whether you are registered for tax. What each field is for, and the questions to ask your own authority.',
  kw=['what must be on an invoice', 'invoice required fields', 'valid invoice requirements', 'invoice legal requirements'],
  lede='There is no single global list. There is a set of fields that appear nearly everywhere, a set that varies, and a small set of questions that settle it in your own jurisdiction in about ten minutes.',
  excerpt='There is no single global list of invoice fields. There are the ones that appear nearly everywhere, the ones that vary, and the questions that settle it locally.',
  alt='An invoice with each required field ticked off against a checklist',
  body='''
<p>Search “what must be on an invoice” and you get confident lists that disagree with each other.
That is not because the writers are careless: the answer genuinely differs by country, and often by
whether you are registered for a sales tax, and sometimes by whether your customer is a business or
a consumer.</p>
<p>So this page does something more useful than listing one country’s rules. It gives you the field
set, says which parts move, and gives you the questions that pin down your own position.</p>

<h2>The seven that appear nearly everywhere</h2>
<table>
<caption>The near-universal set, and what each is doing</caption>
<thead><tr><th scope="col">Field</th><th scope="col">Its job</th><th scope="col">Varies?</th></tr></thead>
<tbody>
<tr><td><b>Who you are</b></td><td>Legal name, and trading name if different, plus address</td><td>Yes — registration numbers often required</td></tr>
<tr><td><b>Who they are</b></td><td>The customer’s legal name and billing address</td><td>Yes — a tax number may be required for business customers</td></tr>
<tr><td><b>A unique number</b></td><td>Makes this invoice findable and uniquely itself</td><td>Format free; sequence usually constrained</td></tr>
<tr><td><b>The date</b></td><td>Starts clocks: payment terms, tax periods, record retention</td><td>No</td></tr>
<tr><td><b>What it was for</b></td><td>Enough description for the buyer to recognise it</td><td>Wording, not existence — except some trades need specifics</td></tr>
<tr><td><b>The money</b></td><td>Net, tax and total, and the currency</td><td>Yes — rounding and currency rules differ</td></tr>
<tr><td><b>When it is due</b></td><td>The payment date and how to pay</td><td>Not usually required by law; always worth having</td></tr>
</tbody>
</table>

<h2>What moves between countries</h2>
<p>Five things change, and they are the ones that make a foreign template wrong:</p>
<ul>
<li><b>Whether a tax registration number is mandatory</b> on your invoice, and where it goes.</li>
<li><b>Whether the customer’s tax number is required</b>, which is common for
business-to-business and often not for consumers.</li>
<li><b>How tax itself must be presented</b> — a single total, a rate per line, or a breakdown by
rate.</li>
<li><b>Whether the words “tax invoice” or “invoice” carry a legal weight</b>, and whether an invoice
without the registration number is merely imperfect or actually invalid.</li>
<li><b>What must appear for cross-border work</b>: a reverse-charge note, a statement of place of
supply, or an export reference.</li>
</ul>
<p>None of those can be guessed from a template, which is why a downloaded invoice design that
looks official can still fail an audit in another country.</p>

<h2>What is not usually required, despite being ubiquitous</h2>
<p>Logos, colours, slogans, a signature, a “thank you for your business”, a payment QR code,
and the words <i>invoice</i> in a particular typeface. None of these make an invoice valid and none
of them break one. They exist to make the document look like it matters — which is a real reason,
just not a legal one.</p>
<p>The genuinely useful optional additions are: a purchase order reference (so their system can
match it), a project or job reference, your bank details, and a stated late-payment term. Those four
prevent more delays than any amount of design.</p>

<h2>The ten minutes that settle your own position</h2>
<ol>
<li><b>Are you registered for a sales tax</b> — VAT, GST, or a local equivalent — and above what
threshold?</li>
<li><b>If you are, what must appear</b> on a valid tax invoice: your number, their number, a
breakdown, a specific wording?</li>
<li><b>If you are not</b>, what should the invoice say instead, and do any customers require a
statement that you are not registered?</li>
<li><b>Does a consumer customer need anything different</b> from a business one — cancellation
rights, a stated returns policy, different tax treatment?</li>
<li><b>How long must you keep invoices</b>, and in what form? This decides your backup strategy
more than it decides your design.</li>
<li><b>Is there a numbering rule</b> — a requirement for a gapless sequence, or permission for
prefixes? See <a href="blog-invoice-number.html">the invoice number</a> for why this is worth
learning once.</li>
</ol>
<p>Your tax authority’s website will answer all six, in its own language, usually in a page called
something like “invoicing requirements”. Ten minutes there beats any template from any country.</p>

<h2>Where invoices actually get rejected</h2>
<p>In practice, disputes are rarely about a missing field. They are about arithmetic and
consistency:</p>
<ul>
<li>A total that does not equal its own lines.</li>
<li>A number that repeats, or a gap in the sequence.</li>
<li>A tax figure that does not match the rate stated.</li>
<li>A currency symbol without a currency code.</li>
<li>An invoice edited after it was sent, so two versions exist.</li>
</ul>
<p>The first four are argued in minutes; the fifth takes an afternoon. That is
<a href="blog-credit-notes.html">what credit notes are for</a>.</p>

<p class="caveat">This page deliberately does not list any country’s requirements, because a
half-remembered version of one is worse than no list at all. The field set above is what almost
every jurisdiction asks for; the specifics are your tax authority’s to state, and they change.</p>'''),
 dict(
  slug='offline-invoice-app', cover='offline-invoice-app', topic='Offline',
  date='2026-12-05', shown='5 Dec 2026', mins=6,
  title='What an Invoice App That Works Offline Actually Requires',
  seo_title='Offline Invoice App: What It Takes, and How to Test Any Claim',
  seo='Working offline takes four things: an installed app, a cached shell, local storage and a PDF made on the device. What that rules out, how to test any tool’s claim in two minutes, and our own limits.',
  kw=['offline invoice app', 'invoice app without internet', 'invoice app works offline', 'invoice on phone no signal'],
  lede='“Works offline” is easy to say and specific to do. Four things have to be true, and if any one of them is not, the invoice you need at a client’s kitchen table will not happen.',
  excerpt='“Works offline” is easy to say and specific to do. Four things have to be true, and if one of them is not, the invoice you need at the kitchen table will not happen.',
  alt='A phone with no signal writing an invoice on its own screen',
  body='''
<p>The moment you want to write an invoice is usually the moment the network is worst: a cellar,
a market stall, a client’s kitchen, a train. “Works offline” is the claim that is meant to cover
that, and it is worth knowing what it rules out before you trust it with a real client.</p>

<h2>Four things have to be true</h2>
<ol>
<li><b>The app has to be installed, or cached.</b> A page you opened once may or may not be
available later. An installed web app — added to the home screen — has its files stored
deliberately, which is a different promise.</li>
<li><b>The shell has to be cached, not just the page.</b> The HTML, the CSS, the script, the fonts,
the icons. A cached page with an uncached stylesheet loads as an unstyled mess, which is not an
invoice.</li>
<li><b>The data has to live on the device.</b> If saving is a network call, then with no network
there is no saving — and autosave that silently fails is worse than no autosave.</li>
<li><b>The PDF has to be made locally.</b> If the document is generated by a server, “download PDF”
is a request, not an action. Printing through the browser’s own dialog is the local route.</li>
</ol>
<p>All four are structural. None of them can be added later as an optimisation, which is why apps
that need a server tend not to become offline apps.</p>

<h2>What working offline rules out</h2>
<p>Being honest about the other side: if nothing is uploaded, then nothing is synchronised.</p>
<ul>
<li><b>No sync between devices.</b> Phone and laptop are two separate libraries unless you move a
file between them.</li>
<li><b>No server-side backup.</b> If the device is lost, wiped, or has its site data cleared, the
documents are gone unless you exported them.</li>
<li><b>No shared inbox.</b> An accountant cannot log in and pull the list; you send files.</li>
</ul>
<p>Those are the costs of the property, and a tool that claims both offline working and seamless
sync is either caching more than it says or not really offline.</p>

<h2>How to test any tool’s claim in two minutes</h2>
<ol>
<li>Open the tool, then <b>turn the connection off</b> — airplane mode, or disable Wi-Fi and data.</li>
<li><b>Reload.</b> If it does not come back, it was never offline; it was just a page you had open.</li>
<li><b>Create an invoice</b> and watch whether a spinner appears anywhere. Anything that spins is
waiting for a network.</li>
<li><b>Print to PDF</b> and check whether a file appears in your downloads.</li>
<li><b>Reload again</b>, still offline, and see whether the invoice is still there.</li>
</ol>
<p>Step five is the one that separates “offline” from “it looked offline for a moment”. It is also
the step almost nobody runs.</p>

<h2>The installation step people skip</h2>
<p>For an installed web app, the caching happens on first load or on install, and it takes a moment.
If you install it and immediately lose signal, you may have caught it mid-cache. Open it once on a
connection, wait for whatever “ready” signal the app gives, and only then rely on it.</p>
<p>On iOS there is no install prompt — <i>Share → Add to Home Screen</i> is the manual route — which
is worth knowing in advance rather than at the moment you need it.
<a href="blog-offline-invoicing.html">Invoicing from a phone with no signal</a> walks through
the setup.</p>

<h2>Offline is also a privacy property</h2>
<p>The same design that lets an app work without a network also means your client list is not
sitting on someone else’s server. That is the connection worth noticing: an app that genuinely
works with the network off usually has nothing to upload, and one that stops working has told you
where the data goes. More on that in
<a href="blog-where-data-lives.html">where your invoices actually live</a>.</p>

<h2>Our own version, including the awkward bits</h2>
<p>Billfold is built this way: static files, a service worker that caches the app itself, documents
in your device’s storage, and PDFs made by your browser’s print dialog. It works with no connection
once installed, and the whole app is cacheable because there is no backend to bypass.</p>
<p>The awkward bits, since this is our site: no sync, so two devices need a JSON file to agree; no
recovery if you clear site data without a backup; and no multi-user access. If you need any of
those, an online product will serve you better and will also be the thing that stops working when
the signal does.</p>

<p class="caveat">Storage limits, eviction behaviour and how long a browser keeps cached files
vary by browser and platform, and a device under storage pressure can clear them. Export anything
you would be upset to lose.</p>'''),
 dict(
  slug='invoice-for-therapists', cover='invoice-for-therapists', topic='Basics',
  date='2026-12-05', shown='5 Dec 2026', mins=6,
  title='Invoicing for Therapists: Session Receipts an Insurer Will Accept',
  seo_title='Therapy Invoice: Session Records, Receipts and Insurance Claims',
  seo='A therapy invoice does two jobs: it bills for sessions, and it becomes the receipt a client hands to an insurer or employer. What to include, how little clinical detail belongs on it, and how to handle cancellations.',
  kw=['therapy invoice', 'therapist invoice template', 'counselling invoice', 'invoice for therapy sessions', 'therapy receipt for insurance'],
  lede='Your client may never read the invoice. Their insurer, or their employer’s reimbursement scheme, will — and that changes what belongs on it, and what emphatically does not.',
  excerpt='Your client may never read the invoice. Their insurer, or their employer’s reimbursement scheme, will — which changes what belongs on it, and what emphatically does not.',
  alt='A padlock beside a session invoice, showing how little detail it needs',
  body='''
<p>Therapy invoices are unusual because they are read by someone who was not in the room. A
client claims the cost back from an insurer, an employer scheme, or a funder — and the invoice is
the document that decides whether the claim goes through.</p>
<p>So the invoice has two jobs at once: it bills, and it evidences. Getting both right means
putting <i>more</i> detail on it in one direction and <i>less</i> in another.</p>

<h2>An invoice and a receipt are not the same thing</h2>
<p>Most reimbursement schemes do not want to know what you charged — they want proof it was paid.
If the claim needs a receipt, an unpaid invoice will be rejected, and the client will discover that
three weeks later.</p>
<p>The cleanest habit: send the invoice before the session or immediately after, then a receipt
when the money arrives. If you only ever send one document, make sure the one the client keeps
shows <b>paid, and on what date</b>. There is more on that distinction in
<a href="blog-invoice-vs-receipt.html">invoice vs receipt</a>.</p>

<h2>What goes on it</h2>
<ul>
<li><b>Your name and practice</b>, with any professional registration or membership number you
have. Some schemes will not pay a claim without one.</li>
<li><b>The client’s name</b>, as it appears on their policy or scheme.</li>
<li><b>Session dates</b> — each one. “Eight sessions” is a total; eight dates are a record.</li>
<li><b>Session length and type</b>: 50 minutes, individual, or couples. Nothing more.</li>
<li><b>The fee per session</b> and the total for the period.</li>
<li><b>Payment status</b>, date and method.</li>
<li><b>The currency</b>, if there is any chance of a claim crossing a border.</li>
</ul>

<h2>What stays off it</h2>
<p>Nothing clinical. No diagnosis, no presenting issue, no session notes, no mention of why the
client is there. “Counselling session, 50 minutes” is the whole description, and it is enough for
any reimbursement scheme that is entitled to the information.</p>
<p>If an insurer genuinely requires a diagnosis code, that belongs in a separate clinical
summary sent with the client’s written consent — not in the invoice, which gets forwarded, filed
and sometimes emailed to an HR department. The invoice should be the least revealing document in
the relationship, and it is the one most likely to travel.</p>

<h2>Per session, or one per month</h2>
<p>Both work; pick by how the client claims. Someone claiming per session wants a document per
session. Someone with a monthly arrangement is better served by one invoice at month end listing
the dates — fewer documents for them to lose, and a clearer total.</p>
<p>Either way state the period explicitly: <i>sessions 4 November to 2 December 2026</i>.</p>

<h2>Mark it paid, visibly</h2>
<p>A receipt is not a footnote. If the invoice is also serving as the receipt, put the payment on
the face of it: <b>paid in full, 5 December 2026, bank transfer</b> — the split between the two
documents is set out in <a href="blog-invoice-document-types.html">the documents in order</a>. A bland “amount due: 0” invites
the insurer to query it, and a query is four weeks.</p>

<h2>Cancellations and missed sessions</h2>
<p>Most practitioners charge for a late cancellation, and the invoice is where the policy becomes
evident rather than remembered.</p>
<ul>
<li>Invoice the fee as <b>its own line</b> — <i>late cancellation, 48 hours’ notice, per agreement</i>
— never as another session. An insurer will not pay for a session that did not happen, and should
not be asked to.</li>
<li>Say plainly that cancellation fees are not claimable, so the client is not surprised when the
claim is refused.</li>
</ul>

<h2>When someone else is paying</h2>
<p>Employer schemes and funders introduce a third party: the person receiving the service is not
the person paying. Invoice the payer, name the client as the recipient, and get written consent
before you send their name to a third party at all. If the client would rather not be named,
a client reference number is a legitimate substitute — agree it in advance rather than inventing
one on the invoice.</p>

<h2>The invoice is not your record</h2>
<p>Keep your own session records, as your professional body expects. The invoice’s job is narrow:
what was provided, when, to whom, at what price, and whether it was paid. Everything else belongs
in the notes, where it is protected.</p>

<p class="caveat">Reimbursement rules differ by insurer, by scheme and by country; some require
particular wording, a provider number, or a receipt rather than an invoice. Check with the
specific scheme before promising a client that your document will be accepted.</p>'''),
 dict(
  slug='international-invoices', cover='international-invoices', topic='Money',
  date='2026-12-05', shown='5 Dec 2026', mins=7,
  title='Invoicing Clients Abroad: Currency, Exchange Rates and Tax',
  seo_title='International Invoice: Currency, Exchange Rate and Bank Details',
  seo='An invoice to a client in another country needs four extra things: a currency, an exchange rate with a date on it, bank details that actually work, and a tax position you have checked rather than assumed.',
  kw=['international invoice', 'invoice in foreign currency', 'exchange rate on invoice', 'invoice client abroad', 'vat reverse charge invoice'],
  lede='Four things get added when the client is in another country, and three of them are detail. The fourth — who owes tax, and to whom — is the one worth checking before you send anything.',
  excerpt='Four things get added when the client is in another country: a currency, a dated exchange rate, bank details that work, and a tax position worth checking before you send.',
  alt='A globe beside an invoice with a currency and an exchange rate line',
  body='''
<p>An invoice to another country looks like a local one with a different address, until the money
arrives 3% short and nobody can explain it. The differences are small, specific, and all of them
are cheaper to handle on the invoice than in a thread afterwards.</p>

<h2>Choose the currency, and accept who converts</h2>
<p>You can invoice in your currency or theirs. The choice decides who carries the conversion and
the transfer cost.</p>
<ul>
<li><b>Invoice in your currency</b> and the client absorbs their bank’s fee and the rate. Your
number is the number that arrives, which is much easier to reconcile.</li>
<li><b>Invoice in their currency</b> to be accommodating, and accept that what lands in your account
is a different figure — sometimes noticeably so.</li>
</ul>
<p>Whichever you pick, write the currency <b>code</b>, not just a symbol: <code>USD 1,200.00</code>,
not <code>$1,200.00</code>. The dollar is at least three currencies, and the euro symbol is
mis-rendered in enough fonts that a PDF is worth being explicit in.</p>

<h2>The exchange rate line, with a date on it</h2>
<p>If any part of the invoice involves a conversion, state the rate, its source and the date you
took it. Three reasons: your own books need it, the client’s accounts team may need it, and if a
shortfall appears later the rate explains most of it without an argument.</p>
<p>Remember to record the rate you actually received at, too — the invoice rate and the settlement
rate are often different, and the difference is a real cost that belongs in your records.</p>

<h2>Bank details that work on the other side</h2>
<ul>
<li><b>IBAN and BIC/SWIFT</b> for Europe, routing and account numbers for the US, and whatever the
local equivalent is elsewhere. Spell it out; do not assume the client’s bank knows your format.</li>
<li><b>The account name exactly as the bank holds it</b> — including any middle initials. A mismatch
is the most common cause of a returned international payment.</li>
<li><b>A payment reference</b>, usually the invoice number, and a line asking them to use it. An
unreferenced payment is a payment floating loose, and <a href="blog-invoice-number.html">the
invoice number</a> is the cheapest identifier you already have.</li>
<li><b>Who pays the transfer fee</b>, if you can state it. “Charges borne by the sender” is worth
one line: without it, a 25 fee quietly becomes a 25 shortfall on your invoice.</li>
</ul>

<h2>The tax question, which is the one to get right</h2>
<p>This is genuinely jurisdiction-specific and it is not something to infer from a blog post,
including this one. What you need to establish, and can then put on the invoice in one line:</p>
<ul>
<li><b>Where the service is treated as supplied</b>, which is usually what decides whether you
charge tax at all.</li>
<li><b>Whether the client is a business or a consumer</b> — the rules often differ sharply, and
“business in another country” is frequently the case where you charge no tax and note why.</li>
<li><b>Whether a reverse-charge note is expected</b> on the invoice, and what it must say.</li>
<li><b>Whether the client will withhold tax at source</b> and pay you the net. This is common, it
is legal, and it is a shock the first time: a 1,000 invoice arrives as 800 with no explanation.
Ask before you invoice, and find out whether you can reclaim the withheld amount.</li>
<li><b>Whether you need their tax or VAT number on the invoice</b> — often yes, if they are a
business, and often it is their obligation to give it to you.</li>
</ul>
<p>Then say the position out loud on the invoice: <i>no VAT charged — services supplied to a
business customer outside the UK</i>, or whatever your local wording is. A silent blank where tax
should be is what gets an invoice queried.</p>

<h2>Watch for the invoice-fraud version of this</h2>
<p>Cross-border invoices are the standard target of a scam that works like this: a genuine invoice
is intercepted or forwarded, the bank details are changed, and the client pays the wrong account.
Two cheap defences — a line on the invoice saying <i>our bank details have not changed; if you
receive notice of a change, call us on the number on this invoice before paying</i>, and a policy of
confirming any change by phone to a number the client already has.</p>

<h2>Terms still apply</h2>
<p>International transfers take days rather than hours, and bank holidays differ, so a
due date that assumes same-day settlement will look late when it is not. Keep the dates from
<a href="blog-payment-terms-explained.html">payment terms that get paid</a> and add a few days of
patience before you chase.</p>

<p class="caveat">Place-of-supply rules, reverse charge, export zero-rating, withholding tax and
what a valid cross-border invoice must contain all depend on the two countries involved. None of
the above is tax advice — establish your position with your own accountant or tax authority before
you invoice abroad.</p>'''),
 dict(
  slug='invoice-in-canva', cover='invoice-in-canva', topic='Tools',
  date='2026-12-05', shown='5 Dec 2026', mins=6,
  title='Canva Invoices: What It Is Good At, and the Sum It Will Not Do',
  seo_title='Making an Invoice in Canva: Right for One, Wrong for a Hundred',
  seo='Canva can produce the best-looking invoice you have ever sent, and it will not add up a single number. When that trade is worth it, and what to set up if you do it anyway.',
  kw=['invoice in canva', 'canva invoice template', 'canva receipt template', 'design an invoice'],
  lede='Canva is a design tool, and on a design tool an invoice is a picture of an invoice. That is fine once. It is not fine at the fifteenth one, when the picture and the money stop agreeing.',
  excerpt='Canva is a design tool, and on a design tool an invoice is a picture of an invoice. Fine once — not fine at the fifteenth, when the picture and the money stop agreeing.',
  alt='A design palette beside an invoice with a total nobody calculated',
  body='''
<p>Of all the ways to make a free invoice, Canva produces the best-looking one. That is not a
small thing: an invoice that looks considered gets paid by people who notice such things, and a
brand that holds together across a quote, an invoice and a thank-you note is worth something.</p>
<p>The objection is not aesthetic. It is that Canva has no idea what a number is.</p>

<h2>What it is genuinely good at</h2>
<ul>
<li><b>Looks.</b> Type, colour and layout, with your brand kit applied consistently.</li>
<li><b>One-off, high-stakes documents</b>: a proposal, a rate card, a quote for a creative project,
a single invoice attached to a big piece of work.</li>
<li><b>Things that are mostly design</b>, where the numbers are few and fixed.</li>
</ul>

<h2>The sum it does not do</h2>
<p>Canva will not total a column. Every subtotal, tax figure and total is a text box you typed. So
the classic failure is not arithmetic — it is <b>drift</b>: you change a line from 450 to 500, send
the file, and the total still says what it said before. Nobody notices until the client does.</p>
<p>If you use it, the discipline is to recalculate every figure on the page before export, in that
order, and to check the total against the lines rather than against your memory of them.</p>

<h2>The page break</h2>
<p>Text boxes do not reflow the way a word processor does. Add four line items and the totals block
slides off the bottom of the page and onto a second one — or worse, halfway. On a design canvas
there is no “keep with next” to appeal to.</p>
<p>Export the PDF and count the pages before you send it. A two-page invoice with the total alone on
page two looks like an accident, because it is one.</p>

<h2>It is not a register</h2>
<p>A design file is a picture of one document. It is not a list of your invoices, it cannot tell you
what you billed last month, and it cannot stop you using the same number twice. Copies fork —
<i>invoice-final</i>, <i>invoice-final-2</i>, <i>invoice-final-real</i> — and the numbering history
lives in your head.</p>
<p>Whatever you invoice with, the number needs a record behind it: see
<a href="blog-invoice-number.html">the invoice number is a record, not a detail</a>. With a design
tool you have to keep that record somewhere else, deliberately.</p>

<h2>Two export traps</h2>
<ul>
<li><b>Print vs screen.</b> A design sized for a screen may not sit inside A4 margins when printed.
Export as PDF and look at the actual page, not the canvas.</li>
<li><b>Premium elements.</b> Canva marks the assets that need a paid plan. If an element you used
is premium, the export will tell you — but check before the version your client receives is the
one with something missing.</li>
</ul>

<h2>Where it is the wrong tool</h2>
<p>Recurring billing. If you send the same shape of invoice every month, a design tool makes you
retype the same things and recheck the same sums, every time, with the failure mode above waiting
in each pass. It is also the wrong tool for anything with tax that must reconcile, or for any
process where the client needs a credit note later — a picture of an invoice is hard to correct
honourably.</p>

<h2>A hybrid that actually works</h2>
<p>Use the design tool for what it is good at and the invoicing for what it is good at: build your
look in Canva (header, type, colour), then either reproduce that look in a tool that calculates,
or attach a Canva-made cover sheet to a plain, calculated invoice. Clients see the brand; the
numbers come from arithmetic rather than typing.</p>
<p>If you would rather the whole thing were free and offline, the five-point test in
<a href="blog-no-signup-no-watermark-invoice.html">free invoice generators without sign-up</a>
takes four minutes and tells you what any tool will do before you invest an evening in it.</p>

<p class="caveat">Nothing here is a criticism of Canva, which is good at the thing it is for. It
is a warning about using a design tool as a record — and any tool’s export rules, premium assets
and page sizes can change, so check the file you are about to send.</p>'''),
 dict(
  slug='invoice-for-consultants', cover='invoice-for-consultants', topic='Basics',
  date='2026-12-05', shown='5 Dec 2026', mins=6,
  title='Invoicing as a Consultant: Retainers, Milestones and the Period',
  seo_title='Consultant Invoice: Billing a Retainer, Milestones and Expenses',
  seo='A consultant invoice usually bills time over a period, which is why the retainer is where most of them go wrong. What each billing model needs on the invoice, and how to handle expenses.',
  kw=['consultant invoice', 'retainer invoice', 'consulting invoice template', 'how to invoice a retainer', 'milestone billing'],
  lede='A retainer is not a deposit, and a day rate is not a price. Both of those get discovered the hard way — on the invoice where nobody wrote down what the period covered.',
  excerpt='A retainer is not a deposit, and a day rate is not a price. Both get discovered the hard way — on the invoice where nobody wrote down what the period covered.',
  alt='A clock beside an invoice billed for a period of time',
  body='''
<p>Consulting invoices go wrong in a different place from product invoices. There is rarely a
quantity anyone can count, the work is hard to describe in a line, and the thing being sold is
sometimes availability rather than hours. All of that has to survive being read by a finance team
that was not in the meetings.</p>

<h2>Three ways to bill, and what each invoice must say</h2>
<table>
<caption>Each model needs a different sentence on the invoice</caption>
<thead><tr><th scope="col">Model</th><th scope="col">The invoice must state</th><th scope="col">Where it breaks</th></tr></thead>
<tbody>
<tr><td><b>Time and materials</b></td><td>The period, the hours or days, the rate, and who did them</td><td>Hours nobody agreed to in advance</td></tr>
<tr><td><b>Retainer</b></td><td>The period covered, what is included, and what happens to unused time</td><td>“Retainer” used to mean “deposit”, or the opposite</td></tr>
<tr><td><b>Milestone</b></td><td>Which milestone, what was delivered, what triggered it</td><td>Delivery defined by a date rather than a thing</td></tr>
</tbody>
</table>

<h2>The retainer is the one that goes wrong</h2>
<p>“Retainer” is used for two different arrangements, and the invoice is where the difference is
discovered:</p>
<ul>
<li><b>A fee for availability</b> — you keep capacity free, and the client can use it or not. Two
hours used or twenty, the fee is the same.</li>
<li><b>A prepayment against hours</b> — money up front, drawn down at a rate, and reconciled
against what was actually used.</li>
</ul>
<p>Pick one and put the words on the invoice: <i>retainer for November, availability of 2 days per
week</i>, or <i>retainer against hours — 6 of 10 hours used in November</i>. If unused time carries
over, say so. If it expires, say that too, on the invoice rather than only in the engagement
letter nobody reopens.</p>
<p>And a retainer is not a deposit. A deposit is part payment of a total that already exists; a
retainer is a fee for a period you are holding open. Confusing the two is how a client concludes
they have already paid for work that has not started.</p>

<h2>State the period, or the invoice is arguable</h2>
<p><i>Consulting services</i> is not an invoice line, it is a category. <i>Consulting, November,
16 hours at 95</i> is one. The period gives the invoice edges: it tells the client what they are
paying for and it tells you what you cannot bill again.</p>
<p>For the first and last month of an engagement, pro-rate out loud rather than quietly:
<i>retainer, part month — 6 November to 30 November, pro-rated</i>.</p>

<h2>Day rates need a unit</h2>
<p>What is a day? Eight hours, or seven, or “until it is done”? If the invoice says <i>3 days at
600</i>, the only reasonable question is whether it was three days — and a client who thinks a day
means eight hours will count. State the unit and the increments: <i>day rate 600, charged in half
days, travel time charged at half rate</i>. It is the least glamorous sentence on the invoice and
the one that ends the most arguments.</p>

<h2>Milestones: invoice against delivery, not against a date</h2>
<p><i>On delivery of the report</i> is enforceable by both sides. <i>On 15 November</i> is a date
that arrives whether or not the report does, and then someone has to be blamed.</p>
<p>Decide in advance whether delivery means sent or accepted. If a client has 10 working days to
review, the invoice should say the milestone is complete on delivery and note the review window,
otherwise “we haven’t accepted it yet” becomes the reason you are paid in February.</p>

<h2>Expenses, which are 90% of the arguments</h2>
<ul>
<li><b>Agree the policy before the first invoice</b>, not the first receipt: pre-approved only, or
anything reasonable under a stated cap.</li>
<li><b>List them as their own block</b> on the invoice rather than folded into a fee. Attach the
schedule or the receipts.</li>
<li><b>Say whether you add an admin charge</b> — 10% handling is a legitimate choice and looks like
unexplained padding when it is not stated.</li>
<li><b>Recharge named things</b>: travel, accommodation, software licences, printing. The named ones
get paid without comment; the aggregated ones get queried.</li>
</ul>

<h2>If they need a purchase order</h2>
<p>Larger clients cannot pay an invoice without a reference, and their system will not tell you
that — it will simply not pay. Ask before you send the first invoice, and put their PO number on it
next to yours. There is more on that in
<a href="blog-payment-terms-explained.html">payment terms that get paid</a>.</p>

<h2>And keep a record of the hours</h2>
<p>Time and materials work lives or dies on the timesheet behind it. You do not have to send the
timesheet, but you should be able to produce it a year later — the invoice number is the record the
client keeps, and <a href="blog-invoice-number.html">the number is what they will quote back to
you</a> when they ask.</p>

<p class="caveat">How retainers and deposits are treated for tax, whether interest and
administrative charges are lawful, and what a valid invoice must contain all differ by country.
This is about presenting the work clearly, not tax or legal advice.</p>'''),
 dict(
  slug='late-fees', cover='late-fees', topic='Money',
  date='2026-12-05', shown='5 Dec 2026', mins=6,
  title='Late Fees and Late Payment Interest: Can You Actually Charge Them?',
  seo_title='Late Payment Interest: What You Can Charge and What Actually Works',
  seo='A late fee you never mentioned cannot be added afterwards. How to state interest before you invoice, why it is rarely collected, and what actually gets a client to pay.',
  kw=['late payment fee', 'charge interest on late invoices', 'late fee invoice wording', 'statutory interest late payment', 'overdue invoice interest'],
  lede='Two questions get muddled here: what you are allowed to charge, and what you will ever collect. The first is a drafting problem. The second is a relationship problem, and it is the one that decides whether you get paid.',
  excerpt='Two questions get muddled here: what you are allowed to charge, and what you will ever collect. The first is a drafting problem. The second is a relationship problem.',
  alt='An hourglass beside an invoice whose total has grown a late fee',
  body='''
<p>Every freelancer eventually asks whether they can bill interest on an invoice nobody paid. The
honest answer has two halves, and they are not the ones people want: <b>yes, if you wrote it down
first</b>, and <b>it will rarely be the thing that gets you paid</b>.</p>

<h2>The rule that decides everything</h2>
<p>A charge that was not in the terms the client agreed to cannot be added to the invoice afterwards.
You cannot decide on day 45 that the amount is now 8% larger. So the decision is not “should I
charge this on this invoice” — it is “what is my policy, stated in advance, on every invoice I
send”.</p>
<p>That is a five-minute job done once, and a permanent argument avoided.</p>

<h2>What you can usually charge — check your own country</h2>
<p>Three different things sit under the same heading, and they are not alternatives:</p>
<ul>
<li><b>Statutory interest.</b> Some jurisdictions give a business a default right to interest on
late commercial payments even when nothing was agreed. Where that exists, it often also entitles
you to a fixed recovery sum. It does not apply everywhere, and it often does not apply to consumers.</li>
<li><b>Contractual interest.</b> A rate you set in your terms. This is the one you control, and it
usually replaces the statutory rate rather than adding to it.</li>
<li><b>A fixed late fee or admin charge</b> — a flat amount for chasing. Simple to administer, and
harder to justify as anything other than a deterrent.</li>
</ul>

<h2>How to write it</h2>
<p>A rate, a start point, and a basis — in one sentence:</p>
<blockquote><p>Overdue amounts carry interest at 2% per month from the day after the due date, calculated daily
and applied monthly.</p></blockquote>
<p>Then a second sentence that matters more than the first: <i>interest does not affect the amount
due or the date it was due.</i> Without it, someone will eventually argue that raising interest
means the clock restarted, or that the invoice is disputed.</p>
<p>If you invoice consumers, be careful: in many countries a late fee against a consumer needs to be
explicitly agreed, and can be challenged as unfair. A flat fee is more likely to survive scrutiny
than a punitive rate.</p>

<h2>Why it rarely gets collected</h2>
<p>The arithmetic is against you. On a 900 invoice, two months at 2% is 36 — smaller than the time
it takes to argue about it, and smaller than the goodwill you might lose by opening with a charge.
Enforcement costs more than the interest unless the sum is large.</p>
<p>So treat interest as <b>a lever and a deterrent</b>, mentioned early rather than applied as
revenge: <i>the invoice went overdue on the 19th, so interest starts accruing from the 20th at the
rate on the invoice</i> is a factual sentence that produces a payment. It is a threat of a
reduction in civility, not a revenue line.</p>

<h2>What actually works, in order</h2>
<ol>
<li><b>A stated due date</b>, computed and printed, not “net 30”. Details in
<a href="blog-payment-terms-explained.html">payment terms that get paid</a>.</li>
<li><b>A reminder two days before the due date.</b> Not after — before. It is the single highest
value message in the whole process, and it is friendly.</li>
<li><b>A phone call on day three</b>, not an email. Email is easy to postpone; a conversation is not.</li>
<li><b>Pausing the next piece of work</b> on that client until the account is clear. Stated in
advance, this is policy; invented on the day, it is a snub.</li>
<li><b>A deposit for next time.</b> The most effective late fee is a payment before the work, and it
never needs to be collected.</li>
</ol>
<p>The full sequence, with the wording, is in
<a href="blog-chasing-late-payments.html">chasing a late payment without burning the client</a>.</p>

<h2>If you do decide to charge it</h2>
<p>Show the working. A line reading <i>late payment interest, 42 days at 2% per month on 900</i> is
checkable and hard to argue with. A line reading <i>late fee 100</i> is the start of a different
conversation — one about whether you are annoyed with them.</p>
<p>Issue it as a separate line on the next invoice, or as its own invoice referencing the overdue one.
Do not silently net it off a payment you receive, and never apply it without having told the client,
twice, that it was accruing.</p>

<h2>The paragraph to add to your terms</h2>
<p>Something shaped like this, adjusted to your jurisdiction:</p>
<blockquote><p>Payment is due on the date shown on the invoice. Amounts outstanding after that date may carry
interest at [rate] per month from the day after the due date. Interest is charged without prejudice
to the original amount and date due. Where a fixed sum is permitted in addition to interest, that
sum may also be charged.</p></blockquote>
<p>Have someone local check the wording once. Then stop thinking about it, because the value is in
having it there, not in using it.</p>

<p class="caveat">Whether you may charge interest at all, at what rate, and whether the same rules
apply to business and consumer customers varies widely by country, and in some places the right is
statutory rather than contractual. This is how to write a policy clearly — not legal advice.</p>'''),
 dict(
  slug='invoice-template-excel', cover='invoice-template-excel', topic='Tools',
  date='2026-12-05', shown='5 Dec 2026', mins=6,
  title='The Excel Invoice Template Problem (and How to Make One Behave)',
  seo_title='Excel Invoice Template: Why Spreadsheets Break and How to Fix Yours',
  seo='A spreadsheet adds up your totals, which is why it beats a document — and then breaks on printing, stray cell edits and a number that gets overwritten. How to make an Excel invoice behave.',
  kw=['excel invoice template', 'invoice template excel', 'google sheets invoice template', 'free invoice template spreadsheet'],
  lede='A spreadsheet is the right free tool if you want the sums done for you, and the wrong tool for a record. Most of the pain comes from asking one file to be both.',
  excerpt='A spreadsheet is the right free tool if you want the sums done for you, and the wrong tool for a record. Most of the pain comes from asking one file to be both.',
  alt='A spreadsheet grid whose last row spills past the printed page edge',
  body='''
<p>If a document template fails on arithmetic, a spreadsheet fails on everything else. That is a
fair trade in some situations and a bad one in others, and knowing which you are in is most of the
work. <a href="blog-invoice-template-google-docs.html">The Docs template</a> has exactly the
opposite failure profile: clean to print, and no sums at all.</p>

<h2>Where a spreadsheet genuinely wins</h2>
<ul>
<li><b>The totals calculate.</b> Change a line and the subtotal, tax and total follow. This is the
thing a document cannot do, and it is not a small thing.</li>
<li><b>One number changes everything.</b> A currency rate in a single cell, a tax rate, a discount —
set once, applied everywhere.</li>
<li><b>A log sheet and an invoice sheet in one file</b>, which is the closest a spreadsheet gets to
being a records system.</li>
<li><b>It is already installed</b>, and if it is Google Sheets it is also on your phone and free.</li>
</ul>

<h2>Where it breaks: printing</h2>
<p>The spreadsheet does not know where the paper ends. Everything about invoice printing is
persuading it.</p>
<ul>
<li><b>Set the print area</b> (Page Layout → Print Area), or you will print forty empty rows.</li>
<li><b>Repeat the header rows</b> with Print Titles, so page 2 gets column headings rather than a
naked grid.</li>
<li><b>Fit to one page wide</b>, not one page total — otherwise a long invoice shrinks to
illegibility rather than running to page 2.</li>
<li><b>Turn gridlines off</b> for printing. Nobody wants a ruled invoice.</li>
<li><b>Set row heights before exporting</b>, not after. A row that looks fine on screen crops at the
bottom on paper.</li>
</ul>
<p>The classic failure is the one that survives all five fixes: fifteen line items, and the
totals block lands alone on page two. The only real remedy is fewer lines per invoice, or a tool
that paginates for you.</p>

<h2>Where it breaks: it is a record as well as a form</h2>
<p>This is the deeper problem. The same file is the blank invoice and the history of every invoice,
and those two jobs pull against each other.</p>
<ul>
<li><b>The number is a cell.</b> Someone drag-fills it, or copies last month’s sheet and forgets to
change it, and now two invoices share a number. The discipline that fixes this is in
<a href="blog-invoice-number.html">the invoice number is a record, not a detail</a>.</li>
<li><b>Editing for next month overwrites this month.</b> Unless you “save as” every time — which is
its own slow-motion version of the same mistake.</li>
<li><b>A sent file is editable.</b> If the client has the .xlsx, they have a mutable invoice. Send
the PDF and keep the sheet.</li>
</ul>

<h2>Where it breaks: a stray keystroke in a formula</h2>
<p>One of the most common causes of a wrong invoice is not arithmetic — it is a totals cell that
became a number somebody typed over. Two protections, both under a minute:</p>
<ul>
<li><b>Lock the formula cells</b> (Format Cells → Protection → Locked), then Review → Protect Sheet
and leave only the input cells unlocked.</li>
<li><b>Insert rows inside the range</b>, never below it. A SUM that covers rows 10–24 silently stops
counting a row added at 25.</li>
</ul>

<h2>Where it breaks: rounding</h2>
<p>Tax calculated per line and then added does not always equal tax calculated on the total. The
difference is a penny, and a penny is enough to make a client’s bookkeeper reopen the file. Decide
which method you use, wrap it in <code>ROUND()</code> so it is deliberate rather than accidental,
and state on the invoice that tax is calculated per line if it is.</p>

<h2>If you are going to use one, set it up like this</h2>
<ol>
<li><b>Two sheets:</b> <i>Invoice</i> for the printable page, <i>Log</i> for the record — number,
date, client, total, paid.</li>
<li><b>Number from the log</b>, so it cannot repeat: the invoice number cell reads
<code>=MAX(Log!A:A)+1</code>.</li>
<li><b>Print area set, header rows repeated, gridlines off, fit to one page wide.</b></li>
<li><b>Formula cells locked, input cells not.</b></li>
<li><b>One file per year</b>, saved as a copy per invoice, named with the invoice number.</li>
<li><b>Export to PDF and send that.</b> The sheet stays the working copy.</li>
</ol>

<h2>When to stop using it</h2>
<p>The overhead is fine at one or two clients a month. It stops being fine when you need the same
job invoiced twice — a deposit and a balance, or an invoice and a credit note — because that is
when hand-made copies start to disagree with each other, and when nobody can reconstruct the file
six months later. If that is where you are, this is the point at which
<a href="blog-no-signup-no-watermark-invoice.html">a five-minute test of any free tool</a> is
worth more than another hour in a spreadsheet.</p>

<p class="caveat">Tax rounding rules, what a valid invoice must contain, and whether a
spreadsheet export satisfies a given authority all vary. This is about making a template behave, not
tax advice.</p>'''),
 dict(
  slug='invoice-for-tradespeople', cover='invoice-for-tradespeople', topic='Basics',
  date='2026-12-05', shown='5 Dec 2026', mins=6,
  title='Invoicing for Tradespeople: Materials, Labour and the Job Number',
  seo_title='Tradesman Invoice: Materials and Labour on Separate Lines',
  seo='A trades invoice does two jobs: it bills your time and it accounts for the parts. Why the split matters, what the job number is for, and what to do when extras appear mid-job.',
  kw=['tradesman invoice', 'invoice for builders', 'plumber invoice template', 'electrician invoice template', 'materials and labour invoice'],
  lede='A single “for work carried out” line is how a fair price becomes an argument. Materials and labour get queried differently, taxed differently in some places, and remembered differently when something fails two years later.',
  excerpt='A single “for work carried out” line is how a fair price becomes an argument. Materials and labour get queried differently, and remembered differently when something fails.',
  alt='A toolbox beside an invoice split into a labour block and a materials block',
  body='''
<p>Most trades invoices are one line: <i>for work carried out, 900</i>. It is quick to write and
it tells the client nothing, which is fine until the day they query it — and by then the only
person who remembers the job is you.</p>
<p>Splitting the invoice takes a few more seconds and removes most of the arguments.</p>

<h2>Why the split earns its keep</h2>
<ul>
<li><b>Queries get smaller.</b> “Why twelve hours?” is a conversation about hours. “Why 900?” is a
conversation about your entire existence as a business.</li>
<li><b>The parts are accountable.</b> If a fitting fails inside its warranty, the invoice shows you
billed the fitting. That is much easier to defend than a lump sum.</li>
<li><b>Markup is visible, so it stops being suspicious.</b> A stated materials markup reads like a
policy; a hidden one reads like a trick when the client finds out.</li>
<li><b>Some places tax the two differently</b> — goods and services do not always sit in the same
box. Worth checking before you assume the total is the total.</li>
</ul>

<h2>The four lines that cover most jobs</h2>
<ol>
<li><b>Labour</b> — hours at a rate, or days at a day rate with the days stated. “3 days” is
checkable; “labour” is not.</li>
<li><b>Materials</b> — itemised where it is short, or “materials, see attached supplier receipt”
with the number of the receipt on the invoice. If you add a markup, say so in one line.</li>
<li><b>Consumables and fixed costs</b> — fixings, skip hire, parking, mileage at a stated rate.
These are the lines clients ask about least when they are named.</li>
<li><b>Subcontractor</b> — their invoice recharged. Say whether you added a margin. A client who
finds a second invoice later, with a different total, will assume the worst.</li>
</ol>

<h2>The job number does the heavy lifting</h2>
<p>Most trades jobs already have a chain: an enquiry, a quote, a job, an invoice. Carry the same
reference all the way down and the client’s paperwork joins itself up.</p>
<p>So the invoice says <i>Re: job 4471 — bathroom refit, 12 Arden Road</i>, not <i>for work carried
out</i>. The quote was 4471, the day book says 4471, and when the client calls in March they only
have to say 4471. It is the same discipline described in <a href="blog-invoice-number.html">the
invoice number is a record, not a detail</a>, applied to the job rather than the invoice.</p>
<p>If you quoted first, the quote needs a number of its own so the invoice can point back at it —
see <a href="blog-invoice-document-types.html">the documents in order</a> for how quotes,
proformas and invoices stack.</p>

<h2>Extras: the part that ends in tears</h2>
<p>Nearly every unhappy trades invoice is an extra. The work was real, the price was fair, and it
was agreed verbally on a Tuesday when both of you were standing in a hallway.</p>
<p>Two habits that cost almost nothing:</p>
<ul>
<li><b>Write the extra down on the day</b> — what it was, what it costs, the date. A photo of the
problem is worth having too.</li>
<li><b>Message the number before you do the work</b>, not after. Even “this needs another 180 for
the extra joist, ok?” and a thumbs-up in reply is a written agreement you can both find.</li>
</ul>
<p>Then invoice it against the same job number as a distinct line. Extras are not a second invoice
unless the client asked for the work as a separate job.</p>

<h2>Deposits, staged payments and retention</h2>
<ul>
<li><b>Small jobs:</b> invoice on completion, terms due on receipt. There is nothing to stage.</li>
<li><b>Materials-heavy jobs:</b> a deposit covering materials up front, then labour on completion.
Say whether the materials element is refundable if the job is cancelled — if you have already
bought the parts, it usually is not, and that should be a stated term rather than a surprise.</li>
<li><b>Larger work:</b> staged payments against defined stages. “On completion of first fix” is
checkable; “on progress” is not.</li>
<li><b>Retention</b>, where your trade uses it: put the percentage and the release date on the
invoice as a line. Retention lives or dies by whether anyone remembers to ask for it, and the
invoice is the only place that remembers.</li>
</ul>

<h2>Two lines clients look for and rarely find</h2>
<p><b>“Not VAT registered.”</b> If you are not registered, say so, especially to business clients.
It saves the assumption that your price excludes tax, and it saves them a phone call to their
accountant about a number they cannot reclaim.</p>
<p><b>“Payment due 19 December 2026.”</b> A date, not just “30 days”. The reasoning is in
<a href="blog-payment-terms-explained.html">payment terms that get paid</a>, and it applies to a
400 invoice as much as a 4,000 one.</p>

<h2>The invoice, in order</h2>
<p>Job number and address, then the job and invoice dates (they are often different), then the four
lines above, then the total, then the terms and how to pay — including the reference to quote, so
the payment lands against the right job instead of sitting unallocated in your account.</p>

<p class="caveat">VAT and equivalent sales taxes, retention practice and what a valid invoice must
contain all vary by country and sometimes by trade. This is how to present the work clearly, not
tax advice — check your own rules before relying on any of it.</p>'''),
 dict(
  slug='credit-notes', cover='credit-notes', topic='Records',
  date='2026-12-05', shown='5 Dec 2026', mins=6,
  title='Credit Notes: How to Fix an Invoice You Already Sent',
  seo_title='Credit Note: What It Is, How to Number It and When to Issue One',
  seo='A sent invoice is a record, and records are corrected with a credit note rather than an edit. When to issue one, the six fields it needs, and how it relates to a refund.',
  kw=['credit note', 'what is a credit note', 'credit note vs refund', 'how to write a credit note', 'cancel an invoice'],
  lede='The invoice already asked for the money. A credit note is the only document that can take part of that ask back without leaving two versions of the same number in the world.',
  excerpt='The invoice already asked for the money. A credit note is the only document that can take part of that ask back without leaving two versions of the same number in the world.',
  alt='An invoice with a second document carrying a minus sign, reducing the amount owed',
  body='''
<p>Sooner or later an invoice goes out wrong. The rate was the old one, the work came in short,
the client cancelled half of it, or you billed the same thing twice.</p>
<p>The instinct is to fix the file and send it again. Don’t. An invoice that has left your hands is
a record — for the client, for your books, and in most places for a tax authority. Correcting it by
editing produces two versions of one number, and no way afterwards to tell which version anyone
filed. <a href="blog-invoice-document-types.html">The documents in order</a> puts the credit note
where it belongs in the chain.</p>

<h2>What a credit note is</h2>
<p>A credit note is a document that <b>reduces a debt that already exists</b>. It references the
invoice it corrects, states the reason, and shows the amount coming off. It is not a new invoice,
not a receipt, and not an apology — it is a correction to the record, with its own number.</p>
<table>
<caption>Which document for which mess</caption>
<thead><tr><th scope="col">Situation</th><th scope="col">What to issue</th></tr></thead>
<tbody>
<tr><td>Wrong amount, not sent yet</td><td>Fix the invoice. Nothing exists to correct</td></tr>
<tr><td>Wrong amount, already sent</td><td>Credit note, then a new invoice if money is still due</td></tr>
<tr><td>Work cancelled after invoicing</td><td>Credit note for the full amount</td></tr>
<tr><td>Discount agreed after invoicing</td><td>Credit note for the difference</td></tr>
<tr><td>Returned goods or reduced quantity</td><td>Credit note for the returned part</td></tr>
<tr><td>Same thing invoiced twice</td><td>Credit note on the duplicate. Never delete it</td></tr>
</tbody>
</table>

<h2>The six fields</h2>
<ol>
<li>The words <b>credit note</b>, where “invoice” would otherwise sit.</li>
<li>Its own number, from its own series.</li>
<li>Its date — the date you issued it, not the date of the original.</li>
<li>The invoice it corrects: <b>number and date</b>. Without this it is a document floating free.</li>
<li>The reason, in one short line. “Work cut short, second fix not required” ends the conversation.</li>
<li>The amount, and the tax treated the same way as it was on the invoice.</li>
</ol>

<h2>Numbering: a second series, not a reuse</h2>
<p>Give credit notes their own sequence — <code>CN-0001</code>, <code>CN-0002</code> — and never
reach into the invoice numbers for one. The reasoning is the same as for
<a href="blog-invoice-number.html">the invoice number itself</a>: a number is a permanent
identifier, so it can never be reused for a different document. Two reasons, both practical: your invoice series stays
continuous and walkable, and a credit note that shows up in a list of invoices never gets mistaken
for a bill.</p>
<p>If you would rather keep one series, something like <code>INV-0043-C</code> is also fine. What is
not fine is reissuing number 0043 for a different document, or leaving 0043 out of the run because
you deleted it. Holes in a sequence cost you an afternoon with an accountant later; a separate
prefix costs you nothing.</p>

<h2>Negative, or just “less”?</h2>
<p>Both work: <b>−300.00</b>, or <b>300.00</b> labelled <i>credit</i>. Pick one and stay with it
across the series, because the failure mode is arithmetic — a client’s bookkeeper adds a positive
300 believing it is a charge and the account is out by 600.</p>
<p>The clearest version states the outcome in words underneath: <i>invoice 0042 reduced from 1,200
to 900</i>. Nobody has to work out what the number means.</p>

<h2>The tax stays in step</h2>
<p>If the original invoice charged tax, the credit note shows the same rate coming back off, on the
same base. That is what lets both sides’ records stay balanced: your client’s input tax and your
output tax move together, and neither of you is left explaining a leftover amount at the end of a
quarter.</p>

<h2>Refund or credit?</h2>
<p>These are two steps and people treat them as one.</p>
<ul>
<li><b>The credit note</b> says: you no longer owe this.</li>
<li><b>The refund</b> is the money physically going back.</li>
</ul>
<p>If the client already paid, the credit note reduces what they owe to nothing — and then you owe
them. If they have not paid yet, the simplest resolution is often to apply the credit to their
next invoice, which you should write on the note: <i>to be offset against the next invoice</i>. That
line saves a transfer in each direction.</p>

<h2>A worked one</h2>
<p>Invoice 0042 went out for 1,200. The second fix turned out not to be needed, and the job was
really worth 900.</p>
<ul>
<li><b>Credit note CN-0007</b>, dated today, for 300, referencing invoice 0042 of 3 December,
reason “second fix not required”.</li>
<li>Invoice 0042 stays exactly as it was. It is not marked void, not edited, not withdrawn.</li>
<li>If the client had already paid 1,200, CN-0007 is your authority to send 300 back. If they had
not paid, they now owe 900 and CN-0007 is the explanation.</li>
</ul>
<p>Two documents, one number each, and the whole thing explainable a year later to someone who was
not there.</p>

<h2>What not to do</h2>
<ul>
<li><b>Don’t edit the sent invoice.</b> The client may already have filed it.</li>
<li><b>Don’t delete it.</b> A missing number in a sequence is the first thing an accountant asks
about.</li>
<li><b>Don’t write “VOID” across a copy</b> and call that the correction — that is an annotation,
not a document with a number.</li>
<li><b>Don’t issue a second invoice for the corrected total</b> without a credit note on the first.
For a while both will be live, and one of them will get paid.</li>
</ul>

<p class="caveat">Whether a credit note is legally required, what it must contain, and the time
limits for issuing one differ by country and by tax regime. This is the plain-English shape of the
document and the habit worth forming — check your own authority for the formal requirements.</p>'''),
 dict(
  slug='no-signup-no-watermark-invoice', cover='no-signup-no-watermark-invoice', topic='Tools',
  date='2026-12-05', shown='5 Dec 2026', mins=6,
  title='Free Invoice Generators Without Sign-Up or Watermark: What to Check',
  seo_title='Free Invoice Generator, No Sign-Up, No Watermark: A Five-Point Check',
  seo='Free invoice tools differ in three ways that matter: whether they need an account, whether the PDF carries their branding, and where your client data goes. How to check before you type a real invoice in.',
  kw=['free invoice generator no sign up', 'invoice generator without watermark', 'invoice maker no account', 'free invoice maker no email'],
  lede='“Free” means one of three things, and only one of them is actually free. Here is how to tell which kind you have opened — before you type a real client into it.',
  excerpt='“Free” means one of three things, and only one of them is actually free. How to tell which kind you have opened before you type a real client into it.',
  alt='A clean invoice with a branding band and an account badge struck out',
  body='''
<p>Every free invoice tool says it is free. The word is doing three different jobs, and the
difference only shows up on the second invoice — when the account request appears, or the footer
line turns out to be on the PDF you sent a client.</p>

<h2>Three kinds of free</h2>
<ol>
<li><b>Free because nothing is being sold.</b> The tool runs in your browser, the file stays on
your device, and there is no account because there is no business model to feed. Rare, and the
only one that is free in the plain sense.</li>
<li><b>Free tier.</b> A real product with a paywall behind it. You get the form and the PDF, and
the bill arrives as a branding line, a watermark, a cap on invoices per month, or the moment you
try to remove their logo.</li>
<li><b>Free because you are the product.</b> Your invoices — client names, addresses, amounts —
get uploaded somewhere, and the thing being monetised is not the software.</li>
</ol>
<p>None of these is dishonest. All three are worth knowing which one you are in before you type a
client’s address.</p>

<h2>Check one: does it want an account?</h2>
<p>Make a test invoice and export it. Then ask what happens the second time. If the first export
worked and the second wants an email address, you have found the paywall — and you have found it
before your client’s details are in it.</p>

<h2>Check two: look at the PDF, not the preview</h2>
<p>A watermark is often not in the editor at all. It appears on export, or on the second page, or
as a footer line reading <i>created with …</i>, or as a small badge in a corner. Export first, open
the actual file, and look at the corners and the bottom of every page.</p>
<p>Worth knowing: PDFs also carry metadata, and some tools stamp their name into the
Producer or Creator field. That does not appear on the printed page, but it is there in the file if
someone looks. Our own PDFs carry whatever the browser writes, which is the browser’s name, not
ours.</p>

<h2>Check three: did the invoice leave your device?</h2>
<p>This is the one people skip, and it is the one that matters. An invoice contains a client’s
name, address, and what they paid you — a small but genuinely personal dataset, and one that is
commercially sensitive besides.</p>
<p>Two ways to test it without reading any code: turn off your connection after the page has
loaded and see whether it still works, or open the browser’s network panel and watch whether
anything is sent when you press the button. If the tool stops working offline, something was
being uploaded. There is more on the trade in
<a href="blog-where-data-lives.html">where your invoices actually live</a>.</p>

<h2>Check four: can you get the document back out?</h2>
<p>Two questions. Is the output a file you can email, or a link the client has to open — a link,
by the way, that keeps pointing at whatever the document says later. And can you export the data
behind it, so that leaving the tool does not mean losing your records?
<a href="blog-json-backup.html">A backup you can read</a> is the standard worth holding tools
to.</p>

<h2>Check five: what happens when you need it tomorrow?</h2>
<p>Invoicing happens at the worst moments — on a phone, in a van, at a client’s kitchen table with
one bar of signal. A tool that needs a connection at the moment of invoicing is a tool that fails
exactly when you are standing in front of the person you are billing.
<a href="blog-offline-invoicing.html">Invoicing with no signal</a> is the test worth running in
advance rather than discovering.</p>

<h2>The four-minute test</h2>
<p>Before trusting any free tool with a real invoice, do one fake one: client “Test Ltd”, three
lines, export, open the PDF, check the corners, then try the same thing with your connection off.
Four minutes, and it tells you almost everything on this page.</p>

<h2>What Billfold does, and what it does not</h2>
<p>Since this is our site, the honest version rather than the sales version.</p>
<p><b>What it does:</b> no account, no email, no upload; the invoice is produced in your browser
and printed to PDF by your own device, so there is no watermark and nothing to remove; it works
with no connection; and the saved list exports as JSON you can read.</p>
<p><b>What it does not do:</b> there is no cloud sync, so getting an invoice from your phone to a
laptop means exporting the file and importing it. There is nothing that chases a late payer for
you. There is no accounting integration, no multi-user access, and no help if you lose the device
and never exported a backup. If you need any of those, this is the wrong tool and one of the
bigger products will serve you better.</p>

<p class="caveat">Nothing here is a claim about any other product; free tiers change constantly
and a limit that exists today may be gone next month. Run the test on whatever you are about to
use — that is the point of the test.</p>'''),
 dict(
  slug='invoice-template-google-docs', cover='invoice-template-google-docs', topic='Tools',
  date='2026-12-05', shown='5 Dec 2026', mins=7,
  title='The Google Docs Invoice Template, and Where It Breaks',
  seo_title='Google Docs Invoice Template: Where It Works and Where It Breaks',
  seo='A Google Docs invoice template is free, familiar and better than its reputation. It fails in three places that are not the layout: the arithmetic is yours, the file stays editable, and the page break.',
  kw=['google docs invoice template', 'invoice template google docs', 'invoice in google docs', 'free invoice template', 'how to make an invoice in google docs'],
  lede='The complaints about a Docs template are usually about how it looks. That is the one thing that is fine. The costs are the sums you type by hand, the file that never stops being editable, and the page break that arrives unannounced.',
  excerpt='The complaints about a Docs invoice template are usually about how it looks — which is the one thing that is fine. The costs are elsewhere.',
  alt='A document window whose table breaks across the page edge, one row spilling onto the next page',
  body='''
<p>Search for a free invoice template and Google Docs is the first honest answer. It is free, it
is already open in another tab, and the result looks like a document rather than a form. For a lot
of jobs that is the whole requirement met.</p>
<p>The complaints about it are usually about how it looks. That is the one thing that is fine. The
costs are in three other places, and they only show up once an invoice is long, or late, or
argued about.</p>

<h2>Where a Docs template is genuinely fine</h2>
<p>One client, one page, four lines, someone who wants a PDF and pays within a week. You will
spend less time in Docs than you would creating an account anywhere else. If that describes your
invoicing, keep it — nothing below bites hard enough to be worth changing a habit.</p>

<h2>Failure one: the arithmetic is yours</h2>
<p>Docs will not add up a column. There is no formula field of the kind Word has had for decades,
so the subtotal, the tax and the total are figures you typed. Each is a chance to disagree with
the lines above it, and a total that does not match its own lines is the fastest way to get an
invoice returned — worse for your cash flow than one that arrives a day late.</p>
<p>The usual patch is a spreadsheet for the sums and a document for the look. That is honest, but
it doubles the work and leaves you keeping two files in step.</p>

<h2>Failure two: the file never stops being editable</h2>
<p>A Doc is not a fixed artefact. Anyone with edit access can change a number after you have sent
it, and a shared link points at whatever the document says <i>now</i> — so a client who filed your
invoice in March has filed something that can change in April. An invoice is a record; a record
that can be edited by the other party is not one.</p>
<p>The fix is to send a PDF and keep the Doc as a working copy. That means your sent invoice and
your working file are two different things, which is worth being deliberate about rather than
discovering later.</p>

<h2>Failure three: the page break</h2>
<p>Credit where it is due: Docs has improved here. You can pin a table’s header row so it repeats
on every page the table spans (<i>Format → Table → Table properties → Pin header row(s)</i>), and
you can stop a single row splitting across the break. Both arrived in December 2021, so any guide
telling you a Docs table cannot repeat its header is out of date.</p>
<p>The problem that remains is the one nobody sets up on purpose. A five-line invoice is one page
and looks great; a fifteen-line invoice spills, and the spill lands wherever it lands — a single
row marooned at the top of page two, or the total alone on a page nobody turns over. Pinning and
no-split give you control of the rows, but you are still the one adjusting the last few rows by
hand every time the job gets longer.</p>

<h2>The fourth thing, which surprises people: the print header</h2>
<p>Print a Doc through the browser and Chrome adds the document title, the date and the URL across
the top and bottom of the page — unless you turn headers and footers off in the print dialog every
single time. Yes, your client gets to see the address of a document that is usually not shared
with them. There is more on that in
<a href="blog-print-to-pdf.html">what happens when you press Download PDF</a>, where the same
setting decides whether the address ends up on the invoice.</p>

<h2>The invoice number still has to come from somewhere</h2>
<p>A template cannot increment anything. Each invoice is a copy, and the number is a piece of
text you retype — so it drifts, repeats, or gets skipped during a busy week, and nothing warns
you. That matters more than it looks: a sequence with holes in it is the first thing an accountant
asks about. <a href="blog-invoice-number.html">The invoice number is a record, not a detail</a>
explains why, and what a clean series looks like.</p>

<h2>If you are going to use one anyway, make it behave</h2>
<ul>
<li><b>Set the page size and margins first</b>, before you write anything. A4 or Letter, and enough
margin that a home printer will not clip the edge.</li>
<li><b>Turn off the browser’s headers and footers</b> in the print dialog — or use <i>File →
Download → PDF</i>, which never adds them.</li>
<li><b>Pin the header row</b> and uncheck <i>Allow row to overflow across pages</i> on the line
items.</li>
<li><b>Write the due date, not the term.</b> “Payment due 29 December 2026” survives being
forwarded; “Net 30” makes the reader count from a date they have to go and find.</li>
<li><b>Write the number on it before you copy the file</b>, not after.</li>
<li><b>Keep a log of numbers somewhere else</b> — a sheet, a text file, anything that outlives
the document.</li>
</ul>

<h2>What a template cannot do, however well you set it up</h2>
<p>A template is a document. A generator is a document <i>maker</i>: it recalculates when a line
changes, paginates itself, repeats the running header on every page, and exports a fixed PDF that
is nobody’s working copy. The trade is that a generator is still just a form — it will not keep
your records for you, and it will not chase anyone. That part was always yours.</p>'''),
 dict(
  slug='invoice-for-photographers', cover='invoice-for-photographers', topic='Basics',
  date='2026-12-05', shown='5 Dec 2026', mins=6,
  title='Invoicing for Photographers: Booking Fees, Licences and the Balance',
  seo_title='Photography Invoice: Booking Fee vs Deposit, the Licence Line, the Balance',
  seo='What belongs on a photography invoice: booking fee versus deposit, the licence line most photographers leave in the contract, costs that are not your fee, and what to do when a shoot is cancelled.',
  kw=['photography invoice', 'photographer invoice template', 'photography deposit invoice', 'invoice for photoshoot', 'photography licence fee invoice'],
  lede='A photography invoice is two documents wearing one hat: payment for your time, and a licence for the pictures. Keeping them apart is what prevents the argument that arrives six months later.',
  excerpt='A photography invoice is two documents wearing one hat: payment for your time, and a licence for the pictures. Keeping them apart prevents the argument that arrives six months later.',
  alt='A camera beside an invoice carrying a licence for the photographs',
  body='''
<p>Most photography pricing arguments are not about money. They are about what the money bought.
One number covers the day, the editing, the travel and a set of usage rights, and nobody wrote
down where one ends and the next begins. The invoice is the last document in that chain, and often
the only one the client’s finance team will ever look at.</p>

<h2>Booking fee and deposit are not the same word</h2>
<p>They get used interchangeably, which is why cancellation conversations go badly.</p>
<ul>
<li>A <b>booking fee</b> is money for holding the date. It is earned the moment you turn other work
away for that day, and it is normally non-refundable. It is not a payment towards anything.</li>
<li>A <b>deposit</b> is part payment of the total. It reduces what is left to pay and must be
referenced on the final invoice so nobody bills the same money twice.</li>
</ul>
<table>
<caption>Two ways to take money up front</caption>
<thead><tr><th scope="col"></th><th scope="col">Booking fee</th><th scope="col">Deposit</th></tr></thead>
<tbody>
<tr><td><b>What it pays for</b></td><td>Holding the date</td><td>A share of the final total</td></tr>
<tr><td><b>Refundable</b></td><td>Normally not, if the date was held</td><td>Per your terms, often partly</td></tr>
<tr><td><b>Reduces the balance</b></td><td>Only if you decide it does</td><td>Always</td></tr>
<tr><td><b>On the final invoice</b></td><td>Shown as a credit if it counts</td><td>Shown as “less deposit received”</td></tr>
</tbody>
</table>
<p>Whichever you choose, put the words on the invoice itself. A client who has read “booking fee” on
the document knows why it is not returned when they cancel; one who has only ever heard it in a
phone call will ask for it back.</p>

<h2>The licence line most photographers leave in the contract</h2>
<p>You are selling two things: your time, and permission to use the results. The permission is
usually buried in the contract, and the contract is usually not what the client’s accounts payable
team has on file when they authorise the payment.</p>
<p>Restating the essentials on the invoice costs one line and settles a lot: <i>licence — social
media and website use, 2 years, UK, non-exclusive, credit required</i>. Not the whole grant, just
enough that the invoice file is self-contained. If the client later asks why an agency is using the
images, the invoice is the document that answers it.</p>

<h2>Costs that are not your fee</h2>
<p>Give the pass-through costs their own lines instead of baking them into a day rate:</p>
<ul>
<li><b>Travel</b> — state the rate, not just a figure. “Mileage, 180 miles at 45p” is checkable;
“travel 81” invites a question.</li>
<li><b>Second shooter or assistant</b> — their day rate, separate from yours.</li>
<li><b>Equipment hire</b> — lighting, a second body, a lens you had to rent.</li>
<li><b>Prints, albums and retouching</b> — priced per unit or per image, so a change in quantity is
a visible change on the invoice rather than a negotiation.</li>
</ul>
<p>Separate lines are also easier to defend. A client who queries a 400 hire charge is not
simultaneously querying your day rate.</p>

<h2>A two-invoice wedding, in order</h2>
<p>Total 2,400, with a 400 booking fee on signing and the balance due 14 days after delivery.</p>
<ol>
<li><b>Invoice 0001</b> — booking fee, 400, due on receipt. It is not a deposit, so the invoice says
“booking fee, non-refundable, credited against the final balance”.</li>
<li><b>Receipt</b> for the 400, dated the day it arrived, referencing invoice 0001.</li>
<li><b>Invoice 0002</b> — 2,000, on delivery of the gallery, with the line “less booking fee of 400
received 3 March against invoice 0001”. That sentence is what stops the client thinking they have
been billed 2,400 twice.</li>
<li><b>Receipt</b> for the 2,000.</li>
</ol>
<p>If the couple cancels after signing, this chain is your argument: a non-refundable booking fee
against a date you held, and nothing else invoiced because nothing else was delivered. If you
cancel, the same chain tells you exactly what to refund. Either way, a credit note is the correct
way to unwind an invoice that has already gone out — never an edited copy. There is more on that
in <a href="blog-invoice-document-types.html">the documents in order</a>.</p>

<h2>What belongs on a photography invoice specifically</h2>
<ul>
<li>The <b>shoot date</b> and location, separate from the invoice date. Clients query invoices with
the job date on them far less often.</li>
<li>The <b>number of delivered images</b>, if that was what you promised. “Full gallery” is not a
deliverable; 320 edited images is.</li>
<li>A <b>licence summary</b>, as above.</li>
<li>The <b>job or shoot reference</b> they gave you, if any — the same string they will search for.</li>
</ul>

<p class="caveat">Usage rights, consumer cancellation periods and what counts as a valid tax
invoice all vary by country, and consumer bookings are often treated differently from commercial
ones. This is how the paperwork fits together, not legal advice — check your own jurisdiction
before relying on a booking fee being non-refundable.</p>'''),
 dict(
  slug='payment-terms-explained', cover='payment-terms-explained', topic='Money',
  date='2026-12-05', shown='5 Dec 2026', mins=6,
  title='Payment Terms That Get Paid: Net 7, Net 30 and Due on Receipt',
  seo_title='Net 30 Meaning and Payment Terms: What to Write on an Invoice',
  seo='What net 30, net 14 and due on receipt actually mean, which terms suit which client, why a stated due date beats a term, and how to handle a client whose process runs on 60 days.',
  kw=['payment terms', 'net 30 meaning', 'net 14 net 7', 'due on receipt', 'invoice payment terms examples', 'net 30 end of month'],
  lede='“Net 30” means 30 days from the invoice date — not from when they opened the email, and not the end of the month. That single ambiguity delays more invoices than any other line on the page.',
  excerpt='“Net 30” means 30 days from the invoice date — not from when they opened the email, and not the end of the month. That single ambiguity delays more invoices than any other.',
  alt='A calendar with one day marked, beside an invoice showing a due date',
  body='''
<p>Payment terms are the least interesting line on an invoice and the one that decides when the
money arrives. Most people copy whatever they saw on someone else’s invoice, which is how a
three-day job ends up financed for thirty days.</p>

<h2>What the terms actually mean</h2>
<table>
<caption>The common terms, and who they suit</caption>
<thead><tr><th scope="col">Term</th><th scope="col">Means</th><th scope="col">Fits</th></tr></thead>
<tbody>
<tr><td><b>Due on receipt</b></td><td>Now. Not after they get round to it</td><td>New clients, small jobs, one-offs</td></tr>
<tr><td><b>Net 7</b></td><td>7 days from the invoice date</td><td>Ongoing small work</td></tr>
<tr><td><b>Net 14</b></td><td>14 days from the invoice date</td><td>Most freelance work — the quiet sweet spot</td></tr>
<tr><td><b>Net 30</b></td><td>30 days from the invoice date</td><td>Larger companies with a monthly payment run</td></tr>
<tr><td><b>Net 30 EOM</b></td><td>30 days from the end of the invoice month</td><td>Nobody. It can quietly mean 55 days</td></tr>
<tr><td><b>2/10 net 30</b></td><td>2% off if paid in 10 days, otherwise 30</td><td>Clients with slow finance teams you want to nudge</td></tr>
</tbody>
</table>
<p>Everything is counted from the <b>invoice date</b>, which is why a date on the document matters
more than the term next to it.</p>

<h2>Write the date, not just the term</h2>
<p>“Net 30” asks the reader to find a date and do arithmetic. “Payment due 29 December 2026 (30
days from invoice date)” asks them to read. The second gets paid sooner, and it removes the
handful of days that vanish when someone opens the email on a Thursday and counts from there.</p>
<p>It also wins arguments. An invoice with a stated date and an unsent reminder is a much easier
conversation than one where both sides are counting differently from the same string.</p>

<h2>Pick terms you can survive, not terms that impress</h2>
<p>A 30-day term on a 3-day job is a 30-day interest-free loan, and you are the lender. The question
is not what sounds professional; it is how long you can wait without borrowing, and how much work
is in flight at once.</p>
<p>Two rules that behave well in practice: shorter than you think (7 or 14 days is not
unprofessional, it is common), and the same terms on every invoice to the same client so nobody has
to think about it.</p>

<h2>Deposits and milestones are terms too</h2>
<p>A deposit is a term that happens before the work, and it needs the same precision. State what
triggers each invoice rather than when: “50% on acceptance, 50% on delivery of the first draft” is
checkable, “50/50” is an argument waiting for a date.</p>
<p>How to write the deposit invoices themselves — and why the final one must credit the deposit
out loud — is in <a href="blog-invoice-document-types.html">the documents in order</a>.</p>

<h2>When their process overrides yours</h2>
<p>Larger clients will not change their payment run for you. Ask the question before you send the
first invoice — <i>when do you pay, and what do you need on the invoice to authorise it?</i> —
because the answers are usually a purchase order reference and a date, and both are much cheaper to
obtain now than four weeks from now.</p>
<p>If someone needs 60 days, that is a price decision, not a paperwork one: either the work is worth
the wait, or the rate should reflect it. Paying interest on your own overheads while a client sits
on an invoice is a real cost, even though it never appears as a line.</p>

<h2>Late fees: state them, don’t count on them</h2>
<p>You cannot add a late fee to an invoice whose terms never mentioned one. Put it in the terms
block before you invoice, not afterwards, and know what it is for: it is a lever in the
conversation, and it is rarely collected in full.</p>
<p>The thing that actually gets money moving is a reminder sequence with dates attached, which has
its own playbook in <a href="blog-chasing-late-payments.html">chasing a late payment without
burning the client</a>.</p>

<h2>The five things in the terms block</h2>
<ul>
<li><b>A due date</b>, spelled out, with the term beside it.</li>
<li><b>How to pay</b>, down to the reference to quote — an invoice paid into the wrong reference is
an afternoon of reconciliation for both sides.</li>
<li><b>What late costs</b>, if anything.</li>
<li><b>The currency</b>, especially if the client is abroad.</li>
<li><b>Who to contact, and how,</b> if something is wrong with the invoice. One line here prevents
the worst outcome: a query they could not route, so they paid nothing and said nothing.</li>
</ul>

<p class="caveat">Statutory interest, the treatment of consumer versus business customers, and
whether a given clause is enforceable all vary by country. This is how to write terms clearly, not
legal advice on what you can charge.</p>'''),
 dict(
  slug='invoice-document-types', cover='invoice-document-types', topic='Basics',
  date='2026-12-05', shown='5 Dec 2026', mins=10,
  title='Quote, Estimate, Proforma, Invoice, Receipt: The Documents in Order',
  seo_title='Quote vs Invoice vs Proforma vs Receipt: The Six Invoice Documents, In Order',
  seo='Six documents surround one payment: quote, estimate, proforma, invoice, receipt and credit note. What each one does, which of them asks for money, and the order that keeps the record clean.',
  kw=['quote vs invoice', 'proforma invoice', 'invoice vs receipt', 'credit note', 'estimate vs quote', 'types of invoice documents'],
  lede='Only one of the six documents around a payment actually asks for money. Confusing them is how a job ends with two invoices for the same work, or a tax return with a gap nobody can explain.',
  excerpt='Only one of the six documents around a payment actually asks for money — and only one fixes a mistake. The order that keeps the record clean.',
  alt='Three documents in order: a quote, an invoice and a paid receipt',
  body='''
<p>A payment attracts six kinds of paperwork: quote, estimate, proforma, invoice, receipt and
credit note. Each has one job, and the jobs are not interchangeable. Most invoicing problems are
not arithmetic — they are one document doing another document’s job.</p>

<h2>Which one does what</h2>

<table>
<caption>The six documents, in the order money moves</caption>
<thead><tr><th scope="col">Document</th><th scope="col">Its job</th><th scope="col">Issued</th><th scope="col">Creates a debt?</th></tr></thead>
<tbody>
<tr><td><b>Quote</b></td><td>Offers a fixed price for defined work</td><td>Before the work</td><td>No, until it is accepted</td></tr>
<tr><td><b>Estimate</b></td><td>Puts a rough figure on work</td><td>Before the work</td><td>No</td></tr>
<tr><td><b>Proforma</b></td><td>Shows what the invoice <i>will</i> say</td><td>Before payment</td><td>No</td></tr>
<tr><td><b>Invoice</b></td><td>Asks for the money</td><td>On or after delivery</td><td><b>Yes</b></td></tr>
<tr><td><b>Receipt</b></td><td>Confirms the money arrived</td><td>After payment</td><td>No — it settles one</td></tr>
<tr><td><b>Credit note</b></td><td>Reduces or cancels an invoice</td><td>When something was wrong</td><td>No — it reduces one</td></tr>
</tbody>
</table>

<p>Read that fourth column again, because it is the whole article: <b>only the invoice asks for
money</b>. Everything else either describes money, or confirms it.</p>

<h2>A quote and an estimate are not the same document</h2>
<p>A <b>quote</b> is an offer. You name a price for a scope, the client accepts, and you are held
to it — that is the point of getting one. An <b>estimate</b> is a guess with better manners: if
the job turns out to be twice the work, an estimate lets you say so and a quote does not.</p>
<p>Where this costs money is the client who receives an estimate and reads it as a quote. Two
habits prevent it: put the word on the document in the biggest type it can take, and write the
scope on it — “estimate, based on 12 hours, subject to survey”. If the number will not move,
send a quote and call it one. If it might, an estimate with the assumption stated is more honest
than a quote you will have to renegotiate.</p>
<p>Neither one is a contract by itself, and neither should be numbered in your invoice series.</p>

<h2>A proforma is a preview, not a bill</h2>
<p>The word means “as a matter of form”. A proforma invoice looks almost exactly like an invoice
and asks for nothing: it says <i>this is what the invoice will look like when I raise it</i>. Four
situations where that is genuinely useful:</p>
<ul>
<li><b>Customs.</b> Goods crossing a border often need a priced document before the commercial
invoice exists.</li>
<li><b>A new client’s purchase order.</b> Their finance team needs a figure and a reference
before they can open a PO or release a budget.</li>
<li><b>An international transfer.</b> Someone sending money to an account in another country
wants the exact amount and reference before they commit.</li>
<li><b>Prepayment.</b> You want paying up front but cannot invoice work you have not done.</li>
</ul>
<p>Two rules keep it from becoming a problem. Mark it <b>PROFORMA</b> where the word “invoice”
would otherwise sit, and number it in its own series — <code>P-0001</code>, not <code>0007</code>
— so your invoice sequence has no gaps when a proforma is never paid. And do not treat it as a
tax document: in most systems you cannot reclaim tax on a proforma, only on the final invoice,
so a client who files one and then receives the real thing has done the paperwork twice.</p>

<h2>The invoice is the only document that asks for money</h2>
<p>It needs to be unmistakable about six things: who is owed, who owes, what for, how much, by
when, and how to pay. A unique sequential number and an issue date make it a record rather than a
letter. If you are registered for tax, the tax rate and the tax amount belong on it too.</p>
<p>There is a longer checklist in <a href="blog-invoice-fields.html">the fields an invoice needs,
and the ones it does not</a>, and a separate argument for why <a href="blog-invoice-number.html">the
invoice number is a record, not a detail</a>. The short version: this is the document a court, an
accountant and a tax authority will all want, so it is the one worth getting right.</p>

<h2>A receipt answers the invoice</h2>
<p>A receipt is not the invoice with a smile on it. It records that a specific amount arrived, on
a specific date, by a specific method, against a specific invoice number. That last part matters:
an unallocated receipt is a payment floating without a home, which is how “I definitely paid
this” becomes a two-week thread.</p>
<p>Stamping <b>PAID</b> across the invoice is an annotation, not a receipt — the invoice’s job was
to ask, and it cannot also prove the answer. There is more on that distinction in
<a href="blog-invoice-vs-receipt.html">invoice vs receipt</a>.</p>

<h2>Credit notes are how you fix an invoice, never by editing it</h2>
<p>Once an invoice has gone to a client — and especially once it has been filed — it is part of
the record. Editing it in place produces two versions of one number, which is worse than the
mistake. The correction is a <b>credit note</b>: it references the original invoice number, states
the reason, shows the amount as a reduction, and carries the same tax treatment as the invoice it
corrects.</p>
<p>Then, if money is still due, you issue a fresh invoice. Never renumber, never delete, never
overwrite. A credit note is also the answer when work was cancelled after invoicing, when the
quantity turned out lower, or when you charged the wrong rate.</p>

<h2>Numbering six documents without creating a gap</h2>
<p>One sequence per document type, and never reuse a number. Invoices want a plain, sequential
series that a tax inspector can walk through without finding holes; everything else can carry a
prefix — <code>Q-</code>, <code>P-</code>, <code>CN-</code> — and be dated. The rule that saves
you an afternoon with an accountant is simply: no number is ever issued twice for two different
documents.</p>

<h2>A deposit, worked through in order</h2>
<p>Four thousand for the job, half up front. Here is the whole chain, and the order is not
optional:</p>
<ol>
<li><b>Quote</b> for 4,000, scope written down. Client accepts.</li>
<li><b>Proforma</b> only if their finance team needs one to raise a purchase order. If not, skip it.</li>
<li><b>Invoice 1</b> for the 2,000 deposit — or one invoice for the full 4,000 with staged payment
terms. Pick one of those approaches; do not do both.</li>
<li><b>Receipt</b> for the 2,000, dated the day it arrived, referencing invoice 1.</li>
<li><b>Invoice 2</b> for the remaining 2,000 on delivery, stating “balance after 2,000 deposit
received on 14 January against invoice 1”. That sentence is the difference between a clean file
and a client who thinks they have been billed twice.</li>
<li><b>Receipt</b> for the balance.</li>
<li>If the scope shrank along the way: <b>credit note</b> against invoice 2, then a new invoice for
the corrected amount. Not a corrected copy of invoice 2.</li>
</ol>

<h2>The mistakes that cost money</h2>
<table>
<caption>What each mix-up actually does</caption>
<thead><tr><th scope="col">What happened</th><th scope="col">What it costs</th></tr></thead>
<tbody>
<tr><td>An estimate was sent, a quote was understood</td><td>You absorb the overrun, or spend the last week of the job arguing about it</td></tr>
<tr><td>A proforma was numbered in the invoice series</td><td>A gap in the sequence that needs explaining later</td></tr>
<tr><td>A sent invoice was edited to fix a figure</td><td>Two versions of one number, and no way to tell which the client filed</td></tr>
<tr><td>A wrong invoice was deleted</td><td>A hole in a sequence that is supposed to have none</td></tr>
<tr><td>A receipt was issued for a deposit, and nothing for the balance</td><td>The job looks settled. It is not</td></tr>
<tr><td>The invoice was marked PAID instead of a receipt being issued</td><td>Proof that satisfies neither an accountant nor a payment dispute</td></tr>
</tbody>
</table>

<h2>What you can safely skip</h2>
<p>Not every job needs all six. A single afternoon’s work for a client who pays on the spot is
fine with an invoice and a receipt. Quotes earn their place when scope can drift. Proformas earn
theirs when a border or a purchase order is involved. Credit notes earn theirs the first time you
get something wrong, which will be eventually.</p>
<p>Skipping a document is fine. Issuing two documents for the same money is not.</p>

<p class="caveat">Names and requirements vary. Some countries have no such thing as a proforma
invoice, some require a credit note to carry its own tax breakdown, and what counts as a valid
tax invoice differs everywhere. This is the plain-English ordering, not legal or tax advice —
check your own authority for the formal version.</p>'''),
 dict(
  slug='online-invoice-maker', cover='invoice-in-minutes', topic='Basics',
  date='2026-12-04', shown='4 Dec 2026', mins=4,
  title='Free Invoice Generator: Create and Download Invoices in Minutes',
  seo_title='Online Invoice Maker: Create and Download an Invoice in Minutes',
  seo='An online invoice maker that takes about four minutes: fill the form, check the total, print to PDF, send. No account, no upload, no watermark.',
  kw=['online invoice maker', 'free invoice generator', 'create invoice online', 'download invoice PDF'],
  lede='Four minutes from blank form to downloaded PDF. Here is where each minute goes, and the two print settings that decide whether the web address ends up at the top of your client’s invoice.',
  excerpt='Four minutes from blank form to downloaded PDF — and the two print settings that decide whether the address bar ends up on your client’s copy.',
  alt='A form turning into a downloaded PDF while a clock runs',
  body='''
<p>Most of the time spent “making an invoice” is not invoicing. It is signing up, finding the
template, fighting a table that splits across pages, and hunting for where the download button
went. A good <b>online invoice maker</b> should remove all four. Here is the whole job, timed.</p>

<h2>The four minutes, roughly</h2>
<table>
<caption>Where the time actually goes</caption>
<thead><tr><th scope="col">Clock</th><th scope="col">What you are doing</th></tr></thead>
<tbody>
<tr><td>0:00–1:00</td><td>Names, number, dates</td></tr>
<tr><td>1:00–2:30</td><td>Line items, quantities, prices</td></tr>
<tr><td>2:30–3:30</td><td>Tax or discount, and how to pay</td></tr>
<tr><td>3:30–4:00</td><td>Print to PDF and check the file</td></tr>
</tbody>
</table>

<h2>Minute one — who, what number, when</h2>
<p>Your business details go in once, and a brand preset keeps them for every document after
this. Then the client’s legal entity name — the one that will pay — the number
(<code>INV-0042</code>), and the issue date. Add a due date if you intend to charge a late fee;
terms without a date are a wish.</p>

<h2>Minutes two and three — the items</h2>
<p>One line per thing supplied: description, quantity, unit price. The line amount and the
subtotal recalculate as you type, which is the single biggest reason to use an online invoice
maker rather than a document — the arithmetic cannot drift out of step with the items. Once a
line is agreed with the client, lock it: a locked row cannot be edited, moved or deleted by a
stray swipe.</p>

<h2>Minute four — totals and payment</h2>
<p>Tax with a label that matches what you actually charge, a percentage or fixed discount, and a
shipping line if there is one. Then how you want to be paid: bank details, or a payment link,
which prints as a button with the address underneath so it still works on paper.</p>

<h2>What “download” actually means</h2>
<p>There is no PDF server in this. <b>Download PDF</b> opens your browser’s print dialog and your
own machine writes the file. Two settings in that dialog are the difference between a clean page
and an embarrassing one:</p>
<ul>
<li><b>Margins: None.</b> With any margin preset, the browser has somewhere to put its own header
— the web address and the date — and it will.</li>
<li><b>Headers and footers: off.</b> Same reason. Untick it and the URL disappears from the top
of the page and the page number from the bottom.</li>
</ul>
<p>Everything else is already set: A4 or Letter, the right page size, the fonts embedded. More
detail in <a href="blog-print-to-pdf.html">what happens when you press Download PDF</a>.</p>

<h2>The ten-second check before you send</h2>
<ol>
<li>The PDF is <b>one page</b>. If a few rows spilled onto a second sheet, the Tight spacing
switch usually pulls them back.</li>
<li>There is <b>no address bar</b> across the top.</li>
<li>The <b>total</b> matches what you expect, including tax.</li>
<li>The <b>client name</b> is the entity that pays, spelled as it appears on their remittance.</li>
<li>The <b>due date</b> is a date, not a description of a date.</li>
</ol>

<h2>Name the file, keep the file</h2>
<p>Rename it <code>INV-0042-northline.pdf</code> before it goes into a folder — the number makes
it findable a year from now, when “invoice.pdf” is one of nine. Send it from your own mail client
with the number in the subject line, and keep the copy you exported.</p>
<p>The saved document in the app is not a backup: it is the same single copy, kept warm. Export
the list as JSON if losing it would hurt — see
<a href="blog-json-backup.html">your backup is a text file</a>.</p>

<h2>Why an online invoice maker that uploads is slower</h2>
<p>Every tool that keeps your documents on a server needs a round trip to save one, an account
to know whose it is, and a retention policy to decide when it dies. None of that makes the
invoice better; all of it adds steps between you and the download button. This one keeps the
document in the browser’s own storage, which is why the four minutes above contain no sign-up.</p>
<p>If you want the longer version of this argument, it is in
<a href="blog-where-data-lives.html">where your invoices actually live</a>, and the honest
limits are in <a href="blog-free-invoice-generator.html">the free invoice generator guide</a>.</p>
'''),

 dict(
  slug='best-free-invoice-generators', cover='best-free-invoice-generators', topic='Tools',
  date='2026-12-04', shown='4 Dec 2026', mins=7,
  title='7 Best Free Invoice Generators for Small Businesses',
  seo='Seven free invoice generators compared by the one thing that decides it: whether they need an account, where your data ends up, and what free really gives you.',
  kw=['free invoice generator', 'best free invoice generator', 'free invoicing software', 'small business invoicing'],
  lede='There is no single best free invoice generator — only the best one for the constraint you actually have. Here are seven, sorted by what they are good at.',
  excerpt='There is no single best free invoice generator — only the best one for your constraint. Seven options, each with the catch stated plainly.',
  alt='A ranked list with the first entry highlighted',
  body='''
<p>Every “best of” list is really a list of trade-offs with the trade-offs left out. So each free
invoice generator below says what it is for <b>and</b> what it costs you, and the comparison is by
constraint rather than by number. Details and free-tier limits change; check them before you commit a client list
to any of these. Everything here is as of December 2026.</p>

<h2>1. Invoice Ninja — if you want the source</h2>
<p>Open source, and the only entry you can run on your own server. Invoicing, recurring invoices,
quotes, and client portals are all there; the hosted version has a free tier with limits on
clients.</p>
<p><b>The catch:</b> it is a real system with a setup, not a page — the more so for a free invoice
generator you host yourself. Self-hosting means you own the
backups and the upgrades, and the hosted route is an account like any other.</p>

<h2>2. Wave — if you want bookkeeping too</h2>
<p>Free invoicing that sits on top of free small-business accounting: income, expenses, reports.
For a one-person business that wants the invoices and the books in one place, it is hard to
beat on price.</p>
<p><b>The catch:</b> it needs an account, and the free accounting is paid for elsewhere — through
payment processing and payroll, and it is aimed mainly at the US and Canada. Your invoices live
on their servers.</p>

<h2>3. Zoho Invoice — if you are already in Zoho</h2>
<p>A genuinely free invoicing product inside the Zoho suite, with recurring billing, estimates and
a client portal.</p>
<p><b>The catch:</b> a Zoho account, and the product is a doorway into a much larger suite. If
you already use Zoho for mail or CRM, this is the obvious pick; if not, you are opening an
account to use one app.</p>

<h2>4. Canva — if you want it to look designed</h2>
<p>The best-looking invoice templates anywhere, editable with no design skill. If your invoices
are as much brand as paperwork — a studio, a maker, a photographer — nothing else here comes
close on appearance.</p>
<p><b>The catch:</b> Canva has no invoice logic. No numbering, no arithmetic, no saved client
records. You are editing a picture of an invoice and doing the sums yourself, which is how
totals drift out of step with line items.</p>

<h2>5. PayPal — if the money already arrives there</h2>
<p>Create and send an invoice from the account you already take payments into. Free to send;
the cost appears when you are paid.</p>
<p><b>The catch:</b> an account, per-transaction fees, and your client sees PayPal’s branding
around your document. Fine if the payment rail is the point; odd if it is not.</p>

<h2>6. Square Invoices — if you take cards in person</h2>
<p>Free plan, and invoices tied to the card reader you already use at a market stall. Estimates,
reminders, and payment status in one place.</p>
<p><b>The catch:</b> an account, and the free plan only makes sense if you are inside Square’s
payment economics. Otherwise you are signing up for a card processor to write a PDF.</p>

<h2>7. Billfold — if you cannot create an account</h2>
<p>This one is ours, and it is last on purpose. Browser-only: no account, no upload, and it
works offline as an installed app. It prints to PDF through your own browser rather than a
server, exports every saved document as JSON, and is MIT licensed — so the claim that the app
makes no network request at all is one you can check in the source rather than take on
trust.</p>
<p><b>The catch:</b> no sync between devices, no automatic reminders, no payment processing, and
no recovery if you clear site data with no backup. It is a document maker, not a business
system.</p>

<h2>The free invoice generators, side by side</h2>
<table>
<caption>What each one asks for, and what it gives back</caption>
<thead><tr><th scope="col">Tool</th><th scope="col">Account</th><th scope="col">Your data</th><th scope="col">Pick it when</th></tr></thead>
<tbody>
<tr><td>Invoice Ninja</td><td>Hosted: yes</td><td>Their server, or yours</td><td>You want to self-host</td></tr>
<tr><td>Wave</td><td>Yes</td><td>Their server</td><td>You want books and invoices</td></tr>
<tr><td>Zoho Invoice</td><td>Yes</td><td>Their server</td><td>You already use Zoho</td></tr>
<tr><td>Canva</td><td>Yes</td><td>Their server</td><td>Looks matter most</td></tr>
<tr><td>PayPal</td><td>Yes</td><td>Their server</td><td>The client pays by PayPal</td></tr>
<tr><td>Square</td><td>Yes</td><td>Their server</td><td>You take cards with Square</td></tr>
<tr><td>Billfold</td><td>No</td><td>Your device only</td><td>You want no account at all</td></tr>
</tbody>
</table>

<h2>How to choose in one line</h2>
<ul>
<li><b>Need accounting:</b> Wave.</li>
<li><b>Need card payments and reminders:</b> Square or PayPal, depending on where the money
already lands.</li>
<li><b>Need it to look beautiful:</b> Canva, and double-check the arithmetic yourself.</li>
<li><b>Need control:</b> Invoice Ninja, self-hosted.</li>
<li><b>Need no account, no upload, and a PDF in ninety seconds:</b> Billfold.</li>
</ul>

<h2>What none of them should charge you for</h2>
<p>Whatever the tier, four things are not premium features: a <b>unique invoice number</b>, a
<b>total that adds up</b>, a <b>PDF without a watermark</b>, and <b>getting your own data back
out</b>. If a free invoice generator gates the download, watermarks the document, or holds your
export until you subscribe, that is the whole answer about what it is for.</p>
<p>Two of the seven are open source in some form, which is the only way to verify any of the
above without taking a vendor’s word for it. That is worth more than a feature table.</p>
'''),

 dict(
  slug='invoice-without-word', cover='professional-invoice-without-word', topic='Basics',
  date='2026-12-04', shown='4 Dec 2026', mins=6,
  title='How to Make a Professional Invoice Without Microsoft Word',
  seo_title='Create Invoice Online Without Microsoft Word — Billfold',
  seo='Word invoices break: totals recalculated by hand, tables that split across pages, fonts that vanish elsewhere. How to create invoice online instead.',
  kw=['create invoice online', 'invoice without Word', 'professional invoice', 'invoice template Word'],
  lede='Word is a word processor being asked to do arithmetic and layout it was never built for. The breakages are predictable, and they all show up on the client’s side.',
  excerpt='Word is a word processor being asked to do arithmetic and page layout. The breakages are predictable — and they all show up on the client’s side.',
  alt='The same invoice done badly and done well',
  body='''
<p>Reaching for Word makes sense: it is already open, it has a table tool, and there is a
template somewhere in the office folder. The problem is not taste. It is that a document editor
does not know what an invoice is — it cannot add up a column, remember a client, or keep two
documents from claiming the same number.</p>

<h2>The five ways a Word invoice breaks</h2>
<ol>
<li><b>You do the arithmetic.</b> Change a quantity and the subtotal, tax and total are now
three separate edits. One forgotten recalculation and the client is holding a document that does
not add up — which is the one thing an invoice must never do.</li>
<li><b>Tables split across pages.</b> Add a row and the table jumps, orphan rows land on page
two with no header, and the totals block separates from the items it totals.</li>
<li><b>Fonts disappear on other machines.</b> Your carefully chosen typeface becomes something
else the moment the file is opened on a computer that does not have it, and the layout shifts
with it.</li>
<li><b>“Save as PDF” adds margins.</b> Word exports the page <i>plus</i> its own page setup. The
page size may not match the client’s printer, and the header or footer you did not notice
arrives on their copy.</li>
<li><b>Two files, no identity.</b> The invoice lives as <code>invoice-final-v3.docx</code> on
your laptop. Nobody can tell which copy was sent, and there is no number tying it to the
payment.</li>
</ol>

<h2>What “professional” actually means</h2>
<p>It is rarely decoration. An invoice reads as professional when it is <i>boring and
complete</i>:</p>
<ul>
<li><b>Consistent numbering.</b> One series, no gaps, the same format every time.</li>
<li><b>Arithmetic that adds up</b> — and stays correct after the last edit.</li>
<li><b>One page</b>, with the items, totals and payment details all on it.</li>
<li><b>Legible type.</b> One family, two sizes, a clear hierarchy between labels and amounts.</li>
<li><b>Aligned numbers.</b> Right-aligned amounts in a column, because that is how they are
read.</li>
<li><b>Payment instructions that are instructions</b>, not a suggestion to get in touch.</li>
</ul>
<p>The details are in <a href="blog-invoice-fields.html">the fields an invoice needs</a>; none of
them are features of Word.</p>

<h2>The alternative: create invoice online</h2>
<p>The fix is not a better template. You do not need Word to create invoice online — you need a
form that already knows what an invoice is: where the maths is done for you, the page is a page,
and the number is a record.</p>
<ol>
<li><b>Open the editor.</b> No sign-up, no template gallery to browse. The form is the
template.</li>
<li><b>Fill the two parties.</b> Your business block, then the client’s legal entity name.</li>
<li><b>Number and date it.</b> A prefix and a zero-padded counter — <code>INV-0042</code> —
and the issue date. The app keeps invoices and receipts in separate series so they cannot
collide.</li>
<li><b>Add the items.</b> Description, quantity, unit price. The line amounts and subtotal are
computed, so an edit can never leave the total behind.</li>
<li><b>Totals and payment.</b> Tax with your own label, an optional discount or shipping line,
then bank details or a payment link.</li>
<li><b>Print to PDF.</b> Your browser writes the file. Keep <b>Margins: None</b> and untick
<b>Headers and footers</b>, and nothing but your document ends up on the page.</li>
</ol>
<p>That is about four minutes, and the output is a real A4 or Letter page — not a document that
reflows on someone else’s screen. If the numbers are the part that worries you, the walkthrough
in <a href="blog-online-invoice-maker.html">creating one in minutes</a> goes minute by minute.</p>

<h2>Three habits that make the difference</h2>
<ul>
<li><b>Lock what is agreed.</b> Once a line is settled with the client, freeze it, so a stray
swipe cannot change a figure they have already seen.</li>
<li><b>Send through your own mail</b>, with the invoice number in the subject line. A number in
a subject line survives a search six weeks later; “Quick invoice” does not.</li>
<li><b>Keep the file and the copy.</b> Name the PDF after the number, and export the saved
documents as JSON now and then — the autosave is the same single copy, kept warm, not a
backup.</li>
</ul>

<h2>When Word is still the right answer</h2>
<p>If you send two invoices a year to one client and the numbers never change, a template is
fine — there is no glory in switching tools to save nothing. But once you create invoice online
once and the arithmetic stays correct through the last edit, the template feels like work. The moment the totals move, the client list grows, or a document has to match what you
filed last quarter, a form beats a document — because the form remembers what the document
forgets.</p>
'''),

 dict(
  slug='free-invoice-generator', cover='free-invoice-generator', topic='Basics',
  date='2026-12-04', shown='4 Dec 2026', mins=6,
  title='How to Create an Invoice Online for Free',
  seo_title='Free Invoice Generator: How to Create an Invoice Online for Free',
  seo='A free invoice generator that runs in your browser: fill the form, print to PDF, send. No account, no upload, no watermark — and what to check before you send.',
  kw=['free invoice generator', 'create an invoice online', 'invoice template', 'invoice PDF', 'free invoicing'],
  lede='Six steps, about five minutes, and one thing to check first: whether the free invoice generator you picked will still let you download your invoice once it has you.',
  excerpt='Six steps, about five minutes — and one thing to check first: whether the free invoice generator you picked will still let you download it once it has you.',
  alt='A blank invoice form with no charge attached',
  body='''
<p>You need an invoice today. You do not want to create an account, verify an email, pick a plan
or discover at the last step that the PDF arrives with someone else’s logo across the bottom.
A good <b>free invoice generator</b> should be a form and a print button. Here is the whole job, and
then how to tell a real free invoice generator from a funnel.</p>

<h2>1. Open it — no sign-up</h2>
<p>Billfold opens straight into the editor. There is nothing to confirm and no email address to
give, because there is no account: the whole app is a page in your browser. Everything you type
is saved on your own device as you go — which is the part most free invoice generators get
wrong, because they save your client list on their server and let you look at it.</p>

<h2>2. Fill in the two names</h2>
<p>Yours under <b>From</b>, theirs under <b>Bill to</b>. Use the client’s legal entity name — the
one that pays — not the first name of the person who hired you. If this is a receipt rather than
an invoice, flip the type switch at the top: the same fields relabel themselves to
<i>Received from</i>, <i>Paid on</i> and <i>Total paid</i>.</p>

<h2>3. Give it a number and a date</h2>
<p><code>INV-0042</code> is fine: a prefix and a zero-padded counter. The padding is not
decoration — it sorts correctly as text. Set the issue date, and if you want to charge a late
fee, a due date too. Billfold keeps one series for invoices and another for receipts, so they
cannot collide. More on that in
<a href="blog-invoice-number.html">why the number is a record</a>.</p>

<h2>4. Add the line items</h2>
<p>Description, quantity, unit price. “Brand identity refresh — 1 — 1,800.00” is a line item;
“services” is a conversation you will have twice. Add, delete, reorder — and once a line is
agreed with the client, lock it so a stray swipe cannot change it. Totals, tax, discount and
shipping recalculate as you type.</p>

<h2>5. Say how you want to be paid</h2>
<p>Bank details, or a payment link. Billfold prints link labels as buttons and writes the
address underneath, so the link still works when the invoice is printed on paper. Only
<code>http(s)</code>, <code>mailto</code> and <code>tel</code> survive, so a mistyped URL is
flagged on the field instead of becoming a dead button.</p>

<h2>6. Print to PDF and send it</h2>
<p>Press <b>Download PDF</b>. That opens your browser’s print dialog — the PDF is produced on
your device, not on a server. Two settings matter: keep <b>Margins: None</b> and untick
<b>Headers and footers</b>. That is what keeps the web address and the date off the page. The
first print shows this once, then stops mentioning it.</p>

<h2>What a free invoice generator should give you</h2>
<p>Free is a business model, and the model is usually the product. Five tests, in the order they
cost you time:</p>
<ul>
<li><b>No account.</b> If an email address is the entry fee, the invoice sits behind a login you
do not control.</li>
<li><b>No watermark.</b> A logo you cannot remove is a screenshot of the tool on your client’s
document.</li>
<li><b>No paywall on the download.</b> The classic funnel: build the invoice free, pay to export
it. Watch for “preview” buttons that never produce a file.</li>
<li><b>Nothing uploaded.</b> Try it with the network off. If saving stops working, the save was
happening on their server.</li>
<li><b>An export you can read.</b> A JSON or CSV file, not a proprietary archive that needs their
viewer.</li>
</ul>
<p>The free invoice generator on this site passes all five, which is the point of it being
<a href="https://github.com/IamChivic/billfold-ig">open source under the MIT licence</a>: you can
check the claim instead of trusting it. The app makes no network request at all after it
loads.</p>

<h2>What you cannot expect for free</h2>
<p>The honest edge of a browser-only tool: there is <b>no sync</b> between devices (export JSON,
import it elsewhere), <b>no payment processing</b> (it prints a link, it never touches a card),
<b>no automatic reminders</b>, and <b>no recovery</b> if you clear site data without a backup.
If you need those, you need an account somewhere — and now you know what that account costs.</p>

<h2>Before you press send</h2>
<ol>
<li>The number is one you have not used before.</li>
<li>The dates make sense: issued today, due in terms you actually stated.</li>
<li>The total adds up, including any tax line.</li>
<li>The payment details are on the document, not “as discussed”.</li>
<li>The client’s name is the entity that pays.</li>
<li>The PDF opens, one page, no address bar across the top.</li>
</ol>
<p>Then send it from your own mail client, with the number in the subject line. The document is
yours; nothing about this step needs a middleman.</p>
'''),

 dict(
  slug='invoice-vs-receipt', cover='invoice-vs-receipt', topic='Basics',
  date='2026-12-04', shown='4 Dec 2026', mins=5,
  title='Invoice vs Receipt: What’s the Difference?',
  seo='Invoice vs receipt: an invoice asks for money, a receipt proves it arrived. When to issue each, what happens if you send the wrong one, and why deposits need both.',
  kw=['invoice vs receipt', 'difference between invoice and receipt', 'paid invoice', 'receipt template', 'proof of payment'],
  lede='One is a request, the other is an acknowledgement. Confusing them is the most common paperwork mistake in small business — and the easiest to fix.',
  excerpt='One is a request, the other is an acknowledgement. Confusing them is the most common paperwork mistake in small business — and the easiest to fix.',
  alt='An invoice requesting payment and a receipt proving payment',
  body='''
<p>They look almost identical, which is why they get mixed up. The invoice vs receipt
distinction is not the layout — it is <b>time</b>: an invoice comes before the money, a receipt
comes after it.</p>

<h2>Invoice vs receipt in one line</h2>
<ul>
<li><b>Invoice</b> — “here is what you owe, and how to pay it.” Issued by the seller, before
payment.</li>
<li><b>Receipt</b> — “here is your money, received, on this date.” Issued by the seller, after
payment.</li>
</ul>

<table>
<caption>Invoice and receipt, side by side</caption>
<thead><tr><th scope="col"></th><th scope="col">Invoice</th><th scope="col">Receipt</th></tr></thead>
<tbody>
<tr><td><b>Purpose</b></td><td>Request payment</td><td>Acknowledge payment</td></tr>
<tr><td><b>Timing</b></td><td>Before the money arrives</td><td>When it arrives</td></tr>
<tr><td><b>Key dates</b></td><td>Issue date, due date</td><td>Date paid</td></tr>
<tr><td><b>Amount</b></td><td>Total due</td><td>Total paid, and by what method</td></tr>
<tr><td><b>Status word</b></td><td>Sent, overdue, part-paid</td><td>Paid in full</td></tr>
<tr><td><b>If it is wrong</b></td><td>Credit note, then a new invoice</td><td>Void and reissue</td></tr>
</tbody>
</table>

<h2>“Paid invoice” is not a receipt</h2>
<p>Stamping an invoice <i>PAID</i> is a useful annotation and nothing more. The invoice’s job was
to ask; it cannot also prove the answer. A receipt is a separate document with its own number,
its own date and a payment method on it.</p>
<p>If a client or an accountant asks for proof of payment, send the receipt. If they ask what was
owed, send the invoice. Sending one when they want the other is how a simple query becomes a
three-week email thread.</p>

<h2>Deposits are where people get caught</h2>
<p>Take a 50% deposit on a 4,000 job and you now owe two documents, not one:</p>
<ol>
<li>A <b>receipt</b> for the 2,000 that arrived, dated the day it arrived, referencing the
invoice you issued for the whole job.</li>
<li>An <b>invoice</b> for the remaining 2,000 when the work is delivered — not a copy of the
original with a tick on it, because the original asked for 4,000 and half of that has been
answered.</li>
</ol>
<p>If you only ever send one document, send the invoice for the balance and note the deposit
against it. What you must not do is treat the deposit receipt as settled, because “we have a
receipt for 2,000” is also true of a job that was quoted at 2,000.</p>

<h2>What each one actually needs</h2>
<h3>On an invoice</h3>
<p>Your details, the client’s legal name, a unique number, issue date, what was supplied with
quantities and prices, the total including tax, and how to pay. The full list is in
<a href="blog-invoice-fields.html">the fields an invoice needs</a>.</p>
<h3>On a receipt</h3>
<p>The same identifying details, plus three things an invoice does not have: <b>the date the
money arrived</b>, <b>the method</b> (cash, card, transfer), and <b>the reference</b> tying it
back to the invoice it settles. A receipt without a reference is a screenshot of a payment, not
a document.</p>

<h2>Same fields, different labels</h2>
<p>Because the two differ mostly in wording, Billfold builds them from one form. Flip the switch
at the top and the same page becomes a receipt: <i>Bill to</i> turns into <i>Received from</i>,
<i>Due</i> into <i>Paid on</i>, <i>Status</i> (Sent / Paid) into <i>Method</i> (cash, card, bank
transfer), and <i>Total due</i> into <i>Total paid</i>. Each type keeps its own number series, so
<code>INV-0042</code> and <code>REC-0019</code> cannot collide, and a saved receipt reopens as a
receipt.</p>

<h2>The tax question, briefly</h2>
<p>In some places tax is due when you invoice; in others, when you are paid — which means the
invoice and the receipt can fall in different tax periods, and the pair is not interchangeable
for reporting. That is the one part of this page that depends entirely on where you are. Ask
whoever does your books; it is a two-minute question with a real answer.</p>

<h2>The rule that survives contact with clients</h2>
<p>If you remember one line from this page, make it the invoice vs receipt rule: invoice
before the money, receipt after it, both numbered, both referenced to each other. Keep
a copy of each on the device that made them. Everything else — the logo, the colour, the
template — is decoration.</p>
'''),

 dict(
  slug='invoice-number', cover='invoice-number', topic='Records',
  date='2026-12-04', shown='4 Dec 2026', mins=4,
  title='Your invoice number is a record, not a detail',
  seo='Why invoice numbering matters: what the number is for, how to pick a scheme, why you never renumber a sent invoice, and what Billfold does about it.',
  lede='A number is the only thing on the page that has to be unique forever. Get it wrong once and you have two documents claiming the same identity.',
  excerpt='A number is the one field on the page that has to be unique forever. Two invoices claiming the same identity is worse than no number at all.',
  alt='Three invoice documents in sequence',
  body='''
<p>Every other field on an invoice can be corrected. You can reissue a document with a fixed
address, a better description, a total that adds up. The number is different: once it has been
sent, it is the identity of a record that both sides now hold.</p>

<h2>What the number is actually for</h2>
<p>It does three jobs, and only the first is obvious.</p>
<ul>
<li><b>It matches a payment to a document.</b> When the money arrives six weeks later with
"ref: 0042" in the reference field, the number is the only reliable join.</li>
<li><b>It shows the sequence is intact.</b> A gap in a numbering series is the first thing an
accountant asks about. It is usually an accident, but it has to be explained either way.</li>
<li><b>It is how you refer to the work later.</b> "As discussed on invoice 0042" is a
sentence that needs no further context.</li>
</ul>

<h2>Pick a scheme and stay on it</h2>
<p>Prefix plus a zero-padded counter is enough: <code>INV-0042</code>, <code>REC-0019</code>.
The zero padding is not decorative — it sorts correctly as text, so a folder listing is also a
chronological listing.</p>
<p>If you invoice the same client repeatedly, resist the urge to number by client
(<code>ACME-7</code>). You will end up with three parallel series and no single answer to "how
many invoices did I send last year".</p>

<h2>Never renumber a sent invoice</h2>
<p>If a document is wrong, the fix is a credit note that cancels it plus a new invoice with the
next number. Deleting and reissuing under the same number leaves you with two different
documents bearing one identity, and the client's copy is now a forgery of your own record.</p>
<p>Most jurisdictions want a unique, sequential series with no gaps; some impose more. This page
is not tax advice — check what your own rules require, then keep the sequence boring.</p>

<h2>What Billfold does, and does not do</h2>
<p>It keeps one series per document type, so receipts and invoices cannot collide, and it
autosaves the number with the rest of the document. After you print, it offers the next number
as a suggestion with an <b>Undo</b> — a suggestion, not a silent change, because a tool that
quietly increments your records when a print dialog is cancelled is a tool that creates gaps for
you.</p>
<p>It does not stop you typing the same number twice. No offline tool can, because there is no
central register to check against. Your saved list is the register: glance at it before you send.</p>
'''),

 dict(
  slug='print-to-pdf', cover='print-to-pdf', topic='Internals',
  date='2026-11-27', shown='27 Nov 2026', mins=5,
  title='What actually happens when you press Download PDF',
  seo='How Billfold makes a PDF: no library, no server, just the browser print dialog. Why margins must be None, why a URL appears on some printouts, and what happens to your links.',
  lede='There is no PDF library in Billfold, and no server. The button calls the same dialog you would get from Ctrl-P, and your browser writes the file.',
  excerpt='No library, no server: the button calls the browser print dialog and your machine writes the file. Which explains the URL that sometimes appears.',
  alt='A document printing to PDF',
  body='''
<p>Download PDF does two things. It sets the page size, and it calls <code>print()</code>. That
is the whole mechanism. Everything after that point belongs to your browser, not to Billfold.</p>

<h2>Why that is a feature</h2>
<p>A PDF is a file on your disk. If the app generated it on a server, the document would have
to be uploaded first — which is the exact thing this tool exists to avoid. Using the browser's
own print path means the data never crosses a network boundary, including during export.</p>
<p>It also means the PDF is as good as your browser's print engine, which is the same engine
that prints bank statements. Fonts are embedded, text stays selectable, and links survive as
real annotations.</p>

<h2>The URL and date that sometimes appear</h2>
<p>Every browser print dialog can add its own header and footer: the page address, the date, the
page number. That is browser chrome, not part of the document, and no CSS can remove it — the
only lever the page has is the margin.</p>
<p>With margins set to zero, there is no space for the browser to put its header or footer, so
they do not print. That is why the app sets <code>@page { margin: 0 }</code> and why the first
time you press print it tells you to keep <b>Margins: None</b> and untick <b>Headers and
footers</b>. If you switch to a margin preset, the address comes back.</p>

<h2>Why the preview is a real page</h2>
<p>The document element is an actual 794×1123 pixel box (A4) or 816×1056 (US Letter), scaled
down with a transform to fit your screen. It is not a separate layout that approximates the
print output — it is the same element, the same CSS, the same measurement. What you see really
is what prints.</p>

<h2>What breaks, honestly</h2>
<ul>
<li><b>Safari sometimes drops backgrounds</b> unless "Print backgrounds" is on. The totals bar
is a filled block, so it goes grey instead of green.</li>
<li><b>Very long documents</b> can leave a short second page. The app offers a <b>Tight
spacing</b> switch rather than guessing, because a wrong automatic decision would silently
change the spacing of a real invoice.</li>
<li><b>Links are annotations</b>, so they work on screen and are invisible on paper. That is
why a printed invoice prints the address under each payment link.</li>
</ul>
'''),

 dict(
  slug='invoice-fields', cover='invoice-fields', topic='Basics',
  date='2026-11-20', shown='20 Nov 2026', mins=4,
  title='The fields an invoice needs, and the ones it does not',
  seo='A plain checklist for small invoices: what must be on the page for the client and the tax office, and which additions make a document worse rather than better.',
  lede='Most invoice problems are not cosmetic. They are a missing date, an unclear total, or three lines of terms nobody read.',
  excerpt='Most invoice problems are not cosmetic: a missing date, an unclear total, terms nobody read. A short checklist, and the fields you can drop.',
  alt='A grid of invoice fields with one removed',
  body='''
<p>An invoice is a request for money with enough context to be acted on. That is a lower bar
than most templates suggest, and a higher one than most first drafts clear.</p>

<h2>The non-negotiables</h2>
<ul>
<li><b>Who is asking.</b> Your business name, and an address that matches your records.</li>
<li><b>Who is being asked.</b> The client's legal name — the entity that will pay — not the
first name of the person who hired you.</li>
<li><b>A unique number.</b> See <a href="blog-invoice-number.html">the post on numbering</a>.</li>
<li><b>An issue date.</b> Without it, the payment terms have no anchor.</li>
<li><b>What was supplied.</b> Description, quantity, unit price, line amount. "Design work —
$1,800" is a line item; "services" is a conversation.</li>
<li><b>The total.</b> Subtotal, any tax, and the amount actually due, all adding up.</li>
<li><b>How to pay.</b> Bank details or a payment link, printed on the document rather than
"as discussed".</li>
</ul>

<h2>Worth adding when they apply</h2>
<p>A due date or payment terms (both, if you want to charge late fees), a purchase order
reference if the client needs one to pay you, your tax identifier if you have one, and a note
about what the total includes.</p>

<h2>What quietly makes a document worse</h2>
<ul>
<li><b>A logo you do not need.</b> It never got anyone paid. If you have no logo file, an empty
space is more professional than a placeholder monogram.</li>
<li><b>A watermark on a final invoice.</b> Watermarks belong on drafts and proofs. Under a
number column they read as a photocopy of something you did not want seen.</li>
<li><b>Terms you copied from a template.</b> "Late payment attracts 1.5% monthly" is only
enforceable if it was on the document the client agreed to. Copying it badly is worse than
omitting it.</li>
<li><b>Three colours and two typefaces.</b> Every element you add is one more thing the client
reads before they find the total.</li>
</ul>

<h2>Turn the rest off</h2>
<p>Billfold treats each block as a switch: tax, discount, shipping, due date, signature, notes,
payment details, logo, watermark, payment links. Start with everything you actually need, then
turn off the rest. A short invoice with a clear total looks like a business that knows what it
is doing — because it is one.</p>
'''),

 dict(
  slug='offline-invoicing', cover='offline-invoicing', topic='Offline',
  date='2026-11-13', shown='13 Nov 2026', mins=4,
  title='Invoicing from a phone with no signal',
  seo='How to make an invoice offline: install Billfold to the home screen, work with no connection, print to PDF locally. And the limits you should know before you rely on it.',
  lede='Site visits, market stalls, studios in basements. The moment you want to write an invoice is usually the moment the network is worst.',
  excerpt='The moment you want to write an invoice is usually the moment the network is worst. What works with no signal, and what does not.',
  alt='A phone working with no connection',
  body='''
<p>A web app that needs a connection is a web app with a landlord. Billfold is built the other
way: the files live on your device after the first visit, and the document lives there anyway.</p>

<h2>Making it work before you lose signal</h2>
<ol>
<li>Open the site once on a connection.</li>
<li>Install it: <b>⋮ → Install app</b> on Android, or Share → <i>Add to Home Screen</i> on
iOS. iOS has no install prompt — the button explains the manual route rather than doing
nothing.</li>
<li>Wait for the pill in the ⋮ menu to read <b>Offline ready</b>. That means the service worker
has cached the whole app.</li>
</ol>
<p>Now it opens from the home screen with no address bar and no network.</p>

<h2>What works offline</h2>
<ul>
<li>Everything in the editor: line items, tax, discounts, templates, logo, watermark, signature.</li>
<li>Autosave and saved documents, which are written to the device, not posted anywhere.</li>
<li>Printing to PDF, because the PDF is produced by your browser's print dialog.</li>
<li>The writing pages you have already opened — this post included, if you read it once.</li>
</ul>

<h2>What does not</h2>
<ul>
<li><b>Sync.</b> There is no server, so two devices do not talk. Export JSON on one, import it on
the other.</li>
<li><b>Recovery.</b> Clearing site data without a backup deletes the documents, and nothing
else holds a copy.</li>
<li><b>The contact form.</b> It posts to a form service and needs a connection. The app itself
has no network code at all.</li>
</ul>

<p>Before a long trip: take a JSON backup, and open the app once while you still have signal.
That is the whole ritual.</p>
'''),

 dict(
  slug='chasing-late-payments', cover='chasing-late-payments', topic='Money',
  date='2026-11-06', shown='6 Nov 2026', mins=5,
  title='Chasing a late payment without burning the client',
  seo='A short, calm sequence for chasing an overdue invoice: what to send on day one, when to call, what a formal notice should say, and how to make the document easy to pay.',
  lede='Almost every late invoice is a filing problem, not a cash-flow conspiracy. The chase works better when the document is easy to find and the ask is specific.',
  excerpt='Almost every late invoice is a filing problem, not a conspiracy. A calm sequence, and how to make the document easy to pay once it is found.',
  alt='A calendar with one overdue day and a clock',
  body='''
<p>Before anything else, check the document. A surprising share of "late" invoices were never
received, went to a personal address, or reference a purchase order nobody quoted.</p>

<h2>Day one after the due date</h2>
<p>One short email, no apology for chasing. Restate the number, the amount and the due date, and
attach the invoice as a PDF rather than pointing at a portal the client has to log into. Reply
to the thread that contains the work if there is one.</p>

<h2>Day seven</h2>
<p>Call. Account queries resolve faster in a two-minute conversation than in four emails. Ask
which system it is sitting in and who approves it. You are looking for a date, not an apology.</p>

<h2>Day fourteen</h2>
<p>A formal notice: still polite, entirely specific. What is owed, for what, by when, and what
happens if it is not paid. If your invoice stated a late fee before the work started, this is
where you mention it — not as a threat, as a reminder of the terms already agreed.</p>

<h2>Make the document easy to pay</h2>
<ul>
<li><b>Put the number in the subject line.</b> "Invoice INV-0042 — overdue" survives a search;
"Quick question" does not.</li>
<li><b>Print a payment link on the PDF</b>, next to the bank details, with the address written
underneath. A link that only works when clicked is useless once someone prints it.</li>
<li><b>Repeat the reference</b> in your email body, so the client can copy one string into their
bank's reference field.</li>
</ul>

<h2>Keep the record</h2>
<p>Every chase, and every promise of a date, belongs next to the invoice. The document is the
index; the story lives in your messages. When a client asks why you are escalating, the answer
is the sequence of dates you can produce without effort.</p>
'''),

 dict(
  slug='where-data-lives', cover='where-data-lives', topic='Privacy',
  date='2026-10-30', shown='30 Oct 2026', mins=4,
  title='Where your invoices actually live',
  seo='A concrete tour of Billfold storage: five localStorage keys, one browser profile, no server. What survives a reload, what does not survive clearing site data, and how to move a document between devices.',
  lede='"It stays on your device" is easy to say. Here is the exact list of what is written, where, and what deletes it.',
  excerpt='"It stays on your device" is easy to say. Here is the exact list of what is written, where, and what deletes it.',
  alt='Stacked storage layers on a device',
  body='''
<p>Billfold has no backend, so there is no database to describe. There are five keys in your
browser's <code>localStorage</code>, and that is the whole store.</p>

<table>
<caption>Everything Billfold writes</caption>
<thead><tr><th scope="col">Key</th><th scope="col">Contents</th></tr></thead>
<tbody>
<tr><td><code>billfold.current</code></td><td>The document you are editing, autosaved as you type.</td></tr>
<tr><td><code>billfold.docs</code></td><td>Documents you saved or duplicated.</td></tr>
<tr><td><code>billfold.brand</code></td><td>Your brand preset: business details, template, colour, font, labels.</td></tr>
<tr><td><code>billfold.tip</code></td><td>One flag: the print-dialog tip has been shown.</td></tr>
<tr><td><code>billfold.install</code></td><td>One flag: the install banner was dismissed.</td></tr>
</tbody>
</table>

<h2>What that means in practice</h2>
<ul>
<li><b>It is per browser profile.</b> A different browser, or a different profile, is a
different store. Private windows are separate and disappear when you close them — do not
invoice from one.</li>
<li><b>Clearing site data deletes it.</b> Same for <b>Clear all data</b> in the app, which also
resets the form and the two flags.</li>
<li><b>Anything with access to your profile can read it.</b> That includes a backup of the
profile and anyone using the device unlocked. Treat a shared machine accordingly.</li>
<li><b>It is not encrypted.</b> Encryption with a key we also store would be theatre. If a
document needs to be secret at rest, this is not the tool for it.</li>
</ul>

<h2>Moving a document between devices</h2>
<p>Export a JSON file from <i>Saved on this device</i> — either the whole list or one card —
and import it on the other device. Import merges by document id, so importing the same file
twice updates in place instead of making duplicates.</p>

<h2>Why not the cloud</h2>
<p>A server means a copy, a retention policy and a breach surface, for a document that is one
page long. The absence of that server is a design decision, not a missing feature — and it is
why there is no account to cancel.</p>
'''),

 dict(
  slug='logo-and-watermark', cover='logo-and-watermark', topic='Design',
  date='2026-10-23', shown='23 Oct 2026', mins=3,
  title='A logo, a watermark, and when to use neither',
  seo='Practical rules for invoice branding: logo size and placement, watermark opacity that does not fight the numbers, and why a blank header beats a placeholder mark.',
  lede='Both are additions, in a document whose job is to be read once and paid. Use them when they help, and leave the space empty when they do not.',
  excerpt='Both are additions, in a document whose job is to be read once and paid. Use them when they help, and leave the space empty when they do not.',
  alt='A logo shape overlapping a transparent watermark shape',
  body='''
<h2>The logo</h2>
<p>Aim for a mark roughly twice the height of the body text — around 48 to 72 pixels on an A4
page. Bigger reads as a flyer; smaller becomes a smudge nobody can identify.</p>
<ul>
<li><b>Use a transparent PNG or an SVG.</b> A white box around a logo looks like a screenshot.</li>
<li><b>Keep it out of the text column.</b> Header only. A logo behind the numbers makes both
harder to read.</li>
<li><b>If you do not have one, leave the space blank.</b> Billfold's logo slot stays empty until
you upload a file — no placeholder monogram, because a made-up mark on a client document is
worse than no mark.</li>
</ul>

<h2>The watermark</h2>
<p>A watermark is a status signal: this document is not final. Draft, sample, unpaid, proof. Two
rules keep it from becoming a defect.</p>
<ul>
<li><b>Opacity in the 8–15% range.</b> If the totals bar is still a solid block and the numbers
are easy to read, it is subtle enough.</li>
<li><b>Behind everything.</b> Billfold draws it on its own layer under the content, greyscaled,
so it cannot sit on top of a figure and change what a number looks like.</li>
</ul>
<p>On a final invoice, turn it off. A document that says <i>PAID</i> across the middle, printed
before the money arrived, is a document that will be screenshotted at the worst possible moment.</p>

<h2>What the switches are for</h2>
<p>Every block in Billfold is a switch, including the logo and the watermark. The best-looking
invoice is usually the shortest one that still answers every question the client has.</p>
'''),

 dict(
  slug='json-backup', cover='json-backup', topic='Data',
  date='2026-10-16', shown='16 Oct 2026', mins=3,
  title='Your backup is a text file you can read',
  seo='What a Billfold JSON export contains, how to check one is real before you need it, how import merges documents by id, and why an open format outlives the app.',
  lede='No proprietary archive, no "download our viewer". A backup you cannot read in a text editor is not a backup you control.',
  excerpt='No proprietary archive, no viewer to install. A backup you cannot read in a text editor is not a backup you control.',
  alt='Curly braces around a readable text backup',
  body='''
<p>Export all as JSON writes one file containing every saved document, and the brand preset.
Open it in any text editor and you will find the same values the app is holding: numbers,
line items as <code>[description, qty, unit price, locked]</code>, your business details.</p>

<h2>Why plain JSON</h2>
<p>Because it survives the app. A JSON file can be read by a spreadsheet, a script, or a
successor tool that has never heard of Billfold. An encrypted proprietary archive from a vendor
that stops answering emails is a paperweight.</p>

<h2>Check a backup before you need it</h2>
<p>Untested backups have a habit of being zero bytes. Once, when you save one:</p>
<ul>
<li>Open it and search for your invoice number. If it is there, the document is in the file.</li>
<li>Import it back into the same device. Import merges by document id, so a re-import updates in
place rather than creating a second copy — a safe way to prove the round trip works.</li>
</ul>

<h2>A rhythm that survives</h2>
<p>One file per quarter, named with the date, kept somewhere that is not the same device. The
app's autosave is not a backup — it is the same single copy, kept warm.</p>

<h2>The honest edge</h2>
<p>Images inside a document — a logo, a watermark, a drawn signature — are stored as base64
inside the JSON. A large phone photo can bloat a backup and, in the app, exhaust the storage
quota. Resize before uploading and the file stays small enough to email.</p>
'''),

 dict(
  slug='free-tools-cost', cover='free-tools-cost', topic='Privacy',
  date='2026-10-09', shown='9 Oct 2026', mins=4,
  title='If the tool is free, who reads your invoices?',
  seo='How to tell whether a free invoicing tool is really free: four questions about accounts, network calls, export, and whether the source can be read.',
  lede='Free software is paid for somehow. The useful question is not "how much does it cost" but "what is the price, and who pays it".',
  excerpt='Free software is paid for somehow. The useful question is not what it costs but what the price is, and who pays it.',
  alt='A price tag and an eye crossed out',
  body='''
<p>There are three common ways an invoicing tool makes money without charging you. It sells
attention, it sells a later upgrade, or it sells what it can learn. All three put your client
list somewhere you do not control.</p>

<h2>Four questions to ask any free invoice tool</h2>
<ol>
<li><b>Does it need an account?</b> An email address is the unit of tracking. If you cannot
write an invoice without one, your documents live behind a login.</li>
<li><b>Does saving require a network call?</b> Watch the network tab, or just try it with the
connection off. If nothing saves, the save is happening on their server.</li>
<li><b>Can you get everything out</b> — every document, in a format that is not their archive
— without asking permission?</li>
<li><b>Can you read the source?</b> A licence that forbids reading the code is a promise you
cannot check.</li>
</ol>

<h2>Billfold's answers, plainly</h2>
<ul>
<li>No account, anywhere in the app.</li>
<li>No network code at all: the app never makes a request after it loads. The only exception on
this site is the <a href="contact.html">contact form</a>, which you have to press.</li>
<li>Everything exports as JSON, and the whole app is static files you can copy.</li>
<li>The code is <a href="%s">MIT licensed</a> and readable.</li>
</ul>

<h2>Doing the test rather than reading it</h2>
<p>The four questions above are the ones worth asking, and they are worth asking with a tool open
in front of you. There is a worked version of the same argument — a fake client, an export, a look
at the corners of the PDF, and a run with the connection off — in
<a href="blog-no-signup-no-watermark-invoice.html">the five-point check for a free invoice
generator</a>.</p>

<h2>The cost that does exist</h2>
<p>Hosting, a domain, and the hours that go into it. Billfold covers those with static files on
free hosting and no server to run, and it is a small tool on purpose. If it ever grows a paid
feature, the honest version of that sentence is: the free parts stay free, and the app still
works with the network off.</p>
''' % LIC),
]

ORDER = POSTS  # newest first
BY_SLUG = {p['slug']: i for i, p in enumerate(POSTS)}

def ld_post(p, i):
    newer = POSTS[i - 1] if i > 0 else None
    older = POSTS[i + 1] if i + 1 < len(POSTS) else None
    d = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting",
         "@id": f"{BASE}/blog-{p['slug']}.html#post",
         "headline": p['title'],
         "description": p['seo'],
         "url": f"{BASE}/blog-{p['slug']}.html",
         "mainEntityOfPage": {"@type": "WebPage", "@id": f"{BASE}/blog-{p['slug']}.html"},
         "datePublished": p['date'] + "T09:00:00+00:00",
         "dateModified": p['date'] + "T09:00:00+00:00",
         "inLanguage": "en",
         "articleSection": p['topic'],
         "author": {"@type": "Organization", "name": "Billfold", "url": BASE + "/"},
         "publisher": {"@type": "Organization", "name": "Billfold", "url": BASE + "/",
                       "logo": {"@type": "ImageObject", "url": BASE + "/icons/icon-512.png"}},
         "image": {"@type": "ImageObject", "url": f"{BASE}/img/blog/{p['cover']}.png",
                   "width": 1280, "height": 720},
         "isPartOf": {"@type": "Blog", "name": "Billfold — Writing", "url": BASE + "/blog.html"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Billfold", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Writing", "item": BASE + "/blog.html"},
            {"@type": "ListItem", "position": 3, "name": p['title'],
             "item": f"{BASE}/blog-{p['slug']}.html"}]}]}
    if p.get('kw'):
        d["@graph"][0]["keywords"] = ", ".join(p['kw'])
    return json.dumps(d, indent=1)

# Icons are 24-unit paths drawn here, not taken from a stock set. The collection that
# prompted this had Facebook, Instagram, Twitter, Pinterest, WhatsApp, YouTube, Twitch
# and Discord — no LinkedIn, X or mail, which are the three this row links to — and the
# EPS version of it was half embedded bitmaps. Paint lives in .share-row .btn svg in
# pages.css, so the marks inherit the ink colour and cannot drift from the type. They
# are decorative: aria-hidden, with the label beside them doing the naming.
I_MAIL = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
          '<rect x="3.2" y="5.6" width="17.6" height="12.8" rx="2.4"/>'
          '<path d="M4.2 7.6 10.9 12.2a2 2 0 0 0 2.2 0l6.7-4.6"/></svg>')
I_X = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
       '<path d="M5.6 4.6 18.4 19.4M18.4 4.6 5.6 19.4"/></svg>')
I_IN = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
        '<rect x="3.2" y="3.2" width="17.6" height="17.6" rx="3.6"/>'
        '<path d="M8.2 10.6V17.1M12.4 17.1V10.6M12.4 13.3a2.45 2.45 0 0 1 4.9 0V17.1"/>'
        '<circle cx="8.2" cy="7.7" r="1.1" fill="currentColor" stroke="none"/></svg>')
I_LINK = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
          '<path d="M9.8 14.2 14.2 9.8"/>'
          '<path d="M12.4 8.2 13.9 6.7a3.2 3.2 0 0 1 4.5 4.5L16.9 12.7"/>'
          '<path d="M11.6 15.8 10.1 17.3a3.2 3.2 0 0 1-4.5-4.5L7.1 11.3"/></svg>')
I_SHARE = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
           '<path d="M12 4.2V13.6M8.4 7.8 12 4.2l3.6 3.6"/>'
           '<path d="M5.4 13v5.2a1.6 1.6 0 0 0 1.6 1.6h10a1.6 1.6 0 0 0 1.6-1.6V13"/></svg>')

def share_block(p):
    """Plain links only. A share widget would be a third-party script on a page that
    promises it makes no requests, and a link the reader has to click is not the same
    thing as a tracker that runs on load."""
    u = f"{BASE}/blog-{p['slug']}.html"
    q = lambda v: quote(str(v), safe=':/')
    return f'''
   <aside class="share" aria-label="Share this post">
    <p class="legend">Share this post</p>
    <div class="share-row">
     <button class="btn o s" type="button" data-share-copy hidden>{I_LINK}<span data-label>Copy link</span></button>
     <button class="btn o s" type="button" data-share-native hidden>{I_SHARE}<span data-label>Share…</span></button>
     <a class="btn o s" href="mailto:?subject={q('Billfold: ' + p['title'])}&amp;body={q(p['excerpt'] + chr(10) + chr(10) + u)}">{I_MAIL}Email</a>
     <a class="btn o s" href="https://x.com/intent/tweet?text={q(p['title'])}&amp;url={q(u)}" target="_blank" rel="noopener noreferrer">{I_X}X</a>
     <a class="btn o s" href="https://www.linkedin.com/sharing/share-offsite/?url={q(u)}" target="_blank" rel="noopener noreferrer">{I_IN}LinkedIn</a>
    </div>
    <p class="hint" data-share-note role="status" aria-live="polite"></p>
    <p class="hint">A feed of every post: <a href="feed.xml">RSS</a>.</p>
   </aside>'''


def post_link(p, rel, arrow):
    return (f'<a class="pn-a" href="blog-{p["slug"]}.html">\n'
            f'    <small>{rel}</small>\n'
            f'    <b>{arrow} {p["title"]}</b>\n'
            f'   </a>')

for i, p in enumerate(POSTS):
    newer = POSTS[i - 1] if i > 0 else None
    older = POSTS[i + 1] if i + 1 < len(POSTS) else None
    pn = []
    if newer:
        pn.append(post_link(newer, 'Newer', '←'))
    if older:
        pn.append(post_link(older, 'Older', '→'))
    stitle = p.get('seo_title') or p['title']
    html = HEAD % {
        'title': stitle if p.get('seo_title') else stitle + ' — Billfold',
        'desc': p['seo'],
        'url': f"{BASE}/blog-{p['slug']}.html",
        'lic': LIC,
        'base': BASE,
        'social': social(stitle, p['seo'], f"{BASE}/blog-{p['slug']}.html",
                         f"{BASE}/img/blog/{p['cover']}.png", p['alt'], 'article',
                         f'\n<meta property="article:published_time" content="{p["date"]}T09:00:00+00:00">'
                         f'\n<meta property="article:section" content="{p["topic"]}">'),
        'ld': ld_post(p, i),
        'nav': nav('blog'),
    }
    share = share_block(p)
    html += f'''<main id="main">
 <article class="post">
  <header class="post-head">
   <p class="pc-meta"><a href="blog.html">Writing</a> / {p['topic']}</p>
   <h1>{p['title']}</h1>
   <p class="lede">{p['lede']}</p>
   <p class="pc-meta"><time datetime="{p['date']}">{p['shown']}</time> · {p['mins']} min read</p>
  </header>
  <figure class="post-cover"><img src="img/blog/{p['cover']}.svg" alt="{p['alt']}" width="1280" height="720"></figure>
  <div class="prose post-body">{p['body'].strip()}</div>
  <footer class="post-foot">
   <p class="post-cta"><b>Billfold</b> makes invoices and receipts in your browser and keeps them
   on your device. No account, no upload. <a href="./">Open the editor</a>.</p>
{share}
   <nav class="post-nav" aria-label="More posts">{''.join(pn)}</nav>
   <p class="post-back"><a href="blog.html">← All posts</a></p>
  </footer>
 </article>
</main>
'''
    html += TAIL % {'footnav': FOOTNAV, 'script': '<script src="js/share.js" defer></script>\n'}
    open(f'blog-{p["slug"]}.html', 'w').write(html)
    print('wrote blog-%s.html' % p['slug'])

# ----------------------------------------------------------------------------- index
cards = []
for i, p in enumerate(POSTS):
    cards.append(f'''<li class="pc">
  <a class="pc-thumb" href="blog-{p['slug']}.html" tabindex="-1" aria-hidden="true"><img src="img/blog/{p['cover']}.svg" alt="" width="1280" height="720" loading="lazy" decoding="async"></a>
  <div class="pc-body">
   <p class="pc-meta"><time datetime="{p['date']}">{p['shown']}</time> · {p['topic']}</p>
   <h2 class="pc-title"><a href="blog-{p['slug']}.html">{p['title']}</a></h2>
   <p class="pc-ex">{p['excerpt']}</p>
   <a class="pc-more" href="blog-{p['slug']}.html">Read more<span class="sr">: {p['title']}</span></a>
  </div>
 </li>''')

index_ld = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "Blog", "@id": BASE + "/blog.html#blog", "url": BASE + "/blog.html",
     "name": "Billfold — Writing",
     "description": "Notes on invoicing, small business record-keeping, and building software that does not want your data.",
     "inLanguage": "en", "publisher": {"@type": "Organization", "name": "Billfold", "url": BASE + "/"},
     "blogPost": [{"@type": "BlogPosting", "headline": p['title'],
                   "url": f"{BASE}/blog-{p['slug']}.html",
                   "datePublished": p['date'] + "T09:00:00+00:00",
                   "description": p['seo']} for p in POSTS]},
    {"@type": "CollectionPage", "@id": BASE + "/blog.html#page", "url": BASE + "/blog.html",
     "name": "Writing", "inLanguage": "en", "isPartOf": {"@type": "WebSite", "name": "Billfold", "url": BASE + "/"}},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Billfold", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Writing", "item": BASE + "/blog.html"}]},
    {"@type": "ItemList", "name": "Posts, newest first",
     "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{BASE}/blog-{p['slug']}.html",
                          "name": p['title']} for i, p in enumerate(POSTS)]}
]}, indent=1)

# The count is read from POSTS, not typed: this description sat at "nine short pieces"
# through twenty-one more posts because nothing regenerated it.
seo = (f'{len(POSTS)} short pieces on invoice numbers, what Download PDF really does, the fields an '
       'invoice needs, working offline, chasing late payments, and why a free tool should never want '
       'your data.')
html = HEAD % {
    'title': 'Writing — Billfold',
    'desc': seo,
    'url': BASE + '/blog.html',
    'lic': LIC,
    'base': BASE,
    'social': social('Writing — Billfold', seo, BASE + '/blog.html', BASE + '/docs/og-card.png',
                     'Billfold invoice preview on a phone, with the line Your data never leaves this device.',
                     'website'),
    'ld': index_ld,
    'nav': nav('blog'),
}
html += f'''<main id="main">
 <header class="blog-head">
  <h1>Writing</h1>
  <p class="lede">Notes on invoicing, record-keeping and small software that does not want your
  data. No newsletter, no email capture, no tracking pixels — a page you can read.</p>
  <p class="rssline"><a href="feed.xml">Subscribe via RSS</a><span>{len(POSTS)} posts, no account,
  nothing to unsubscribe from.</span></p>
 </header>

 <ul class="grid" id="grid">
{chr(10).join(cards)}
 </ul>

 <div class="more">
  <button class="btn o" id="moreBtn" type="button" hidden>Load more posts</button>
  <p class="hint" id="moreNote" role="status" aria-live="polite"></p>
 </div>

 <p class="caveat">Everything here is written by the person who wrote the app, so treat it as
 one opinion with working code attached. Where a legal or tax rule is involved, check your own
 jurisdiction — this is not advice.</p>
</main>
'''
html += TAIL % {'footnav': FOOTNAV, 'script': '<script src="js/blog.js" defer></script>\n'}
open('blog.html', 'w').write(html)
print('wrote blog.html with %d cards' % len(cards))

# ----------------------------------------------------------------------------- feed
# RSS 2.0, built from the same table as the cards, so the feed cannot go stale the way
# a hand-maintained one does. Two things are easy to get wrong and are handled here:
# items need absolute URLs, and pubDate must be RFC-822, not the ISO date used on the
# page and in the JSON-LD.
def rfc822(iso):
    return format_datetime(datetime.fromisoformat(iso + "T09:00:00+00:00"))

def x(t):
    return escape(str(t))

items = []
for p in POSTS:
    u = f"{BASE}/blog-{p['slug']}.html"
    items.append(f""" <item>
  <title>{x(p['title'])}</title>
  <link>{x(u)}</link>
  <guid isPermaLink="true">{x(u)}</guid>
  <pubDate>{rfc822(p['date'])}</pubDate>
  <category>{x(p['topic'])}</category>
  <description>{x(p['excerpt'])}</description>
 </item>""")

feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
 <title>Billfold — Writing</title>
 <link>{BASE}/blog.html</link>
 <atom:link href="{BASE}/feed.xml" rel="self" type="application/rss+xml"/>
 <description>Notes on invoicing, small-business record-keeping, and software that does not want your data.</description>
 <language>en</language>
 <copyright>Copyright (c) 2026 IamChivic. MIT licensed.</copyright>
 <lastBuildDate>{rfc822(POSTS[0]['date'])}</lastBuildDate>
 <generator>tools/build-blog.py</generator>
 <image>
  <url>{BASE}/icons/icon-192.png</url>
  <title>Billfold — Writing</title>
  <link>{BASE}/blog.html</link>
 </image>
{chr(10).join(items)}
</channel>
</rss>
"""
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('wrote feed.xml with %d items' % len(items))
