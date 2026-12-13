<?php
// Widerrufsfunktion nach § 356a BGB (UMI Stuttgart, 10.12.2026).
// Nimmt das Formular von /widerruf/ entgegen, schickt den Widerruf an die Verwaltung
// und dem Verbraucher sofort eine Eingangsbestätigung mit Inhalt, Datum und Uhrzeit (§ 356a Abs. 4 BGB).
// Aktivieren: in _quelle/config.py WIDERRUF_ENDPOINT = "widerruf/senden.php" setzen und neu bauen.
// Voraussetzung: PHP mit funktionierendem mail() auf dem Webspace, Absender-Adresse existiert.

date_default_timezone_set('Europe/Berlin');
const EMPFAENGER = 'verwaltung@umi-stuttgart.de';
const ABSENDER   = 'verwaltung@umi-stuttgart.de';

function feld($k, $max) {
    $v = isset($_POST[$k]) ? trim((string)$_POST[$k]) : '';
    $v = str_replace(["\r", "\n"], ' ', $v);
    return mb_substr($v, 0, $max);
}
function seite($titel, $text) {
    header('Content-Type: text/html; charset=utf-8');
    $t = htmlspecialchars($titel, ENT_QUOTES, 'UTF-8');
    echo "<!DOCTYPE html><html lang=\"de\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
       . "<meta name=\"robots\" content=\"noindex\"><title>$t · UMI Stuttgart</title><link rel=\"stylesheet\" href=\"../assets/css/umi.css\"></head>"
       . "<body><main><section><div class=\"wrap narrow legal-text\"><h1>$t</h1>$text"
       . "<p><a class=\"btn ghost\" href=\"../\">Zur Startseite</a></p></div></section></main></body></html>";
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: ./'); exit; }

$name      = feld('name', 120);
$vertrag   = feld('vertrag', 200);
$email     = feld('email', 200);
$nachricht = isset($_POST['nachricht']) ? mb_substr(trim((string)$_POST['nachricht']), 0, 1000) : '';

if ($name === '' || $vertrag === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    seite('Angaben unvollständig', '<p>Bitte geben Sie Ihren Namen, den Kauf und eine gültige E-Mail-Adresse an.</p><p><a href="./">Zurück zum Formular</a></p>');
}

$zeit = date('d.m.Y, H:i') . ' Uhr';
$inhalt = "Hiermit widerrufe ich den von mir abgeschlossenen Vertrag über den Kauf des folgenden Wertgutscheins.\n\n"
        . "Name: $name\nVertrag (Gutscheinnummer, Kaufdatum oder Betrag): $vertrag\nE-Mail für die Eingangsbestätigung: $email\n"
        . ($nachricht !== '' ? "Nachricht: $nachricht\n" : '')
        . "\nEingegangen über umi-stuttgart.de/widerruf am $zeit";

$kopf = "From: UMI Stuttgart <" . ABSENDER . ">\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit";
$betreff_intern = '=?UTF-8?B?' . base64_encode("Widerruf Gutscheinkauf – $name") . '?=';
$betreff_kunde  = '=?UTF-8?B?' . base64_encode('Eingangsbestätigung Ihres Widerrufs – UMI Stuttgart') . '?=';

$ok1 = mail(EMPFAENGER, $betreff_intern, $inhalt, $kopf . "\r\nReply-To: $email");
$ok2 = mail($email, $betreff_kunde,
    "Guten Tag $name,\n\nwir bestätigen den Eingang Ihres Widerrufs am $zeit.\n\nInhalt Ihres Widerrufs:\n\n$inhalt\n\n"
    . "Den Betrag erstatten wir über dasselbe Zahlungsmittel, spätestens innerhalb von 14 Tagen.\n\n"
    . "Mit freundlichen Grüßen\nUMI Stuttgart GmbH\nSchulze-Delitzsch-Str. 38, 70565 Stuttgart\nTelefon 0711 40 79 50 02",
    $kopf);

if ($ok1 && $ok2) {
    seite('Widerruf eingegangen', '<p>Vielen Dank. Ihr Widerruf ist am ' . htmlspecialchars($zeit) . ' bei uns eingegangen. '
        . 'Die Eingangsbestätigung haben wir an ' . htmlspecialchars($email) . ' geschickt.</p>');
}
seite('Senden fehlgeschlagen', '<p>Ihr Widerruf konnte gerade nicht automatisch gesendet werden. Bitte schicken Sie ihn per E-Mail an '
    . '<a href="mailto:' . EMPFAENGER . '">' . EMPFAENGER . '</a> oder rufen Sie uns an: 0711 40 79 50 02.</p>');
