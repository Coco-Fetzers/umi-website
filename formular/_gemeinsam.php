<?php
// Gemeinsame Helfer für die Formulare von umi-stuttgart.de (Info-Abend, Newsletter). UMI Stuttgart, 27.12.2026.
// Speichert nichts auf dem Server außer einem Zufallsschlüssel außerhalb von public_html (für signierte Bestätigungslinks).
// Keine Zugangsdaten in diesem Repo: Versand über PHP mail() des Webservers (steht im SPF-Eintrag von umi-stuttgart.de).

if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === '_gemeinsam.php') { http_response_code(404); exit; }

date_default_timezone_set('Europe/Berlin');
mb_internal_encoding('UTF-8');

const UMI_ABSENDER   = 'info@umi-stuttgart.de';
const UMI_INFO       = 'info@umi-stuttgart.de';
const UMI_NEWSLETTER = 'newsletter@umi-stuttgart.de';
const UMI_TELEFON    = '0711 40 79 50 02';
const UMI_DOMAIN     = 'https://umi-stuttgart.de';
const UMI_FUSS       = "UMI Stuttgart GmbH · Umweltmedizinisches Institut\nSchulze-Delitzsch-Str. 38, 70565 Stuttgart\nTelefon 0711 40 79 50 02 · info@umi-stuttgart.de · umi-stuttgart.de";
const NL_TEXTVERSION = 'NL-2026-12-27';
const NL_EINWILLIGUNG = 'Ja, ich möchte den Newsletter von UMI Stuttgart per E-Mail erhalten (Neuigkeiten aus der Praxis, Veranstaltungen und Gesundheitswissen, höchstens einmal im Monat). Die Einwilligung kann ich jederzeit widerrufen.';
const NL_GUELTIG_TAGE = 7;

function umi_feld(string $k, int $max): string {
    $v = isset($_POST[$k]) ? trim((string)$_POST[$k]) : '';
    $v = preg_replace('/[\x00-\x1F\x7F]+/u', ' ', $v);   // keine Zeilenumbrüche/Steuerzeichen (Header-Injection)
    return mb_substr($v, 0, $max);
}

function umi_ist_fetch(): bool {
    return ($_SERVER['HTTP_X_UMI_FORM'] ?? '') === '1';
}

function umi_spam(): bool {
    if (umi_feld('website', 200) !== '') return true;            // verstecktes Feld, nur Bots füllen es
    $t = (int)umi_feld('t', 20);                                   // Zeitpunkt des Seitenaufrufs (vom Skript gesetzt)
    if ($t > 0 && (time() * 1000 - $t) < 3000) return true;        // schneller als 3 Sekunden
    return false;
}

function umi_seite(string $titel, string $text, bool $ok): void {
    if (umi_ist_fetch()) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'titel' => $titel, 'html' => $text], JSON_UNESCAPED_UNICODE);
        exit;
    }
    header('Content-Type: text/html; charset=utf-8');
    $t = htmlspecialchars($titel, ENT_QUOTES, 'UTF-8');
    echo "<!DOCTYPE html><html lang=\"de\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
       . "<meta name=\"robots\" content=\"noindex\"><title>$t · UMI Stuttgart</title><link rel=\"stylesheet\" href=\"/assets/css/umi.css\"></head>"
       . "<body><main><section><div class=\"wrap narrow legal-text\"><p><a href=\"/\"><img src=\"/assets/img/favicon.svg\" alt=\"UMI Stuttgart\" width=\"48\" height=\"48\"></a></p><h1>$t</h1>$text"
       . "<p><a class=\"btn ghost\" href=\"/\">Zur Startseite</a></p></div></section></main></body></html>";
    exit;
}

function umi_b64(string $s): string { return '=?UTF-8?B?' . base64_encode($s) . '?='; }

function umi_mail(string $an, string $betreff, string $text, string $antwort_an = ''): bool {
    $kopf = 'From: ' . umi_b64('UMI Stuttgart') . ' <' . UMI_ABSENDER . ">\r\n"
          . ($antwort_an !== '' ? "Reply-To: $antwort_an\r\n" : '')
          . "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit";
    return mail($an, umi_b64($betreff), $text, $kopf, '-f' . UMI_ABSENDER);
}

// Zufallsschlüssel für signierte Links, liegt außerhalb von public_html und übersteht jeden Deploy (Ordnertausch).
function umi_schluessel(): ?string {
    $basis = dirname(rtrim($_SERVER['DOCUMENT_ROOT'] ?? __DIR__ . '/..', '/'));
    $datei = $basis . '/.umi-formular-schluessel';
    if (is_readable($datei)) {
        $s = trim((string)file_get_contents($datei));
        if (strlen($s) >= 32) return $s;
    }
    $s = bin2hex(random_bytes(32));
    if (@file_put_contents($datei, $s, LOCK_EX) === false) return null;
    @chmod($datei, 0600);
    return $s;
}

function umi_b64url(string $s): string { return rtrim(strtr(base64_encode($s), '+/', '-_'), '='); }
function umi_b64url_dec(string $s): string { return (string)base64_decode(strtr($s, '-_', '+/')); }

// Bestätigungslink für den Newsletter (Double-Opt-in): Daten + Zeit, mit HMAC signiert, nichts wird gespeichert.
function nl_link(array $daten): ?string {
    $k = umi_schluessel();
    if ($k === null) return null;
    $daten['z'] = time();
    $daten['v'] = NL_TEXTVERSION;
    $p = umi_b64url(json_encode($daten, JSON_UNESCAPED_UNICODE));
    $sig = umi_b64url(hash_hmac('sha256', $p, $k, true));
    return UMI_DOMAIN . '/formular/newsletter-bestaetigen.php?d=' . $p . '&s=' . $sig;
}

function nl_pruefen(string $p, string $sig): ?array {
    $k = umi_schluessel();
    if ($k === null || $p === '' || $sig === '') return null;
    if (!hash_equals(umi_b64url(hash_hmac('sha256', $p, $k, true)), $sig)) return null;
    $d = json_decode(umi_b64url_dec($p), true);
    if (!is_array($d) || empty($d['e']) || empty($d['z'])) return null;
    if (time() - (int)$d['z'] > NL_GUELTIG_TAGE * 86400) return ['abgelaufen' => true] + $d;
    return $d;
}

function nl_bestaetigungstext(string $link): string {
    return "Sie möchten den Newsletter von UMI Stuttgart erhalten. Bitte öffnen Sie diesen Link und klicken Sie dort auf „Anmeldung bestätigen“:\n\n$link\n\n"
         . "Erst dann sind Sie angemeldet. Ohne Bestätigung bekommen Sie keinen Newsletter und wir speichern Ihre Anmeldung nicht. "
         . "Der Link gilt " . NL_GUELTIG_TAGE . " Tage. Abmelden können Sie sich jederzeit über den Link in jedem Newsletter "
         . "oder mit einer kurzen Antwort „Abmelden“.";
}
