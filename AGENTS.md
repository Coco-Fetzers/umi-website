# Hinweise für Agents (Claude Code, Codex & Co.)

Website von UMI Stuttgart, statisch gebaut aus `_quelle/` (siehe README.md). Live auf https://umi-stuttgart.de (Host Europe, cPanel).

## Deploy: nur über GitHub Actions

- Nur deployen, wenn der Mensch es in dieser Sitzung ausdrücklich freigegeben hat.
- Vorher committen und pushen. Deployt wird immer der Stand von `origin/claude/project-thread-mnudy0`, nicht dein lokaler Ordner.
- Auslösen:
  ```
  gh workflow run deploy.yml -R Coco-Fetzers/umi-website -f aktion=deployen
  ```
  Andere Werte für `aktion`: `trockenlauf (nur bauen und prüfen)` und `zurueck (vorherigen Stand wiederherstellen)`.
- Verfolgen und Ergebnis melden:
  ```
  gh run list -R Coco-Fetzers/umi-website --workflow deploy.yml -L 1
  gh run watch <id> -R Coco-Fetzers/umi-website --exit-status
  ```
- Schlägt der Abruftest fehl, holt das Skript automatisch den vorherigen Stand zurück. Trotzdem danach https://umi-stuttgart.de/ prüfen und dem Menschen berichten.
- Voraussetzung: Schreibrecht am Repo und angemeldetes `gh`.

## Verboten

- Zugangsdaten, Schlüssel oder Server-Daten ins Repo schreiben (das Repo ist öffentlich).
- Dateien per Hand in den Webspace laden oder dort ändern.
- DNS, E-Mail (MX, SPF, DKIM) oder Hosting-Einstellungen anfassen.

Details für Menschen: `_deploy/DEPLOY.md`.
