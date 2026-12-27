<?php
// Newsletter abmelden (UMI Stuttgart 27.12.2026): meldet die Abmeldung an newsletter@ (Status „abgemeldet“ im Register binnen 2 Werktagen).
require __DIR__ . '/_gemeinsam.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: /newsletter/#abmelden'); exit; }
if (umi_spam()) umi_seite('Abgemeldet', '<p>Sie erhalten keinen Newsletter mehr.</p>', true);
$email = umi_feld('email', 200);
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    umi_seite('Angaben unvollständig', '<p>Bitte geben Sie Ihre E-Mail-Adresse an.</p><p><a href="/newsletter/#abmelden">Zurück</a></p>', false);
}
$zeit = date('d.m.Y, H:i:s') . ' Uhr';
$ok = umi_mail(UMI_NEWSLETTER, 'Newsletter ABMELDUNG – ' . $email,
    "Newsletter-Abmeldung über die Website\n\nE-Mail: $email\nAbgemeldet am: $zeit\n\nBitte im Newsletter-Register auf „abgemeldet“ setzen (spätestens nach 2 Werktagen).", $email);
if ($ok) umi_seite('Abgemeldet', '<p>Sie sind abgemeldet und erhalten keinen Newsletter mehr. Das Austragen aus unserer Liste kann bis zu zwei Werktage dauern.</p>', true);
umi_seite('Senden fehlgeschlagen', '<p>Bitte antworten Sie stattdessen auf einen Newsletter mit „Abmelden“ oder schreiben Sie an <a href="mailto:' . UMI_NEWSLETTER . '">' . UMI_NEWSLETTER . '</a>.</p>', false);
