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
  var kontaktleiste = document.querySelector('.mobile-bar');
  var kaufSchluessel = 'umi_kauf_gemeldet';
  var vonFuss = false;

  // ------------------------------------------------------------ Banner
  function einstellungen(auf) {
    wahlBox.hidden = !auf;
    mehr.setAttribute('aria-expanded', auf ? 'true' : 'false');
  }
  function bannerPositionieren() {
    var unten = '';
    if (kontaktleiste && window.getComputedStyle(kontaktleiste).display !== 'none') {
      var abstand = window.matchMedia('(min-width: 600px)').matches ? 12 : 0;
      unten = (kontaktleiste.offsetHeight + abstand) + 'px';
    }
    if (unten) box.style.setProperty('--einw-unten', unten);
    else box.style.removeProperty('--einw-unten');
  }
  function auswahlAnzeigen(w) {
    cbStatistik.checked = !!(w && w.statistik);
    cbMarketing.checked = !!(w && w.marketing);
  }
  function zeigen(mitFokus) {
    auswahlAnzeigen(api.aktuell());
    einstellungen(false);
    box.hidden = false;
    bannerPositionieren();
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

  function ablehnungenBereinigen(wahl) {
    if (!wahl.statistik) cookiesLoeschen(/^(_ga($|_)|_gid$)/);
    if (!wahl.marketing) cookiesLoeschen(/^_gcl_/);
    // Kauf-Hashes bleiben auch beim Widerruf 30 Tage zur Deduplizierung gültig.
  }

  function waehlen(statistik, marketing) {
    ablehnungenBereinigen(api.speichern({statistik: statistik, marketing: marketing}));
    schliessen();
    kaufAbgeschlossen();
  }

  function wahlAbgleichen() {
    var gespeichert = api.lesen();
    var wahl = gespeichert || {statistik: false, marketing: false};
    var bisher = api.aktuell();
    var geaendert = bisher ? bisher.statistik !== wahl.statistik || bisher.marketing !== wahl.marketing : !!gespeichert;
    if (geaendert) {
      api.anwenden(wahl);
      auswahlAnzeigen(wahl);
      kaufAbgeschlossen();
    }
    ablehnungenBereinigen(wahl);
    if (!gespeichert) {
      if (box.hidden) zeigen(false);
      else bannerPositionieren();
    } else if (!vonFuss && !box.hidden) {
      schliessen();
    }
    return geaendert;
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
  window.addEventListener('storage', function (e) {
    if (e.key === 'umi_consent' || e.key === null) wahlAbgleichen();
  });
  window.addEventListener('pageshow', function (e) {
    if (e.persisted) wahlAbgleichen();
  });
  window.addEventListener('resize', bannerPositionieren);
  if (!wahlAbgleichen()) kaufAbgeschlossen();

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

  function kaufHash(kennung) {
    var hash = 0, i;
    for (i = 0; i < kennung.length; i++) {
      hash = (hash * 31 + kennung.charCodeAt(i)) | 0;
    }
    return (hash >>> 0).toString(16);
  }

  function kaufSchonGemeldet(speicher, hash) {
    var roh = speicher.getItem(kaufSchluessel);
    var jetzt = Date.now(), ablaufgrenze = jetzt - 30 * 864e5;
    var liste;
    try { liste = JSON.parse(roh); } catch (x) {}
    if (Array.isArray(liste)) {
      liste = liste.filter(function (eintrag) {
        return eintrag && typeof eintrag.k === 'string' && /^[0-9a-f]{1,8}$/.test(eintrag.k) &&
          typeof eintrag.t === 'number' && eintrag.t >= ablaufgrenze && eintrag.t <= jetzt;
      });
    } else {
      // Alte Einzelkennungen beim nächsten Kauf als Hash übernehmen.
      liste = /^(cs_|klick-)/.test(roh) ? [{k: kaufHash(roh), t: jetzt}] : [];
    }
    liste = liste.slice(-20);
    var gemeldet = liste.some(function (eintrag) { return eintrag.k === hash; });
    if (!gemeldet) liste.push({k: hash, t: jetzt});
    var neu = JSON.stringify(liste.slice(-20));
    if (neu !== roh) {
      try { speicher.setItem(kaufSchluessel, neu); } catch (x) {
        if (!gemeldet) throw x;
      }
    }
    return gemeldet;
  }

  // Verkaufswert des Gutscheins für die Meldung: ?wert= aus der Stripe-Weiterleitung (150/300/450),
  // beim Wunschbetrag der auf unserer Seite eingegebene Betrag (umi_gutschein.b). Derselbe Betrag,
  // den die Danke-Seite in den Gutschein übernimmt; keine Bestätigung von Stripe (CoCo 10.12.2026).
  function kaufWert(info) {
    var w = null, b;
    try { w = new URLSearchParams(location.search).get('wert'); } catch (x) {}
    if (!w) w = info.w;
    if (w === 'wunsch' || w === '500') {
      b = info.w === '500' ? parseInt(info.b, 10) : NaN;
    } else {
      b = parseInt(w, 10);
    }
    return b >= 50 && b <= 10000 ? b : undefined;
  }

  // Auf der Dankeseite wiederholte Kaufmeldungen anhand der Kaufhistorie erkennen.
  function kaufAbgeschlossen() {
    if (document.body.getAttribute('data-seite') !== 'gutscheine/danke' || !api.erlaubt()) return;
    // Wie die Zahlungsbestätigung auf der Seite: nur nach echtem Kaufweg (Stripe-Rückleitung oder Kaufklick in den letzten 24 h)
    var kennung = null, info = {};
    try { kennung = new URLSearchParams(location.search).get('session_id'); } catch (x) {}
    try {
      info = JSON.parse(localStorage.getItem('umi_gutschein') || '{}') || {};
      if (!(info.t && new Date().getTime() - info.t < 864e5)) info = {};
    } catch (x) { info = {}; }
    if (!kennung && info.t) kennung = 'klick-' + info.t;
    if (!kennung) return;
    var hash = kaufHash(kennung);
    try {
      if (kaufSchonGemeldet(window.localStorage, hash)) return;
    } catch (x) {
      try {
        if (kaufSchonGemeldet(window.sessionStorage, hash)) return;
      } catch (y) {}
    }
    var wert = kaufWert(info);
    melden({event: 'gutschein_kauf_abgeschlossen', value: wert, currency: wert ? 'EUR' : undefined});
  }
})();
