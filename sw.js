/* Billfold service worker: keeps the whole app on the device so it opens and
   works with no connection. Bump VERSION to force a clean refresh of every
   cached file (otherwise navigation is network-first and assets update in the
   background, so a normal reload already picks changes up). */
const VERSION = 'billfold-v26';
const SHELL = [
  'index.html',
  'css/app.css',
  'css/fonts.css',
  'js/app.js',
  'manifest.webmanifest',
  'about.html',
  'privacy.html',
  'contact.html',
  'css/pages.css',
  'js/contact.js',
  'blog.html',
  'blog-invoice-for-tutors.html',
  'blog-invoice-required-fields.html',
  'blog-offline-invoice-app.html',
  'blog-invoice-for-therapists.html',
  'blog-international-invoices.html',
  'blog-invoice-in-canva.html',
  'blog-invoice-for-consultants.html',
  'blog-late-fees.html',
  'blog-invoice-template-excel.html',
  'blog-invoice-for-tradespeople.html',
  'blog-credit-notes.html',
  'blog-no-signup-no-watermark-invoice.html',
  'blog-invoice-template-google-docs.html',
  'blog-invoice-for-photographers.html',
  'blog-payment-terms-explained.html',
  'blog-invoice-document-types.html',
  'blog-online-invoice-maker.html',
  'blog-best-free-invoice-generators.html',
  'blog-invoice-without-word.html',
  'blog-free-invoice-generator.html',
  'blog-invoice-vs-receipt.html',
  'blog-invoice-number.html',
  'blog-print-to-pdf.html',
  'blog-invoice-fields.html',
  'blog-offline-invoicing.html',
  'blog-chasing-late-payments.html',
  'blog-where-data-lives.html',
  'blog-logo-and-watermark.html',
  'blog-json-backup.html',
  'blog-free-tools-cost.html',
  'js/blog.js',
  'js/share.js',
  'img/blog/invoice-for-tutors.svg',
  'img/blog/invoice-required-fields.svg',
  'img/blog/offline-invoice-app.svg',
  'img/blog/invoice-for-therapists.svg',
  'img/blog/international-invoices.svg',
  'img/blog/invoice-in-canva.svg',
  'img/blog/invoice-for-consultants.svg',
  'img/blog/late-fees.svg',
  'img/blog/invoice-template-excel.svg',
  'img/blog/invoice-for-tradespeople.svg',
  'img/blog/credit-notes.svg',
  'img/blog/no-signup-no-watermark-invoice.svg',
  'img/blog/invoice-template-google-docs.svg',
  'img/blog/invoice-for-photographers.svg',
  'img/blog/payment-terms-explained.svg',
  'img/blog/invoice-document-types.svg',
  'img/blog/invoice-in-minutes.svg',
  'img/blog/best-free-invoice-generators.svg',
  'img/blog/professional-invoice-without-word.svg',
  'img/blog/free-invoice-generator.svg',
  'img/blog/invoice-vs-receipt.svg',
  'img/blog/invoice-number.svg',
  'img/blog/print-to-pdf.svg',
  'img/blog/invoice-fields.svg',
  'img/blog/offline-invoicing.svg',
  'img/blog/chasing-late-payments.svg',
  'img/blog/where-data-lives.svg',
  'img/blog/logo-and-watermark.svg',
  'img/blog/json-backup.svg',
  'img/blog/free-tools-cost.svg',
  'icons/icon.svg',
  'icons/icon-192.png',
  'icons/icon-512.png',
  'icons/icon-maskable-512.png',
  'icons/apple-touch-icon.png',
  'fonts/inter.woff2',
  'fonts/source-serif-4.woff2',
  'fonts/jetbrains-mono.woff2'
];

self.addEventListener('install', event => {
  event.waitUntil((async () => {
    const cache = await caches.open(VERSION);
    /* Cache files one by one: a single 404 must not abort the whole install. */
    await Promise.all(SHELL.map(url =>
      cache.add(new Request(url, { cache: 'reload' })).catch(() => null)));
    if (!await cache.match('index.html')) throw new Error('Billfold shell could not be cached');
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', event => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k)));
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;

  /* Pages: network first so a new version is picked up. Cache by the page's own
     URL now that there are four of them — caching every navigation under
     'index.html' would make /about.html open the editor when offline. The shell
     is still the last resort, for a page that was never cached. */
  if (req.mode === 'navigate') {
    event.respondWith((async () => {
      const cache = await caches.open(VERSION);
      try {
        const res = await fetch(req);
        if (res && res.ok) cache.put(req, res.clone());
        return res;
      } catch (_) {
        return (await cache.match(req, { ignoreSearch: true }))
          || (await cache.match('index.html', { ignoreSearch: true }))
          || Response.error();
      }
    })());
    return;
  }

  /* Assets: answer from cache immediately, refresh in the background. respondWith
     settles as soon as the cached copy is returned and the worker can be shut down
     right then, so the refresh is handed to waitUntil: without it the cache write
     is only a race the browser is free to lose. */
  event.respondWith((async () => {
    const cache = await caches.open(VERSION);
    const hit = await cache.match(req, { ignoreSearch: true });
    const net = fetch(req).then(async res => {
      if (res && res.ok && res.type === 'basic') await cache.put(req, res.clone());
      return res;
    }).catch(() => null);
    event.waitUntil(net);
    return hit || (await net) || Response.error();
  })());
});
