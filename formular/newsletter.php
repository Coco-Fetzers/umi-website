<?php
// Allgemeine Newsletter-Anmeldung (UMI Stuttgart, CoCo 27.12.2026): E-Mail Pflicht, Name freiwillig.
// Schickt nur die Bestätigungsmail (Double-Opt-in). Angemeldet ist erst, wer den Link klickt (newsletter-bestaetigen.php).
require __DIR__ . '/_gemeinsam.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: /newsletter/'); exit; }
if (umi_spam()) umi_seite('Fast geschafft', '<p>Bitte bestätigen Sie Ihre Anmeldung über den Link in der E-Mail.</p>', true);

$email   = umi_feld('email', 200);
$vorname = umi_feld('vorname', 80);
$nachname= umi_feld('nachname', 80);
$quelle  = umi_feld('quelle', 60) ?: 'Website';
$quelle  = preg_replace('/[^\p{L}\p{N} .\-\/]/u', '', $quelle);
$einw    = umi_feld('einwilligung', 5) === 'ja';
$test    = umi_feld('test', 10) === '1';

if (!filter_var($email, FILTER_VALIDATE_EMAIL) || !$einw) {
    umi_seite('Angaben unvollständig', '<p>Bitte geben Sie eine gültige E-Mail-Adresse an und setzen Sie das Häkchen bei der Einwilligung.</p>'
        . '<p><a href="/newsletter/">Zurück zur Anmeldung</a></p>', false);
}

$link = nl_link(['e' => $email, 'vn' => $vorname, 'nn' => $nachname, 'q' => $quelle]);
if ($link === null) {
    umi_seite('Anmeldung gerade nicht möglich', '<p>Bitte versuchen Sie es später noch einmal oder schreiben Sie an <a href="mailto:' . UMI_NEWSLETTER . '">'
        . UMI_NEWSLETTER . '</a>.</p>', false);
}
$anrede = trim("$vorname $nachname");
$text = 'Guten Tag' . ($anrede !== '' ? " $anrede" : '') . ",\n\n" . nl_bestaetigungstext($link) . "\n\n"
      . "Falls Sie sich nicht angemeldet haben, ignorieren Sie diese E-Mail einfach.\n\n"
      . "Mit freundlichen Grüßen\nIhr Team von UMI Stuttgart\n\n" . UMI_FUSS;
$ok = umi_mail($email, ($test ? 'TEST – ' : '') . 'Bitte bestätigen Sie Ihre Newsletter-Anmeldung – UMI Stuttgart', $text, UMI_NEWSLETTER);

if ($ok) {
    umi_seite('Fast geschafft', '<p>Wir haben Ihnen eine E-Mail an <b>' . htmlspecialchars($email, ENT_QUOTES, 'UTF-8') . '</b> geschickt. '
        . 'Bitte klicken Sie auf den Link darin, erst dann sind Sie angemeldet. Schauen Sie bitte auch im Spam-Ordner nach.</p>', true);
}
umi_seite('Senden fehlgeschlagen', '<p>Die Bestätigungsmail konnte gerade nicht verschickt werden. Bitte versuchen Sie es später noch einmal.</p>', false);
