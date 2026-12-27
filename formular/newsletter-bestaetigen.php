<?php
// Bestätigungsklick für den Newsletter (Double-Opt-in, UMI Stuttgart 27.12.2026).
// Prüft den signierten Link und meldet die bestätigte Anmeldung als Nachweis an newsletter@ (Datum, Uhrzeit, Textversion, IP).
require __DIR__ . '/_gemeinsam.php';

// Der Link öffnet erst eine Seite mit Knopf; bestätigt wird per Klick (POST). So bestätigen Virenscanner,
// die Links in E-Mails vorab aufrufen, nicht versehentlich.
$p_d = (string)($_POST['d'] ?? $_GET['d'] ?? '');
$p_s = (string)($_POST['s'] ?? $_GET['s'] ?? '');
$d = nl_pruefen($p_d, $p_s);
if ($d === null) {
    umi_seite('Link ungültig', '<p>Dieser Bestätigungslink ist ungültig. Bitte melden Sie sich <a href="/newsletter/">noch einmal an</a>.</p>', false);
}
if (!empty($d['abgelaufen'])) {
    umi_seite('Link abgelaufen', '<p>Der Bestätigungslink ist älter als ' . NL_GUELTIG_TAGE . ' Tage. Bitte melden Sie sich <a href="/newsletter/">noch einmal an</a>.</p>', false);
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    $h = fn($v) => htmlspecialchars($v, ENT_QUOTES, 'UTF-8');
    umi_seite('Newsletter-Anmeldung bestätigen', '<p>Bitte bestätigen Sie, dass Sie den Newsletter von UMI Stuttgart an <b>' . $h((string)$d['e']) . '</b> erhalten möchten.</p>'
        . '<p class="small">' . $h(NL_EINWILLIGUNG) . '</p>'
        . '<form method="post" action="newsletter-bestaetigen.php"><input type="hidden" name="d" value="' . $h($p_d) . '"><input type="hidden" name="s" value="' . $h($p_s) . '">'
        . '<button class="btn" type="submit">Anmeldung bestätigen</button></form>', true);
}

$email = (string)$d['e'];
$name  = trim(($d['vn'] ?? '') . ' ' . ($d['nn'] ?? ''));
$zeit  = date('d.m.Y, H:i:s') . ' Uhr';
$text  = "Newsletter-Anmeldung BESTÄTIGT (Double-Opt-in)\n\n"
       . "E-Mail: $email\nVorname: " . ($d['vn'] ?? '') . "\nNachname: " . ($d['nn'] ?? '') . "\nQuelle: " . ($d['q'] ?? 'Website') . "\n"
       . "Angemeldet am: " . date('d.m.Y, H:i:s', (int)$d['z']) . " Uhr\nBestätigt am: $zeit\n"
       . "IP beim Bestätigen: " . ($_SERVER['REMOTE_ADDR'] ?? '') . "\nTextversion: " . ($d['v'] ?? '') . "\n"
       . "Einwilligungstext: " . NL_EINWILLIGUNG . "\n\nBitte ins Newsletter-Register übernehmen (Status aktiv). Diese Mail ist der Nachweis, bitte aufheben.";
// Mehrfachklicks erzeugen mehrere gleiche Meldungen; das ist unschädlich (Register prüft E-Mail).
$ok = umi_mail(UMI_NEWSLETTER, 'Newsletter bestätigt – ' . ($name !== '' ? "$name, " : '') . $email, $text, $email);

if ($ok) {
    umi_seite('Danke, Sie sind angemeldet', '<p>Ihre Anmeldung zum Newsletter von UMI Stuttgart ist bestätigt. Abmelden können Sie sich jederzeit über den Link in jedem Newsletter.</p>', true);
}
umi_seite('Bestätigung fehlgeschlagen', '<p>Ihre Bestätigung konnte gerade nicht gespeichert werden. Bitte klicken Sie den Link später noch einmal an.</p>', false);
