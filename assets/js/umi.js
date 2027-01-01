// UMI Stuttgart – kleines Skript: Menü auf dem Handy, Platzhalter-Knöpfe
(function () {
  var t = document.querySelector('.menu-toggle');
  var n = document.getElementById('hauptmenue');
  if (t && n) {
    t.addEventListener('click', function () {
      var open = n.classList.toggle('open');
      t.setAttribute('aria-expanded', open ? 'true' : 'false');
      t.closest('.site-header').classList.toggle('menu-open', open);
    });
  }
  // Ausklappmenüs: Klick öffnet/schließt (Handy, Touch, Tastatur)
  document.querySelectorAll('.dd-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      var dd = b.parentNode, open = !dd.classList.contains('open');
      document.querySelectorAll('.dd.open').forEach(function (o) { o.classList.remove('open'); o.firstChild.setAttribute('aria-expanded', 'false'); });
      if (open) { dd.classList.add('open'); b.setAttribute('aria-expanded', 'true'); }
    });
  });
  // Maus über ein Menü: alle anderen schließen (auch das zuletzt angeklickte)
  document.querySelectorAll('.dd').forEach(function (dd) {
    dd.addEventListener('mouseenter', function () {
      document.querySelectorAll('.dd').forEach(function (o) {
        if (o === dd) return;
        if (o.classList.contains('open')) { o.classList.remove('open'); o.firstChild.setAttribute('aria-expanded', 'false'); }
        if (o.contains(document.activeElement)) document.activeElement.blur();
      });
    });
  });
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.dd')) document.querySelectorAll('.dd.open').forEach(function (o) { o.classList.remove('open'); o.firstChild.setAttribute('aria-expanded', 'false'); });
  });
  // Startseite: Kopfzeile über dem großen Foto durchsichtig, beim Scrollen hell
  var h = document.querySelector('.home .site-header');
  if (h) {
    var onScroll = function () { h.classList.toggle('scrolled', window.scrollY > 60); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }
  // Knöpfe, deren Ziel noch fehlt (z. B. Gutschein-Shop), lösen nichts aus
  document.querySelectorAll('a[aria-disabled="true"]').forEach(function (a) {
    a.addEventListener('click', function (e) { e.preventDefault(); });
  });
  // Schließzeit-Leiste oben: verschwindet am "bis"-Tag (Ortszeit), auch ohne neuen Bau
  var sz = document.getElementById('schliesszeit');
  if (sz) { var szBis = sz.getAttribute('data-bis'); if (new Date() >= new Date(szBis.indexOf('T') > 0 ? szBis : szBis + 'T00:00:00')) sz.remove(); }
  // Gutschein-Hinweis unten rechts: nach 8 s oder beim Scrollen, einmal pro Besuch, läuft am "bis"-Tag aus
  var gs = document.getElementById('gs-hinweis');
  if (gs) {
    var gsBis = new Date(gs.getAttribute('data-bis') + 'T00:00:00');
    var gsMerker = 'umi_gs_hinweis';
    var gsGesehen = false;
    try { gsGesehen = sessionStorage.getItem(gsMerker) === '1'; } catch (e) {}
    if (new Date() < gsBis && !gsGesehen) {
      var gsZeigen = function () {
        var einw = document.getElementById('einwilligung');
        if (einw && !einw.hidden) { setTimeout(gsZeigen, 2000); return; }  // erst nach dem Cookie-Banner
        if (!gs.hidden) return;
        var mb = document.querySelector('.mobile-bar');  // Handy: über der festen Buchungsleiste
        gs.style.bottom = (mb && mb.offsetHeight) ? (mb.offsetHeight + 12) + 'px' : '';
        gs.hidden = false;
        requestAnimationFrame(function () { gs.classList.add('zu-sehen'); });
        try { sessionStorage.setItem(gsMerker, '1'); } catch (e) {}
        window.removeEventListener('scroll', gsScroll);
      };
      var gsScroll = function () { if (window.scrollY > 500) gsZeigen(); };
      setTimeout(gsZeigen, 8000);
      window.addEventListener('scroll', gsScroll, { passive: true });
      gs.querySelector('.gs-zu').addEventListener('click', function () {
        gs.classList.remove('zu-sehen');
        setTimeout(function () { gs.hidden = true; }, 300);
      });
    }
  }
  // Info-Abend-Popup auf der Startseite (27.12.2026): zwischen data-ab und data-bis, einmal pro Besuch, nach dem Cookie-Banner
  var ia = document.getElementById('ia-hinweis');
  if (ia) {
    var jetzt = new Date(), iaAb = ia.getAttribute('data-ab'), iaBis = new Date(ia.getAttribute('data-bis'));
    var iaGesehen = false;
    try { iaGesehen = sessionStorage.getItem('umi_ia_hinweis') === '1'; } catch (e) {}
    if ((!iaAb || jetzt >= new Date(iaAb + 'T00:00:00')) && jetzt < iaBis && !iaGesehen) {
      var iaZeigen = function () {
        var einw = document.getElementById('einwilligung');
        if (einw && !einw.hidden) { setTimeout(iaZeigen, 2000); return; }
        if (!ia.hidden) return;
        var mb = document.querySelector('.mobile-bar');
        ia.style.bottom = (mb && mb.offsetHeight) ? (mb.offsetHeight + 12) + 'px' : '';
        ia.hidden = false;
        requestAnimationFrame(function () { ia.classList.add('zu-sehen'); });
        try { sessionStorage.setItem('umi_ia_hinweis', '1'); } catch (e) {}
        window.removeEventListener('scroll', iaScroll);
      };
      var iaScroll = function () { if (window.scrollY > 400) iaZeigen(); };
      setTimeout(iaZeigen, 5000);
      window.addEventListener('scroll', iaScroll, { passive: true });
      ia.querySelector('.gs-zu').addEventListener('click', function () {
        ia.classList.remove('zu-sehen');
        setTimeout(function () { ia.hidden = true; }, 300);
      });
    }
  }
  // Formulare mit PHP (Info-Abend, Newsletter): Prüfen, senden ohne Seitenwechsel, Antwort an Ort und Stelle
  document.querySelectorAll('form.umi-form').forEach(function (f) {
    var antwort = f.nextElementSibling && f.nextElementSibling.classList.contains('uf-antwort') ? f.nextElementSibling : null;
    var t = f.querySelector('input[name=t]');
    if (t) t.value = String(Date.now());
    var zeige = function (titel, html, ok) {
      if (!antwort) return;
      antwort.innerHTML = '<h4></h4>' + html;
      antwort.querySelector('h4').textContent = titel;
      antwort.classList.toggle('fehler', !ok);
      antwort.hidden = false;
      if (ok) f.hidden = true;
      antwort.scrollIntoView({ behavior: 'smooth', block: 'center' });
    };
    var bis = f.getAttribute('data-bis');
    if (bis && new Date() >= new Date(bis)) {
      zeige('Anmeldung geschlossen', '<p>Dieser Termin hat bereits stattgefunden. Für den nächsten Termin rufen Sie uns gern an.</p>', true);
      return;
    }
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var leer = null;
      f.querySelectorAll('input,select').forEach(function (el) {
        var falsch = el.willValidate && !el.checkValidity();
        el.classList.toggle('uf-fehlt', falsch && el.type !== 'checkbox');
        if (falsch && !leer) leer = el;
      });
      if (leer) { f.reportValidity(); leer.focus(); return; }
      if (f.getAttribute('data-vorschau') === '1') {
        zeige('Vorschau', '<p>Auf der Vorschau wird nichts verschickt. Auf umi-stuttgart.de geht die Anmeldung per E-Mail an die Praxis, und Sie bekommen eine Bestätigung.</p>', false);
        return;
      }
      var knopf = f.querySelector('button[type=submit]');
      if (knopf) knopf.disabled = true;
      fetch(f.action, { method: 'POST', body: new FormData(f), headers: { 'X-UMI-Form': '1' } })
        .then(function (r) { return r.json(); })
        .then(function (d) { zeige(d.titel, d.html, d.ok); if (knopf) knopf.disabled = false; })
        .catch(function () { f.submit(); });
    });
  });
})();

