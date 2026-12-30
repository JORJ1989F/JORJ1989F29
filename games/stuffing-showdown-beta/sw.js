/* Plays without internet once an arena has been opened. Produced by Jack Orville Rose Jr.
   The program itself is always asked for fresh, so an update shows at once. Models, sounds and pictures come from the
   store, which is emptied when STORE gets a new number (tools/stuffing-showdown-beta/check/release.sh does that). */
const STORE = 'ssbeta-2-kit9';
const FRESH = /(\/|\.html|\.m?js|\.json|\.css|\.webmanifest)$/;
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith('ssbeta-') && x !== STORE).map(x => caches.delete(x)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const q = e.request; if (q.method !== 'GET' || !q.url.startsWith(self.registration.scope) || q.headers.has('range')) return;
  const keep = n => { if (n.status === 200) { const k = n.clone(); e.waitUntil(caches.open(STORE).then(c => c.put(q, k)).catch(() => { })); } return n; };
  const store = () => caches.match(q, { ignoreSearch: true });
  e.respondWith(FRESH.test(new URL(q.url).pathname) ? fetch(q).then(keep).catch(() => store().then(r => r || (q.mode === 'navigate' ? caches.match('./index.html') : Response.error()))) : store().then(r => r || fetch(q).then(keep)));
});
