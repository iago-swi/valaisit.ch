<?php
// ValaisIT.ch — contact form handler.
// Sends the message by e-mail. Answers with JSON when called by js/script.js,
// or with a small confirmation page when JavaScript is off.

ini_set('display_errors', '0');             // an error must never show server paths to a visitor

const MAIL_TO   = 'contact@valaisit.ch';
const MAIL_FROM = 'contact@valaisit.ch';    // must be an address of the hosting domain

// Flood guard: at most this many messages in ten minutes and in a day, all visitors together.
const LIMIT_10_MIN = 5;
const LIMIT_DAY    = 30;

$texts = [
  'de' => [
    'ok'    => 'Nachricht gesendet. Ich melde mich so bald wie möglich bei Ihnen.',
    'error' => 'Die Nachricht konnte nicht gesendet werden. Rufen Sie mich bitte an: 079 305 53 50.',
    'back'  => 'Zurück zur Seite',
  ],
  'fr' => [
    'ok'    => 'Message envoyé. Je vous réponds dès que possible.',
    'error' => 'Le message n’a pas pu être envoyé. Appelez-moi au 079 305 53 50.',
    'back'  => 'Retour au site',
  ],
  'en' => [
    'ok'    => 'Message sent. I’ll get back to you as soon as possible.',
    'error' => 'The message could not be sent. Please call me on +41 79 305 53 50.',
    'back'  => 'Back to the page',
  ],
];

function clean(string $key, int $max): string {
  $value = trim((string)($_POST[$key] ?? ''));
  // mbstring counts letters, not bytes. A PHP without it still works: it cuts by bytes.
  return function_exists('mb_substr') ? mb_substr($value, 0, $max) : substr($value, 0, $max);
}

// True while fewer messages than the two limits have gone out; the call then counts as one more.
// Only the times of the last sendings are kept, in a small file in the server's temporary folder:
// no name, no address, nothing about the visitor.
function underLimit(): bool {
  $file = @fopen(sys_get_temp_dir() . '/valaisit-contact-times.txt', 'c+');
  if (!$file) return true;                        // cannot count: never block a real visitor for that
  flock($file, LOCK_EX);
  $now   = time();
  $times = array_filter(array_map('intval', explode("\n", (string)stream_get_contents($file))),
                        fn(int $t): bool => $t > $now - 86400);
  $lastTenMinutes = count(array_filter($times, fn(int $t): bool => $t > $now - 600));
  $free = $lastTenMinutes < LIMIT_10_MIN && count($times) < LIMIT_DAY;
  if ($free) $times[] = $now;
  ftruncate($file, 0);
  rewind($file);
  fwrite($file, implode("\n", $times));
  flock($file, LOCK_UN);
  fclose($file);
  return $free;
}

$lang = in_array($_POST['lang'] ?? '', ['fr', 'en'], true) ? $_POST['lang'] : 'de';

// Opened directly (a bookmark, a robot): there is nothing to send, so go to the contact section.
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
  header('Location: /' . $lang . '/#kontakt', true, 303);
  exit;
}

$name    = clean('name', 100);
$reach   = clean('reach', 120);
$message = clean('message', 3000);
// Honeypot: a field no human sees. It is called "subject" because robots fill such a field, while browsers
// and password managers have nothing to put into it (they did fill a field called "website").
$isBot   = clean('subject', 200) !== '';

$ok = false;
if ($isBot) {
  $ok = true;                                     // pretend success, send nothing
} elseif ($name !== '' && $reach !== '' && $message !== '' && underLimit()) {
  $oneLine = fn(string $s): string => preg_replace('/[\r\n]+/', ' ', $s);   // no header injection
  $subject = '=?UTF-8?B?' . base64_encode('ValaisIT.ch – ' . $oneLine($name)) . '?=';
  $body    = "Name: $name\nKontakt: $reach\nSprache: $lang\n\n$message\n";
  $headers = [
    'From'         => 'ValaisIT.ch <' . MAIL_FROM . '>',
    'Content-Type' => 'text/plain; charset=UTF-8',
  ];
  if (filter_var($reach, FILTER_VALIDATE_EMAIL)) {
    $headers['Reply-To'] = $reach;
  }
  // Some hosts (Infomaniak, by default) switch PHP's mail() off: calling it would then stop the script
  // with an error page. Answer "not sent" instead; the visitor is told to phone.
  // On Infomaniak, mail() is switched on per site in the Manager: advanced settings, tab "PHP / Apache".
  //
  // "-f" names the sender on the envelope too. Without it the envelope carries the server's own account,
  // and since the domain tells mail servers to reject what does not come from valaisit.ch (DMARC),
  // the message could be thrown away after mail() has answered "sent". If the host refuses "-f",
  // the message goes out without it.
  try {
    $ok = function_exists('mail')
      && (@mail(MAIL_TO, $subject, $body, $headers, '-f' . MAIL_FROM)
          || @mail(MAIL_TO, $subject, $body, $headers));
  } catch (\Throwable $e) {
    $ok = false;
  }
}

if (str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json')) {
  header('Content-Type: application/json; charset=UTF-8');
  echo json_encode(['ok' => $ok]);
  exit;
}

$t = $texts[$lang];
?>
<!DOCTYPE html>
<html lang="<?= $lang === 'en' ? 'en' : $lang . '-CH' ?>">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex">
<title>ValaisIT.ch</title>
<link rel="stylesheet" href="/css/style.css?v=2.5.1">
</head>
<body>
<main class="wrap band">
  <p class="h2"><?= htmlspecialchars($ok ? $t['ok'] : $t['error']) ?></p>
  <p class="page-actions"><a class="btn btn-solid" href="/<?= $lang ?>/#kontakt"><?= htmlspecialchars($t['back']) ?></a></p>
</main>
</body>
</html>
