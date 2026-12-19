#!/usr/bin/env bash
# UMI Stuttgart: Deploy des statischen Builds auf das Host-Europe-cPanel-Paket per SFTP.
# Anleitung: _deploy/DEPLOY.md
#
# Ablauf: frischer Stand von origin -> build.py --live -> Prüfungen -> Upload nach public_html_neu_<zeit>
#         -> Ordnertausch (public_html -> public_html_alt_<zeit>, neu -> public_html) -> Abruftest.
#
#   _deploy/deploy.sh                 Deploy des Haupt-Branches
#   _deploy/deploy.sh --test          zusätzlich "noindex" für alle Seiten (nur vor dem Livegang)
#   _deploy/deploy.sh --ref <ref>     anderen Git-Stand deployen
#   _deploy/deploy.sh --trocken       nur bauen und prüfen, nichts hochladen
#   _deploy/deploy.sh --zurueck       vorherigen Stand zurückholen
#
# Zugangsdaten stehen NICHT im Repo (Repo ist öffentlich), sondern in ~/.config/umi-deploy.env:
#   UMI_SFTP_HOST=...   UMI_SFTP_USER=...   UMI_SFTP_KEY=~/.ssh/umi_deploy
#   UMI_PRUEF_URL=https://umi-stuttgart.de   (vor dem Livegang: die vorläufige Adresse)
set -euo pipefail

CONF=${UMI_DEPLOY_CONF:-$HOME/.config/umi-deploy.env}
[[ -f $CONF ]] || { echo "Fehlt: $CONF (siehe _deploy/DEPLOY.md)"; exit 2; }
# shellcheck disable=SC1090
_PRUEF_ENV=${UMI_PRUEF_URL:-}
source "$CONF"
[[ -n $_PRUEF_ENV ]] && UMI_PRUEF_URL=$_PRUEF_ENV
: "${UMI_SFTP_HOST:?in $CONF setzen}" "${UMI_SFTP_USER:?in $CONF setzen}"
KEY=${UMI_SFTP_KEY:-$HOME/.ssh/umi_deploy}; KEY=${KEY/#\~/$HOME}
PRUEF_URL=${UMI_PRUEF_URL:-https://umi-stuttgart.de}
REPO=$(cd "$(dirname "$0")/.." && pwd)
REF=origin/claude/project-thread-mnudy0
TEST=0; ZURUECK=0; TROCKEN=0
while [[ $# -gt 0 ]]; do case $1 in
  --test) TEST=1;; --zurueck) ZURUECK=1;; --trocken) TROCKEN=1;; --ref) REF=$2; shift;;
  -h|--help) sed -n '2,18p' "$0"; exit 0;;
  *) echo "Unbekannte Option: $1"; exit 2;; esac; shift; done

sftp_run() {
  sftp -q -i "$KEY" -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -b - \
    "$UMI_SFTP_USER@$UMI_SFTP_HOST" 2> >(grep -viE 'quantum|vulnerable|upgraded|openssh.com/pq' >&2)
}
TS=$(date +%Y%m%d-%H%M%S)

if (( ZURUECK )); then
  ALT=$(echo 'ls -1' | sftp_run | sed 's#^\./##' | grep -E '^public_html_alt_' | sort | tail -1 || true)
  [[ -n $ALT ]] || { echo "Kein vorheriger Stand (public_html_alt_*) auf dem Server."; exit 1; }
  echo "Hole $ALT zurück ..."
  printf 'rename public_html public_html_verworfen_%s\nrename %s public_html\n' "$TS" "$ALT" | sftp_run >/dev/null
  echo "Fertig. Der verworfene Stand liegt in public_html_verworfen_$TS."; exit 0
fi

# Python >= 3.12 finden
PY=""
for p in python3.14 python3.13 python3.12 python3; do
  if command -v $p >/dev/null && $p -c 'import sys; sys.exit(sys.version_info < (3,12))' 2>/dev/null; then PY=$(command -v $p); break; fi
