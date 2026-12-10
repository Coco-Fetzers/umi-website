// UMI Stuttgart: Cookie-Banner (Einwilligung) und Klick-Ereignisse für den Tag Manager.
// Nur eingebunden, wenn in config.py eine GTM_ID gesetzt ist. Gültigkeit, Speichern und Consent-Update
// stehen im Kopf-Skript (window.umiConsent, siehe rahmen.py); hier nur Oberfläche, Widerruf und Ereignisse.
// Die Klick-Ereignisse stehen bewusst hier und nicht in umi.js: umi.js bleibt unverändert, damit ohne
// GTM_ID kein einziges HTML (auch kein ?v=-Stand) anders aussieht.
(function () {
  var api = window.umiConsent;
  var box = document.getElementById('einwilligung');
  if (!api || !box) return;
  var wahlBox = document.getElementById('einw-wahl');
  var mehr = box.querySelector('[data-einw="einstellungen"]');
  var cbStatistik = document.getElementById('einw-statistik');
  var cbMarketing = document.getElementById('einw-marketing');
  var fuss = document.getElementById('einw-fuss');
  var fussKnopf = document.getElementById('einw-fusslink');
  var vonFuss = false;

  // ------------------------------------------------------------ Banner
  function einstellungen(auf) {
    wahlBox.hidden = !auf;
    mehr.setAttribute('aria-expanded', auf ? 'true' : 'false');
  }
  function zeigen(mitFokus) {
    var w = api.aktuell();
    cbStatistik.checked = !!(w && w.statistik);
    cbMarketing.checked = !!(w && w.marketing);
    einstellungen(false);
    box.hidden = false;
    vonFuss = mitFokus;
    if (mitFokus) box.focus();
  }
  function schliessen() {
    box.hidden = true;
    einstellungen(false);
    if (vonFuss && fussKnopf) fussKnopf.focus();
    vonFuss = false;
  }

  // Erstanbieter-Cookies einer Kategorie löschen, ohne und mit Domain-Angabe (auch übergeordnete Domain)
  function cookiesLoeschen(muster) {
    var host = location.hostname, domains = [''], teile = host.split('.'), i;
    if (teile.length > 1 && !/^[\d.]+$/.test(host)) {
      for (i = 0; i < teile.length - 1; i++) domains.push('.' + teile.slice(i).join('.'));
    }
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].replace(/^\s+|\s+$/g, '');
      if (!name || !muster.test(name)) return;
      domains.forEach(function (dom) {
        document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + (dom ? '; domain=' + dom : '');
      });
    });
  }

  function waehlen(statistik, marketing) {
    var neu = api.speichern({statistik: statistik, marketing: marketing});
    // Widerruf bzw. Ablehnung: Consent ist oben schon auf denied, hier die Cookies der Kategorie weg
    if (!neu.statistik) cookiesLoeschen(/^(_ga($|_)|_gid$)/);
    if (!neu.marketing) cookiesLoeschen(/^_gcl_/);
    schliessen();
    kaufAbgeschlossen();
  }

  box.addEventListener('click', function (e) {
    var k = e.target.closest ? e.target.closest('[data-einw]') : null;
    if (!k) return;
    var was = k.getAttribute('data-einw');
    if (was === 'alle') waehlen(true, true);
    else if (was === 'notwendig') waehlen(false, false);
    else if (was === 'auswahl') waehlen(cbStatistik.checked, cbMarketing.checked);
    else if (was === 'einstellungen') einstellungen(wahlBox.hidden);
  });
  // Esc schließt nur die Einstellungen, nie den Banner ohne Wahl
  box.addEventListener('keydown', function (e) {
    if ((e.key === 'Escape' || e.key === 'Esc') && !wahlBox.hidden) {
      e.preventDefault();
      einstellungen(false);
      mehr.focus();
    }
  });
  if (fuss && fussKnopf) {
    fuss.hidden = false;
    fussKnopf.addEventListener('click', function () { zeigen(true); });
  }
  if (!api.aktuell()) zeigen(false);

  // ------------------------------------------------------------ Ereignisse (nur mit Statistik oder Marketing)
  function melden(daten) {
    if (api.erlaubt()) window.dataLayer.push(daten);
  }
  // Parameter lesen, auch wenn ein Link versehentlich „&amp;“ statt „&“ enthält
  function param(u, name) {
    return u.searchParams.get(name) || u.searchParams.get('amp;' + name) || undefined;
  }

  document.addEventListener('click', function (e) {
    if (!api.erlaubt()) return;
    var el = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!el) return;
    var u;
    try { u = new URL(el.href, location.href); } catch (x) { return; }
    if (u.protocol === 'tel:') {
      melden({event: 'telefon_klick'});
    } else if (u.protocol === 'mailto:') {
      melden({event: 'mail_klick'});
    } else if (/(^|\.)doctolib\.de$/.test(u.hostname)) {
      // Alle Schlüssel immer mitsenden, sonst behält der Tag Manager Werte vom vorigen Klick
      melden({
        event: 'doctolib_klick',
        termin_motiv: param(u, 'motiveIds[]'),
        termin_kategorie: param(u, 'visit_motive_category_ids[]'),
        termin_kennung: param(u, 'utm_content')
      });
    } else if (u.hostname === 'buy.stripe.com') {
      var wert = api.werte && api.werte[u.pathname];
      melden({event: 'gutschein_kauf_start', value: wert || undefined, currency: wert ? 'EUR' : undefined});
    }
  }, true);

  // Seite „Wunschbetrag“: Weiter zu Stripe läuft über ein Formular, nicht über einen Link
  document.addEventListener('submit', function (e) {
    if (!e.target || e.target.id !== 'wb-form' || !api.erlaubt()) return;
    var feld = document.getElementById('wb-betrag'), v = feld ? parseInt(feld.value, 10) : NaN;
    if (v >= 50) melden({event: 'gutschein_kauf_start', value: v, currency: 'EUR'});
  }, true);

  // Danke-Seite nach dem Gutscheinkauf: höchstens einmal je Kauf melden, ohne Betrag.
  // Der Betrag ist hier nicht verlässlich (nur der zuletzt angeklickte Wert, keine Bestätigung von Stripe).
  function kaufAbgeschlossen() {
    if (document.body.getAttribute('data-seite') !== 'gutscheine/danke' || !api.erlaubt()) return;
    // Wie die Zahlungsbestätigung auf der Seite: nur nach echtem Kaufweg (Stripe-Rückleitung oder Kaufklick in den letzten 24 h)
    var kennung = null, info, s1, s2;
    try { kennung = new URLSearchParams(location.search).get('session_id'); } catch (x) {}
    if (!kennung) {
      try {
        info = JSON.parse(localStorage.getItem('umi_gutschein') || '{}');
        if (info.t && new Date().getTime() - info.t < 864e5) kennung = 'klick-' + info.t;
      } catch (x) {}
    }
    if (!kennung) return;
    try { s1 = sessionStorage.getItem('umi_kauf_gemeldet'); } catch (x) {}
    try { s2 = localStorage.getItem('umi_kauf_gemeldet'); } catch (x) {}
    if (s1 === kennung || s2 === kennung) return;
    try { sessionStorage.setItem('umi_kauf_gemeldet', kennung); } catch (x) {}
    try { localStorage.setItem('umi_kauf_gemeldet', kennung); } catch (x) {}
    melden({event: 'gutschein_kauf_abgeschlossen', value: undefined, currency: undefined});
  }
  kaufAbgeschlossen();
})();
