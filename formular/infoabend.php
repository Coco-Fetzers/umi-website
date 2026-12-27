<?php
// Anmeldung zum Info-Abend INUSpherese (UMI Stuttgart, CoCo 27.12.2026).
// Pflichtfelder: Vorname, Nachname, Telefon, E-Mail, Anzahl Personen. Newsletter freiwillig (Double-Opt-in).
// Schickt die Anmeldung an info@ und dem Gast eine Bestätigung. Speichert nichts auf dem Server.
// Termin bei Änderung auch in _quelle/config.py (INFOABEND) anpassen.
require __DIR__ . '/_gemeinsam.php';

const IA_TERMIN     = 'Dienstag, 26. Januar 2027, 17:00 Uhr';
const IA_KURZ       = '26.01.2027';
const IA_SCHLUSS    = '2027-01-26 17:00';   // danach keine Anmeldung mehr
const IA_MAX_PERS   = 6;
const IA_ORT        = "UMI Stuttgart, Schulze-Delitzsch-Str. 38, 70565 Stuttgart-Vaihingen";

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: /inuspherese-zentrum-stuttgart/#info-abend'); exit; }

$test = umi_feld('test', 10) === '1';   // nur für den Funktionstest: Betreff wird als TEST markiert

if (umi_spam()) {   // Bots bekommen dieselbe Erfolgsmeldung, es wird aber nichts verschickt
    umi_seite('Danke für Ihre Anmeldung', '<p>Wir haben Ihre Anmeldung erhalten.</p>', true);
}
if (time() >= strtotime(IA_SCHLUSS)) {
    umi_seite('Anmeldung geschlossen', '<p>Der Info-Abend hat bereits begonnen oder ist vorbei. Für einen neuen Termin rufen Sie uns gern an: '
        . UMI_TELEFON . '.</p>', false);
}

$vorname  = umi_feld('vorname', 80);
$nachname = umi_feld('nachname', 80);
$telefon  = umi_feld('telefon', 40);
$email    = umi_feld('email', 200);
$anzahl   = (int)umi_feld('anzahl', 3);
$nl       = umi_feld('newsletter', 5) === 'ja';
$fehler   = [];
if ($vorname === '')  $fehler[] = 'Vorname';
if ($nachname === '') $fehler[] = 'Nachname';
if (!preg_match('/^[0-9+()\/.\- ]{6,40}$/', $telefon) || preg_match_all('/\d/', $telefon) < 6) $fehler[] = 'Telefonnummer';
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) $fehler[] = 'E-Mail-Adresse';
if ($anzahl < 1 || $anzahl > IA_MAX_PERS) $fehler[] = 'Anzahl der Personen';
if ($fehler) {
    umi_seite('Angaben unvollständig', '<p>Bitte prüfen Sie: ' . htmlspecialchars(implode(', ', $fehler)) . '.</p>'
        . '<p><a href="/inuspherese-zentrum-stuttgart/#anmeldung">Zurück zum Formular</a></p>', false);
}

$zeit  = date('d.m.Y, H:i') . ' Uhr';
$name  = "$vorname $nachname";
$pers  = $anzahl === 1 ? '1 Person' : "$anzahl Personen";
$vor   = $test ? 'TEST – bitte ignorieren – ' : '';

$nl_link = $nl ? nl_link(['e' => $email, 'vn' => $vorname, 'nn' => $nachname, 'q' => 'Info-Abend ' . IA_KURZ]) : null;
$nl_zeile = !$nl ? 'nein' : ($nl_link ? 'ja, angefragt (Bestätigungslink an den Gast geschickt; bestätigt erst nach Klick, Meldung an ' . UMI_NEWSLETTER . ')'
                                      : 'ja, aber Bestätigungslink konnte nicht erzeugt werden – bitte Gast selbst eine Bestätigung schicken');

$intern = ($test ? "*** TESTANMELDUNG – keine echte Anmeldung, bitte ignorieren ***\n\n" : '')
        . "Neue Anmeldung zum Info-Abend INUSpherese am " . IA_TERMIN . "\n\n"
        . "Vorname: $vorname\nNachname: $nachname\nTelefon: $telefon\nE-Mail: $email\nAnzahl Personen: $anzahl\n"
        . "Newsletter: $nl_zeile\n\nEingegangen über umi-stuttgart.de am $zeit\n"
        . "Antworten auf diese Mail gehen direkt an den Gast.";
$ok1 = umi_mail(UMI_INFO, $vor . "Anmeldung Info-Abend " . IA_KURZ . " – $name ($pers)", $intern, $email);

$gast = "Guten Tag $vorname $nachname,\n\n"
      . "vielen Dank für Ihre Anmeldung zu unserem kostenlosen Info-Abend über die INUSpherese®. Wir freuen uns auf Sie.\n\n"
      . "Wann: " . IA_TERMIN . "\nWo: " . IA_ORT . "\nAngemeldet: $pers\n"
      . "Dauer: etwa 45 Minuten Vortrag, danach 30 Minuten für Ihre Fragen\n\n"
      . "Falls Sie doch nicht kommen können, antworten Sie einfach kurz auf diese E-Mail oder rufen Sie uns an: " . UMI_TELEFON . ".\n\n"
      . "Mit freundlichen Grüßen\nIhr Team von UMI Stuttgart\n\n" . UMI_FUSS;
$ok2 = umi_mail($email, $vor . 'Ihre Anmeldung zum Info-Abend am ' . IA_KURZ . ' – UMI Stuttgart', $gast, UMI_INFO);

// Newsletter-Bestätigung als eigene Mail, getrennt von der Anmeldebestätigung (Double-Opt-in)
if ($nl_link) {
    umi_mail($email, $vor . 'Bitte bestätigen Sie Ihre Newsletter-Anmeldung – UMI Stuttgart',
        "Guten Tag $vorname $nachname,\n\n" . nl_bestaetigungstext($nl_link) . "\n\n"
        . "Ihre Anmeldung zum Info-Abend gilt unabhängig davon.\n\nMit freundlichen Grüßen\nIhr Team von UMI Stuttgart\n\n" . UMI_FUSS, UMI_NEWSLETTER);
}

if ($ok1) {
    $e = htmlspecialchars($email, ENT_QUOTES, 'UTF-8');
    umi_seite('Danke für Ihre Anmeldung', '<p>Wir haben Sie für den Info-Abend am <b>' . IA_TERMIN . '</b> angemeldet (' . htmlspecialchars($pers) . ').</p>'
        . ($ok2 ? "<p>Eine Bestätigung ist unterwegs an $e. Bitte schauen Sie auch im Spam-Ordner nach.</p>" : '')
        . ($nl_link ? '<p>Für den Newsletter schicken wir Ihnen eine zweite E-Mail mit Bestätigungslink. Erst mit der Bestätigung sind Sie angemeldet.</p>' : ''), true);
}
umi_seite('Senden fehlgeschlagen', '<p>Ihre Anmeldung konnte gerade nicht automatisch gesendet werden. Bitte melden Sie sich telefonisch an: '
    . UMI_TELEFON . ', oder per E-Mail an <a href="mailto:' . UMI_INFO . '">' . UMI_INFO . '</a>.</p>', false);
