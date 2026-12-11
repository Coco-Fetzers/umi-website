# UMI Stuttgart – Website

Neue, statische Website für [umi-stuttgart.de](https://umi-stuttgart.de): reines HTML, CSS und etwas JavaScript, ohne WordPress und ohne Build-Zwang. Alle Links sind relativ, die Seite läuft deshalb auf GitHub Pages (Vorschau) genauso wie später auf dem Webspace bei Host Europe.

## Aufbau

| Ordner / Datei | Inhalt |
| --- | --- |
| `index.html`, `medizin/`, `longevity/`, `gutscheine/` … | die fertigen Seiten, eine `index.html` je Adresse. Die alten Adressen (z. B. `/inuspherese-zentrum-stuttgart/`) bleiben gleich. |
| `assets/` | Schriften (Hanken Grotesk, Cormorant Garamond, selbst gehostet), Farben und Layout (`css/umi.css`), Bilder, Skript |
| `_quelle/` | Werkzeug, das die Seiten erzeugt. Wird **nicht** auf den Server hochgeladen. |
| `_deploy/` | Deploy-Skript und Anleitung (`DEPLOY.md`). Wird **nicht** hochgeladen. |
| `_quelle/config.py` | **Preise, Doctolib-Link, Gutschein-Shop, Kontakt, Öffnungszeiten** an einer Stelle |
| `_quelle/seiten_*.py` | Texte der Seiten (Dach, Medizin, Longevity) |
| `.htaccess` | Weiterleitungen (301) und Einstellungen für den Apache-Server bei Host Europe |
| `robots.txt`, `sitemap.xml`, `llms.txt`, `404.html` | für Suchmaschinen und KI-Suchen |

## Preise oder Links ändern

1. In `_quelle/config.py` den Wert eintragen, z. B. `"longevity_check": "449 €",`. Steht dort `None`, zeigt die Seite den Platzhalter „ab … €“.
2. Im Hauptordner `python3 _quelle/build.py` ausführen (nur Python 3, keine weiteren Pakete).
3. Änderungen committen.

## Weitere Sprachen (Englisch unter `/en/`)

- Die deutschen Seiten sind die Quelle. `_quelle/sprachen.py` erzeugt aus jeder übersetzten deutschen Seite die Sprachfassung, Layout, Bilder, Preise und Links bleiben dadurch gleich.
- Texte: `_quelle/uebersetzung_en.txt` (Zeilenpaare `DE:` / `EN:`, Beträge als `{€}`). Seiten, Adressen, Titel, Menü und Fuß: `_quelle/sprache_en.py`.
- Ändert sich ein deutscher Text, bleibt der Baustein auf Englisch deutsch und der Build meldet ihn. Liste: `python3 _quelle/build.py --fehlend en`.
- Live erscheint eine Sprache erst, wenn sie in `config.SPRACHEN_LIVE` steht (nach Freigabe). In der Vorschau sind alle Sprachen sichtbar.
- Neue Sprache: `sprache_xx.py` und `uebersetzung_xx.txt` nach dem Muster anlegen, in `sprachen.SPRACHEN` eintragen.

## Vorschau und Veröffentlichung

- **Vorschau** (Standard): `python3 _quelle/build.py`. Jede Seite trägt `noindex`, `robots.txt` sperrt alle Suchmaschinen, oben steht ein Vorschau-Hinweis. So macht die Vorschau der alten Seite keine Konkurrenz.
- **Livegang / Deploy**: `_deploy/deploy.sh` baut den Haupt-Branch mit `--live`, prüft ihn und lädt ihn per SFTP in das cPanel-Paket bei Host Europe (Rücksprung mit `--zurueck`). Einrichtung und Ablauf: [`_deploy/DEPLOY.md`](_deploy/DEPLOY.md). Nicht von Hand in den Webspace laden.

## Vor dem Livegang offen

- Preise nach Freigabe in `config.py` eintragen
- Link zum Gutschein-Shop in `config.py` (`GUTSCHEIN_SHOP`)
- Doctolib: ein Profil für alle Knöpfe bestätigen
- Fotos der Räume und fehlende Teamfotos ergänzen
- Impressum, Datenschutz und Gutscheinbedingungen rechtlich prüfen lassen
- Conversion-Tracking (noch nicht live): Klicks auf Doctolib, Telefon und Mail als GA4-Ereignisse, mit Google Ads verknüpft; dazu Cookie-Banner mit Consent Mode v2 und Datenschutz ergänzen
- **301-Weiterleitungen prüfen** (stehen in `.htaccess`, gepflegt in `config.WEITERLEITUNGEN`): Die laufenden Google-Ads-Anzeigen zeigen auf `/inuspherese-lp` und `/hyperthermie`. Direkt nach dem Upload beide Adressen mit und ohne Schrägstrich aufrufen und prüfen, dass sie per 301 auf `/inuspherese-zentrum-stuttgart/` bzw. `/ganzkoerperhyperthermie/` gehen. Danach in Google Ads die Ziel-URLs auf die neuen Adressen umstellen.
