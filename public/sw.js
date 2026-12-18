// Offline support for the hosted version: cache the app shell, serve it when offline.
const CACHE = 'pocket-uni-__VERSION__';
const SHELL = ['./', './index.html', './manifest.webmanifest', './icon.svg', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const req = e.request;
  const url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin) return;
  // The Python lab (./python/) has its own offline worker; leave its pages and files alone.
  if (url.pathname.startsWith(new URL('./python/', self.registration.scope).pathname)) return;
  // Network first for the page (so updates arrive), cache first for everything else.
  if (req.mode === 'navigate') {
    // Network first, so updates arrive. On a slow or flaky connection the saved copy opens after 4 s
    // instead of waiting; the download carries on and is used next time.
    const net = fetch(req).then(r => { if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put('./index.html', copy)); } return r; });
    e.waitUntil(net.then(() => {}, () => {}));
    e.respondWith(caches.match('./index.html').then(saved => {
      if (!saved) return net;
      // A server error also opens the saved copy.
      return Promise.race([net.then(r => r.ok ? r : saved, () => saved), new Promise(res => setTimeout(() => res(saved), 4000))]);
    }));
    return;
  }
  e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(r => { const copy = r.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return r; })));
});
