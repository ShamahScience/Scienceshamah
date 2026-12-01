const C = 'fresh-1796163836', FILES = ["./", "index.html", "manifest.webmanifest", "img/Qahwa-Arabic-Black.otf", "img/ZainRounded-VF.ttf", "img/b_est.jpg", "img/b_intro.jpg", "img/b_pond.jpg", "img/b_river.jpg", "img/b_wet.jpg", "img/girl.jpg", "img/otter.jpg"];
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => c.addAll(FILES))); });
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('fresh-') && k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => { if (e.request.method !== 'GET') return;
  e.respondWith(caches.open(C).then(async c => { const hit = await c.match(e.request, { ignoreSearch: true }); if (hit) return hit;
    try { const r = await fetch(e.request); if (r.ok && new URL(e.request.url).origin === location.origin) c.put(e.request, r.clone()); return r; } catch (err) { return (await c.match('./')) || Response.error(); } })); });
