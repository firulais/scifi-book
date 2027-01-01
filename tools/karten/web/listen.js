/* Missionsseite: Punkte-Umschalter, Spielkarte als Fenster über der Seite,
   Karten für den Spieltisch ohne Netz speichern. */
(function () {
  if (window.lkDa) return;
  window.lkDa = true;
  function merke(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function lies(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function alle(w, q) { return Array.prototype.slice.call(w.querySelectorAll(q)); }

  function punkte(p) {
    alle(document, '.liste[data-pkt]').forEach(function (l) { l.hidden = l.dataset.pkt !== p; });
    alle(document, '[data-punkte]').forEach(function (b) {
      b.setAttribute('aria-pressed', b.dataset.punkte === p);
    });
  }

  var fenster = null, reihe = [], jetzt = 0;

  function anpassen() {
    if (!fenster) return;
    var box = fenster.querySelector('.kf-box'), f = box.querySelector('iframe');
    var s = Math.min(1, box.clientWidth / 580);
    f.style.height = (box.clientHeight / s) + 'px';
    f.style.transform = 'scale(' + s + ')';
    f.style.left = Math.max(0, (box.clientWidth - 580 * s) / 2) + 'px';
  }

  function zeige(i) {
    jetzt = (i + reihe.length) % reihe.length;
    var k = reihe[jetzt];
    var bild = fenster.querySelector('.kf-kopf img');
    bild.hidden = !k.dataset.bild;
    if (k.dataset.bild) bild.src = k.dataset.bild;
    fenster.querySelector('.kf-name').textContent = k.dataset.name;
    fenster.querySelector('.kf-nr').textContent = 'Figur ' + (jetzt + 1) + ' von ' + reihe.length;
    var box = fenster.querySelector('.kf-box');
    var f = document.createElement('iframe');
    f.title = 'Spielkarte ' + k.dataset.name;
    f.src = 'spielkarte-' + k.dataset.karte + '.html';
    box.textContent = '';
    box.appendChild(f);
    anpassen();
  }

  function weg() {
    if (!fenster) return;
    fenster.remove();
    fenster = null;
    document.body.style.overflow = '';
    window.removeEventListener('resize', anpassen);
  }

  function schliessen() {
    weg();
    if (history.state && history.state.karte) history.back();
  }

  function oeffne(knopf) {
    var liste = knopf.closest('.liste');
    reihe = alle(liste, 'button.lk-knopf[data-karte]');
    var nr = reihe.findIndex(function (b) { return b.dataset.karte === knopf.dataset.karte; });
    fenster = document.createElement('div');
    fenster.className = 'kf';
    fenster.setAttribute('role', 'dialog');
    fenster.setAttribute('aria-modal', 'true');
    fenster.innerHTML = '<div class="kf-kopf"><img alt=""><div><b class="kf-name"></b>' +
      '<small class="kf-nr"></small></div><button type="button" class="kf-zu" aria-label="Karte schließen">×</button></div>' +
      '<div class="kf-box"></div><div class="kf-tipp">Wischen: nächste Seite · nach unten: mehr</div>' +
      '<div class="kf-fuss"><button type="button" class="kf-vor">‹ Vorige Figur</button>' +
      '<button type="button" class="kf-weiter">Nächste Figur ›</button></div>';
    fenster.querySelector('.kf-zu').onclick = schliessen;
    fenster.querySelector('.kf-vor').onclick = function () { zeige(jetzt - 1); };
    fenster.querySelector('.kf-weiter').onclick = function () { zeige(jetzt + 1); };
    document.body.appendChild(fenster);
    document.body.style.overflow = 'hidden';
    window.addEventListener('resize', anpassen);
    history.pushState({ karte: true }, '');
    zeige(nr < 0 ? 0 : nr);
    fenster.querySelector('.kf-zu').focus();
  }

  function speichern(knopf) {
    var liste = knopf.closest('.liste');
    var urls = alle(liste, 'button.lk-knopf[data-karte]').map(function (b) {
      return 'spielkarte-' + b.dataset.karte + '.html';
    });
    alle(liste, '.lk-rund img').forEach(function (i) { urls.push(i.getAttribute('src')); });
    urls.push(location.pathname);
    alle(document, 'script[src], link[rel=stylesheet]').forEach(function (e) {
      var u = e.getAttribute('src') || e.getAttribute('href');
      if (u && !/^(https?:)?\/\//.test(u)) urls.push(u);
    });
    urls = urls.filter(function (u, i) { return urls.indexOf(u) === i; }); // addAll mag nichts doppelt
    knopf.textContent = 'Speichere …';
    navigator.serviceWorker.ready.then(function () { return caches.open('karten-v1'); })
      .then(function (c) { return c.addAll(urls); })
      .then(function () { knopf.textContent = 'Gespeichert. Geht jetzt auch ohne Netz.'; })
      .catch(function () { knopf.textContent = 'Speichern hat nicht geklappt. Bitte nochmal.'; });
  }

  function start() {
    var wahl = lies('punkte') === '300' ? '300' : '150';
    if (document.querySelector('.liste[data-pkt="' + wahl + '"]')) punkte(wahl);
    if ('serviceWorker' in navigator && window.isSecureContext) {
      navigator.serviceWorker.register('sw.js').catch(function () {});
    } else {
      alle(document, '.lk-netz').forEach(function (b) { b.hidden = true; });
    }
  }

  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-punkte], button.lk-karte[data-karte], .lk-netz');
    if (!b) return;
    if (b.dataset.punkte) { merke('punkte', b.dataset.punkte); punkte(b.dataset.punkte); }
    else if (b.classList.contains('lk-netz')) speichern(b);
    else { e.preventDefault(); oeffne(b); }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && fenster) schliessen(); });
  window.addEventListener('popstate', weg);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