done
[[ -z $PY ]] && for p in "$HOME"/.local/share/uv/python/cpython-3.1[2-9]*/bin/python3; do [[ -x $p ]] && PY=$p; done
[[ -n $PY ]] || { echo "Python 3.12 oder neuer fehlt (z. B. 'brew install python' oder 'uv python install 3.13')."; exit 2; }

# 1. Frischer Stand
git -C "$REPO" fetch -q origin
SHA=$(git -C "$REPO" rev-parse --short "$REF")
W=$(mktemp -d "${TMPDIR:-/tmp}/umi-deploy-$SHA-XXXX")
trap 'rm -rf "$W" "$W.live" "$W.antwort"' EXIT
chmod 755 "$W"   # mktemp legt 700 an; der Webserver muss den Ordner lesen dürfen
git -C "$REPO" archive "$REF" | tar -x -C "$W"
echo "Stand: $SHA – $(git -C "$REPO" log -1 --format='%ci %s' "$REF")"

# 2. Bauen
( cd "$W" && PYTHONDONTWRITEBYTECODE=1 "$PY" _quelle/build.py --live )
cd "$W"
cp 404.html 404.shtml   # Der Server ignoriert ErrorDocument und nimmt fest 404.shtml
# Alles entfernen, was nicht auf den Webserver gehört
rm -rf _quelle _deploy .github .gitignore .nojekyll
find . -maxdepth 1 -type f \( -name '*.md' -o -name '*.zip' \) -delete
(( TEST )) && printf '\n# Testphase: nicht indexieren\nHeader set X-Robots-Tag "noindex, nofollow"\n' >> .htaccess

# 3. Prüfungen
fehler=0
n=$( (grep -rl 'buy.stripe.com/test_' --include='*.html' --include='*.js' . || true) | wc -l | tr -d ' ')
(( n == 0 )) || { echo "FEHLER: Stripe-Testlinks in $n Dateien"; fehler=1; }
erlaubt='^\./(leistungen|gutscheine/danke|gutscheine/wunschbetrag|medizin/apherese-programm|inuspherese-lp|longevity/apherese-reset|hyperthermie|alzheimer-demenz_lp|[a-z][a-z]/vouchers/custom-amount)/index\.html$|^\./404\.html$'
ni=$( (grep -rl 'name="robots" content="noindex' --include='*.html' . || true) | grep -vE "$erlaubt" || true)
[[ -z $ni ]] || { echo "FEHLER: unerwartet auf noindex:"; echo "$ni"; fehler=1; }
grep -q 'https://umi-stuttgart.de/' sitemap.xml || { echo "FEHLER: sitemap.xml ohne Live-Domain"; fehler=1; }
if grep -qE '^Disallow: /\s*$' robots.txt; then echo "FEHLER: robots.txt sperrt alles"; fehler=1; fi
for f in index.html .htaccess 404.shtml sitemap.xml; do [[ -f $f ]] || { echo "FEHLER: $f fehlt"; fehler=1; }; done
(( fehler == 0 )) || { echo "Abbruch, nichts hochgeladen."; exit 1; }
echo "Prüfungen ok: $(find . -name '*.html' | wc -l | tr -d ' ') HTML-Dateien, $(find assets -type f | wc -l | tr -d ' ') Assets."
# IndexNow (Bing u. a.): Seiten finden, die neu sind oder sich gegenüber dem Live-Stand geändert haben.
# Der Schlüssel ist öffentlich (liegt als <schlüssel>.txt im Root), also kein Geheimnis.
# Vergleich über eine Prüfsummenliste (indexnow-stand.txt), die mit hochgeladen wird: nur ein Abruf statt einer je Seite.
INDEXNOW_KEY=$(ls | grep -E '^[0-9a-f]{32}\.txt$' | head -1 | sed 's#\.txt$##' || true)
INDEXNOW_URLS=()
"$PY" - > indexnow-stand.txt <<'PYEOF'
import hashlib, re, os
for u in re.findall(r"<loc>([^<]+)</loc>", open("sitemap.xml", encoding="utf-8").read()):
    f = "./" + u.split("://", 1)[1].split("/", 1)[1] + "index.html"
    if os.path.isfile(f):
        print(hashlib.md5(open(f, "rb").read()).hexdigest(), u)
