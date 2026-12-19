# Website live stellen (Deploy)

Die Website liegt bei Host Europe in einem cPanel-WebHosting-Paket.

## Der einfache Weg: Knopf auf GitHub (empfohlen)

Kein Python, kein Schlüssel, nichts auf dem eigenen Rechner nötig. Du brauchst nur Schreibrecht am Repo.

1. Auf GitHub das Repo öffnen, oben auf **Actions** klicken.
2. Links **Website deployen** wählen, rechts **Run workflow**.
3. Bei „Was soll passieren?“ wählen:
   - **deployen**: aktuellen Stand des Haupt-Branches live stellen,
   - **trockenlauf**: nur bauen und prüfen, nichts hochladen,
   - **zurueck**: vorherigen Stand wiederherstellen.
4. Grün **Run workflow** klicken. Nach etwa 5 Minuten zeigt ein grüner Haken: fertig. Rot: Lauf anklicken, die Meldung steht im Schritt „Ausführen“.

Dahinter läuft dasselbe Skript wie unten, mit denselben Prüfungen. Die Zugangsdaten liegen als verschlüsselte Secrets im Repo (Settings > Secrets and variables > Actions): `UMI_SFTP_KEY` (privater Schlüssel „umi_deploy_github“), `UMI_SFTP_KNOWN_HOSTS` (Fingerabdruck des Servers), `UMI_DEPLOY_ENV` (Server und Benutzer). Den Schlüssel sperrt man bei Bedarf in cPanel unter SSH Access > Manage Keys > umi_deploy_github > Deauthorize.

## Vom eigenen Rechner (für Entwickler)

Hochgeladen wird mit einem Befehl:

```
_deploy/deploy.sh
```

Das Skript holt den aktuellen Stand des Haupt-Branches `claude/project-thread-mnudy0` von GitHub. Ungespeicherte oder nicht gepushte Änderungen auf deinem Rechner gehen **nicht** mit. Erst pushen, dann deployen.

## Was das Skript macht

1. **Bauen:** frischen Stand von GitHub holen und mit `build.py --live` bauen. Damit sind Google-Sperre und Vorschau-Hinweise raus.
2. **Prüfen.** Bei einem Fehler bricht das Skript ab, bevor etwas hochgeladen wird. Geprüft wird:
   - kein Stripe-Testlink,
   - keine normale Seite auf „noindex“,
   - Sitemap und robots.txt korrekt,
   - Pflichtdateien vorhanden.
3. **Hochladen:** per SFTP (verschlüsselt, mit Schlüssel statt Passwort) in einen neuen Ordner.
4. **Tauschen:** Der neue Ordner wird in einem Schritt zur Live-Website. Besucher sehen nie eine halb hochgeladene Seite. Der vorherige Stand bleibt als `public_html_alt_<Datum-Zeit>` liegen.
5. **Abrufen:** Jede Seite wird einmal abgerufen. Bei Fehlern meldet das Skript, wie man zurückspringt.
6. **IndexNow:** Seiten aus der Sitemap, die neu sind oder sich gegenüber dem bisherigen Live-Stand geändert haben, werden an IndexNow gemeldet (Bing, Yandex u. a.; Google nutzt IndexNow nicht). Verglichen wird über die mit hochgeladene Prüfsummenliste `indexnow-stand.txt` (ein Abruf). Der Schlüssel liegt als `<32 Zeichen>.txt` im Root und ist absichtlich öffentlich. Ein Fehler bei der Meldung bricht den Deploy nicht ab.

Ein Deploy dauert etwa 4 bis 5 Minuten, fast nur für den Upload.

## Befehle

| Befehl | Wirkung |
| --- | --- |
| `_deploy/deploy.sh` | Haupt-Branch live stellen |
| `_deploy/deploy.sh --trocken` | nur bauen und prüfen, nichts hochladen. Gut, um vorab Fehler zu finden. |
| `_deploy/deploy.sh --zurueck` | vorherigen Stand in Sekunden wiederherstellen |
| `_deploy/deploy.sh --ref <commit>` | einen bestimmten älteren Stand live stellen |
| `_deploy/deploy.sh --test` | wie normal, aber alle Seiten für Google gesperrt. Nur für Tests vor dem Livegang. |

