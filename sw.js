// Offline cache for the private studio tools only. Everything else on the site is left alone.
const CACHE = "sd-tools-v41";
const FILES = ["site-visit.html","projects-tracker.html","quote-builder.html","invoice-builder.html","appointment-builder.html","planning-checklist.html","handover-pack.html","expenses-log.html","build-costs.html","contacts-book.html","mailing-list.html","cloud.js","supabase.js","nav.js","leaflet.js","leaflet.css","fonts/fraunces.woff2","fonts/karla.woff2","img/logo-stacked-lime.svg","img/favicon.svg","studio-app.webmanifest","img/app-icon-180.png","img/app-icon-192.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin) return;
  const name = u.pathname.replace(/^\//, "");
  if (!FILES.includes(name)) return;
  e.respondWith(fetch(e.request).then(r => { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); return r; }).catch(() => caches.match(e.request, {ignoreSearch: true})));
});