PYEOF
if [[ -n $INDEXNOW_KEY && $PRUEF_URL == https://umi-stuttgart.de ]]; then
  if curl -sfk --max-time 20 -o "$W.live" "$PRUEF_URL/indexnow-stand.txt"; then
    while IFS= read -r u; do INDEXNOW_URLS+=("$u"); done < <(grep -vxFf "$W.live" indexnow-stand.txt | cut -d' ' -f2 || true)
    echo "IndexNow: ${#INDEXNOW_URLS[@]} neue oder geänderte Seiten."
  else
    echo "IndexNow: noch keine Prüfsummenliste live, diesmal keine Meldung."
  fi
fi
(( TROCKEN )) && { echo "Trockenlauf: nichts hochgeladen."; exit 0; }

# 4. Upload in neuen Ordner, dann Tausch
NEU=public_html_neu_$TS
echo "Lade hoch (dauert einige Minuten) ..."
{ echo "mkdir $NEU"; echo "put -r . $NEU"; echo "chmod 755 $NEU"; } | sftp_run >/dev/null
printf 'rename public_html public_html_alt_%s\nrename %s public_html\n' "$TS" "$NEU" | sftp_run >/dev/null
echo "Live getauscht. Vorheriger Stand: public_html_alt_$TS"

# 5. Abruftest
sleep 2
f=0
while IFS= read -r p; do
  c=$(curl -sk -o /dev/null -w '%{http_code}' "$PRUEF_URL/$p")
  [[ $c == 200 || $c == 301 ]] || { echo "  $c /$p"; f=$((f+1)); }
done < <(find . -name index.html | sed 's#^\./##;s#index\.html$##')
echo "Abruftest gegen $PRUEF_URL: $f Fehler."
if (( f > 0 )); then
  echo "ACHTUNG: Seiten fehlerhaft. Hole automatisch den vorherigen Stand zurück ..."
  printf 'rename public_html public_html_verworfen_%s\nrename public_html_alt_%s public_html\n' "$TS" "$TS" | sftp_run >/dev/null
  echo "Zurückgeholt: public_html_alt_$TS ist wieder live, der fehlerhafte Stand liegt in public_html_verworfen_$TS."
  exit 1
fi
# IndexNow-Meldung (Fehler hier brechen den Deploy nicht ab)
if (( ${#INDEXNOW_URLS[@]} > 0 )); then
  body=$(printf '%s\n' "${INDEXNOW_URLS[@]}" | "$PY" -c 'import json,sys; print(json.dumps({"host":"umi-stuttgart.de","key":sys.argv[1],"keyLocation":"https://umi-stuttgart.de/"+sys.argv[1]+".txt","urlList":[l.strip() for l in sys.stdin if l.strip()][:10000]}))' "$INDEXNOW_KEY")
  c=$(curl -s -o "$W.antwort" -w '%{http_code}' --max-time 30 -H 'Content-Type: application/json; charset=utf-8' -d "$body" https://api.indexnow.org/indexnow || true)
  [[ $c == 200 || $c == 202 ]] || head -c 500 "$W.antwort" 2>/dev/null || true
  echo "IndexNow gemeldet: ${#INDEXNOW_URLS[@]} Seiten, Antwort $c (200/202 = ok)."
  printf '  %s\n' "${INDEXNOW_URLS[@]}" | head -40
fi
echo "Deploy $SHA fertig."
