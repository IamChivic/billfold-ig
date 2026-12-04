/* Billfold service worker: keeps the whole app on the device so it opens and
   works with no connection. Bump VERSION to force a clean refresh of every
   cached file (otherwise navigation is network-first and assets update in the
   background, so a normal reload already picks changes up). */
const VERSION = 'billfold-v7';
const SHELL = [
  'index.html',
  'css/app.css',
  'css/fonts.css',
  'js/app.js',
  'manifest.webmanifest',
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

  /* Pages: always try the network first so a new version is picked up, and fall
     back to the cached shell when offline. */
  if (req.mode === 'navigate') {
    event.respondWith((async () => {
      const cache = await caches.open(VERSION);
      try {
        const res = await fetch(req);
        if (res && res.ok) cache.put('index.html', res.clone());
        return res;
      } catch (_) {
        return (await cache.match('index.html', { ignoreSearch: true })) || Response.error();
      }
    })());
    return;
  }

  /* Assets: answer from cache immediately, refresh in the background. */
  event.respondWith((async () => {
    const cache = await caches.open(VERSION);
    const hit = await cache.match(req, { ignoreSearch: true });
    const net = fetch(req).then(res => {
      if (res && res.ok && res.type === 'basic') cache.put(req, res.clone());
      return res;
    }).catch(() => null);
    return hit || (await net) || Response.error();
  })());
});
