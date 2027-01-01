/* Karten und Missionsseiten ohne Netz. Immer zuerst das Netz, damit nichts
   Altes angezeigt wird; nur wenn es fehlt, die gespeicherte Fassung. */
const ART = /(missionen\d?\.html|spielkarte-[^/]+\.html|drucken\.html|assets\/(style\.css|app\.js|listen\.js|listen\.css|img\/ausweis\/[^/]+))$/;
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET' || r.headers.has('range')) return;
  const u = new URL(r.url);
  if (u.origin !== location.origin || !ART.test(u.pathname)) return;
  e.respondWith(
    fetch(r).then(a => {
      if (a.ok) { const k = a.clone(); caches.open('karten-v1').then(c => c.put(r, k)); }
      return a;
    }).catch(() => caches.match(r, { ignoreSearch: true }).then(t => t || Response.error()))
  );
});