## Einmalige Einrichtung pro Person

Du brauchst einen Mac oder Linux-Rechner mit `git`, `sftp` und `curl` (sind auf dem Mac vorhanden) und **Python 3.12 oder neuer** (`brew install python` oder `uv python install 3.13`).

**1. Repo klonen**, falls noch nicht geschehen:

```
git clone https://github.com/Coco-Fetzers/umi-website.git
cd umi-website
```

**2. Eigenen Schlüssel erzeugen.** Jede Person hat ihren eigenen Schlüssel, damit man ihn einzeln wieder entziehen kann:

```
ssh-keygen -t ed25519 -N '' -C 'umi-deploy-VORNAME' -f ~/.ssh/umi_deploy
cat ~/.ssh/umi_deploy.pub
```

Die ausgegebene Zeile (beginnt mit `ssh-ed25519`) ist der **öffentliche** Teil. Den schickst du an jemanden mit cPanel-Zugang. Die Datei `~/.ssh/umi_deploy` ohne `.pub` ist geheim und verlässt deinen Rechner nie.

**3. Schlüssel freischalten** (macht jemand mit Zugang zum Host-Europe-KIS):

1. KIS → Produktverwaltung → cPanel WebHosting → „cPanel-Login“.
2. Im cPanel „SSH Access“ öffnen → „Manage SSH Keys“ → „Import Key“.
3. Namen vergeben, z. B. `umi_deploy_vorname`, und den öffentlichen Schlüssel einfügen. Das Feld für den privaten Schlüssel bleibt leer.
4. In der Liste der öffentlichen Schlüssel beim neuen Schlüssel auf „Manage“ → „Authorize“ klicken.

**4. Zugangsdatei anlegen.** Die Datei liegt bewusst nicht im Repo, weil das Repo öffentlich ist. Die Werte bekommst du von Patric:

```
mkdir -p ~/.config
cat > ~/.config/umi-deploy.env <<'EOF'
UMI_SFTP_HOST=<Server-IP>
UMI_SFTP_USER=<cPanel-Benutzer>
UMI_SFTP_KEY=~/.ssh/umi_deploy
UMI_PRUEF_URL=https://umi-stuttgart.de
EOF
chmod 600 ~/.config/umi-deploy.env
```

**5. Testen:** Wenn `_deploy/deploy.sh --trocken` mit „Prüfungen ok“ endet, ist alles eingerichtet.

## Typischer Ablauf

1. Änderung in `_quelle/` machen, bauen, Vorschau auf GitHub Pages prüfen, pushen.
2. `_deploy/deploy.sh --trocken` → „Prüfungen ok“?
3. `_deploy/deploy.sh` → „Deploy … fertig.“
4. Die geänderte Seite auf umi-stuttgart.de im Browser ansehen.

Wenn etwas kaputt aussieht: `_deploy/deploy.sh --zurueck` ausführen, dann in Ruhe suchen.

## Gut zu wissen

- **Kein Kommandozeilen-Zugang:** Das Paket erlaubt nur SFTP, keinen Kommandozeilen-Zugang per SSH. Deshalb Upload und Ordnertausch statt `rsync`. Die Meldung „Shell access is not enabled“ beim `ssh`-Login ist normal.
- **Fehlerseite:** Der Server zeigt für unbekannte Adressen fest die Datei `404.shtml` und ignoriert die Angabe in `.htaccess`. Das Skript kopiert deshalb `404.html` nach `404.shtml`.
- **`.htaccess` wirkt:** Weiterleitungen, https-Zwang und Cache-Regeln laufen über `.htaccess`, erzeugt aus `config.WEITERLEITUNGEN`.
- **Alte Stände aufräumen:** Jeder Deploy lässt einen Ordner `public_html_alt_*` im Home-Verzeichnis liegen. Gelegentlich im cPanel-Dateimanager die ältesten löschen, die letzten zwei bis drei behalten.
- **Mail-Formulare (PHP):** `widerruf/senden.php` verschickt Mails über den Webserver. Bevor ein solches Formular eingeschaltet wird, die Zustellung an eine externe Adresse und an `verwaltung@` testen.
- **Zugang entziehen:** im cPanel unter „SSH Access“ den Schlüssel der Person auf „Deauthorize“ setzen oder löschen.
