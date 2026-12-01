const C = 'ch5comp-1796161896', FILES = ["./", "index.html", "manifest.webmanifest", "img/Qahwa-Arabic-Black.otf", "img/ZainRounded-VF.ttf", "img/b_desert2.jpg", "img/c_rain.jpg", "img/girl.jpg"];
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => c.addAll(FILES))); });
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('ch5comp-') && k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => { if (e.request.method !== 'GET') return;
  e.respondWith(caches.open(C).then(async c => { const hit = await c.match(e.request, { ignoreSearch: true }); if (hit) return hit;
    try { const r = await fetch(e.request); if (r.ok && new URL(e.request.url).origin === location.origin) c.put(e.request, r.clone()); return r; } catch (err) { return (await c.match('./')) || Response.error(); } })); });
