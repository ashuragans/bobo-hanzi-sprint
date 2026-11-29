/* Bobo Hanzi Sprint service worker: the site opens like an app and works offline.
   - the page (index.html): network first, so a new version shows up at once; the cached copy when offline
   - strokes.json, icons, manifest: served from the cache, refreshed in the background
   - fonts and the Hanzi Writer script (versioned CDN files): cache first
   - /api/ (progress sync): never cached
   Bump VERSION to drop old caches after a change to this file. */
const VERSION = 'bobo-v1';
const CORE = ['./', 'index.html', 'strokes.json', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png', 'favicon.svg'];
const CDN = /^https:\/\/(cdn\.jsdelivr\.net|fonts\.googleapis\.com|fonts\.gstatic\.com)\//;

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
const put = (req, res) => { if (res && (res.ok || res.type === 'opaque')) { const copy = res.clone(); caches.open(VERSION).then(c => c.put(req, copy)); } return res; };

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin === location.origin && url.pathname.startsWith('/api/')) return;
  if (req.mode === 'navigate' || (url.origin === location.origin && /\/(index\.html)?$/.test(url.pathname))) {
    e.respondWith(fetch(req).then(res => put(new Request('index.html'), res))
      .catch(() => caches.match('index.html').then(r => r || caches.match('./'))));
    return;
  }
  if (url.origin === location.origin) {
    e.respondWith(caches.match(req).then(hit => {
      const net = fetch(req).then(res => put(req, res)).catch(() => hit);
      return hit || net;
    }));
    return;
  }
  if (CDN.test(req.url)) e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(res => put(req, res))));
});
