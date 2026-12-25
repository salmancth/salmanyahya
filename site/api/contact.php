<?php
/**
 * Contact Form Email Handler with SMTP
 * Handles contact form submissions and sends emails via SMTP
 */

// Enable error reporting for debugging (disable in production)
error_reporting(E_ALL);
ini_set('display_errors', 0); // Set to 0 in production
ini_set('log_errors', 1);
ini_set('error_log', dirname(__DIR__, 2) . '/logs/contact-form.log'); // outside public_html

// CORS headers
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');
header('Content-Type: application/json; charset=utf-8');

// Handle preflight requests
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

// Only accept POST requests
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['success' => false, 'message' => 'Method not allowed']);
    exit();
}

// Get POST data
$input = file_get_contents('php://input');
$data = json_decode($input, true);

// Validate input
if (!$data || !isset($data['name']) || !isset($data['email']) || !isset($data['message'])) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Missing required fields']);
    exit();
}

$name = trim($data['name']);
$email = trim($data['email']);
$subject = isset($data['subject']) ? trim($data['subject']) : 'Nytt meddelande från kontaktformulär';
$message = trim($data['message']);
$language = (isset($data['language']) && $data['language'] === 'en') ? 'en' : 'sv';
$name = mb_substr($name, 0, 100);
$subject = mb_substr($subject, 0, 150);
$message = mb_substr($message, 0, 10000);

// Validate email
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Invalid email address']);
    exit();
}

// Only people: the browser sends a Cloudflare Turnstile token, checked here before any mail is sent
require_once __DIR__ . '/../config/secrets.php';
if (!passesTurnstile($data['cf-turnstile-response'] ?? null)) {
    http_response_code(403);
    echo json_encode(['success' => false, 'message' => $language === 'sv' ? 'Robotkontrollen misslyckades. Försök igen.' : 'The robot check failed. Please try again.']);
    exit();
}

// Sanitize inputs
$name = htmlspecialchars($name, ENT_QUOTES, 'UTF-8');
$subject = htmlspecialchars($subject, ENT_QUOTES, 'UTF-8');
$message = htmlspecialchars($message, ENT_QUOTES, 'UTF-8');

// SMTP Configuration (password comes from config/secrets.php)
// Salman's address, encoded so that it is not readable in the public code (see build.py)
$inbox = implode('', array_map(fn($h) => chr(hexdec($h) ^ 42), array_reverse(str_split('47454904414545465e5f456a494559044b53424b5304444b47464b59', 2))));
$smtp_config = [
    'host' => 'mail.salmanyahya.com',
    'port' => 465,
    'username' => 'noreply@salmanyahya.com',
    'password' => getSecret('SMTP_PASSWORD'),
    'encryption' => 'ssl',
    'from_email' => 'noreply@salmanyahya.com',
    'from_name' => 'Salman Yahya',
    'to_email' => $inbox,
    'reply_to' => $inbox
];

try {
    // Send notification to admin
    $adminEmailSent = sendEmailSMTP(
        $smtp_config,
        $smtp_config['to_email'],
        "Kontaktformuläret: {$subject}",
        getAdminEmailTemplate($name, $email, $subject, $message),
        $email // Reply-To sender's email
    );

    // Send auto-reply to sender
    $autoReplySent = sendEmailSMTP(
        $smtp_config,
        $email,
        getAutoReplySubject($language),
        getAutoReplyTemplate($name, $language),
        $smtp_config['reply_to'], // Reply-To Salman's email
        true
    );

    if ($adminEmailSent) {
        http_response_code(200);
        echo json_encode([
            'success' => true,
            'message' => $language === 'sv' 
                ? 'Tack för ditt meddelande! Jag återkommer inom kort.' 
                : 'Thank you for your message! I will get back to you soon.'
        ]);
    } else {
        throw new Exception('Failed to send email');
    }

} catch (Exception $e) {
    error_log('Email error: ' . $e->getMessage());
    http_response_code(500);
    echo json_encode([
        'success' => false,
        'message' => $language === 'sv' 
            ? 'Ett fel uppstod vid skickandet. Försök igen senare.' 
            : 'An error occurred while sending. Please try again later.'
    ]);
}

/**
 * Ask Cloudflare whether the token is real, unused and made on this site's contact form.
 * If Cloudflare cannot be reached the answer is no: the page then shows the email address instead.
 */
function passesTurnstile($token) {
    if (!is_string($token) || $token === '' || strlen($token) > 2048) {
        return false;
    }
    $curl = curl_init('https://challenges.cloudflare.com/turnstile/v0/siteverify');
    curl_setopt_array($curl, [
        CURLOPT_POST => true,
        CURLOPT_POSTFIELDS => http_build_query([
            'secret' => getSecret('TURNSTILE_SECRET'),
            'response' => $token,
            'remoteip' => $_SERVER['HTTP_CF_CONNECTING_IP'] ?? $_SERVER['REMOTE_ADDR'] ?? '', // also right behind Cloudflare's proxy
        ]),
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CONNECTTIMEOUT => 5,
        CURLOPT_TIMEOUT => 10,
    ]);
    $body = curl_exec($curl);
    $status = curl_getinfo($curl, CURLINFO_RESPONSE_CODE);
    $result = is_string($body) ? json_decode($body, true) : null;
    if ($status !== 200 || !is_array($result)) {
        error_log("Turnstile: no usable answer (HTTP {$status}) " . curl_error($curl));
        return false;
    }
    if (array_intersect(['missing-input-secret', 'invalid-input-secret'], $result['error-codes'] ?? [])) {
        error_log('Turnstile: the secret key is missing or wrong');
    }
    return ($result['success'] ?? false) === true
        && ($result['action'] ?? '') === 'contact'
        && in_array($result['hostname'] ?? '', ['salmanyahya.com', 'www.salmanyahya.com'], true);
}

/**
 * Send one SMTP command and check the reply. A reply can span several lines:
 * "250-..." means more follows, "250 ..." is the last one.
 */
function smtpCommand($smtp, $command, $expected, $label) {
    if ($command !== null) {
        fwrite($smtp, $command . "\r\n");
    }
    $reply = '';
    do {
        $line = fgets($smtp, 1024);
        if ($line === false) {
            throw new Exception("{$label}: no reply from mail server");
        }
        $reply .= $line;
    } while (substr($line, 3, 1) === '-');

    if (!in_array(substr($line, 0, 3), $expected, true)) {
        throw new Exception("{$label}: " . trim($reply));
    }
}

/**
 * Send email via SMTP
 */
function sendEmailSMTP($config, $to, $subject, $htmlBody, $replyTo = null, $automatic = false) {
    $boundary = bin2hex(random_bytes(16));
    $domain = substr(strrchr($config['from_email'], '@'), 1);
    $textBody = html_entity_decode(strip_tags(preg_replace(['#<(style|head)\b.*?</\1>#is', '#<br\s*/?>\n?#i', '#</p>#i'], ['', "\n", "\n"], $htmlBody)), ENT_QUOTES, 'UTF-8');
    $textBody = trim(preg_replace(['/^[ \t]+/m', '/\n{3,}/'], ['', "\n\n"], $textBody));

    $lines = [
        "Date: " . date('r'),
        "Message-ID: <" . bin2hex(random_bytes(12)) . "@{$domain}>",
        "From: {$config['from_name']} <{$config['from_email']}>",
        "To: <{$to}>",
        "Reply-To: <" . ($replyTo ?: $config['reply_to']) . ">",
        "Subject: " . mb_encode_mimeheader(html_entity_decode($subject, ENT_QUOTES, 'UTF-8'), 'UTF-8', 'B', "\r\n", 9),
        "MIME-Version: 1.0",
        "Content-Type: multipart/alternative; boundary=\"{$boundary}\"",
    ];
    if ($automatic) {
        $lines[] = "Auto-Submitted: auto-replied";
    }
    $lines[] = "";
    foreach (['text/plain' => $textBody, 'text/html' => $htmlBody] as $type => $content) {
        $lines[] = "--{$boundary}";
        $lines[] = "Content-Type: {$type}; charset=UTF-8";
        $lines[] = "Content-Transfer-Encoding: base64";
        $lines[] = "";
        $lines[] = rtrim(chunk_split(base64_encode($content), 76, "\r\n"));
    }
    $lines[] = "--{$boundary}--";

    $smtp = null;
    try {
        $prefix = $config['encryption'] === 'ssl' ? 'ssl://' : '';
        $smtp = fsockopen($prefix . $config['host'], $config['port'], $errno, $errstr, 15);
        if (!$smtp) {
            throw new Exception("Failed to connect to SMTP server: {$errstr} ({$errno})");
        }
        stream_set_timeout($smtp, 20);

        smtpCommand($smtp, null, ['220'], 'Greeting');
        smtpCommand($smtp, "EHLO {$domain}", ['250'], 'EHLO');
        smtpCommand($smtp, 'AUTH LOGIN', ['334'], 'AUTH');
        smtpCommand($smtp, base64_encode($config['username']), ['334'], 'Username');
        smtpCommand($smtp, base64_encode($config['password']), ['235'], 'Login');
        smtpCommand($smtp, "MAIL FROM:<{$config['from_email']}>", ['250'], 'Sender');
        smtpCommand($smtp, "RCPT TO:<{$to}>", ['250', '251'], 'Recipient');
        smtpCommand($smtp, 'DATA', ['354'], 'DATA');
        smtpCommand($smtp, implode("\r\n", $lines) . "\r\n.", ['250'], 'Message');
        fwrite($smtp, "QUIT\r\n");
        fclose($smtp);
        return true;
    } catch (Exception $e) {
        if ($smtp) {
            fclose($smtp);
        }
        error_log('SMTP Error: ' . $e->getMessage());
        return false;
    }
}

/**
 * Shared, deliberately plain email layout
 */
function emailLayout($language, $content) {
    return <<<HTML
<!DOCTYPE html>
<html lang="{$language}">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Salman Yahya</title></head>
<body style="margin:0;padding:24px;font-family:Arial,sans-serif;font-size:16px;line-height:1.6;color:#0b2530;background:#ffffff;">
<div style="max-width:600px;">
{$content}
</div>
</body>
</html>
HTML;
}

/**
 * Notification to Salman
 */
function getAdminEmailTemplate($name, $email, $subject, $message) {
    $date = (new DateTime('now', new DateTimeZone('Europe/Stockholm')))->format('Y-m-d H:i');
    $text = nl2br($message);
    return emailLayout('sv', <<<HTML
<p>{$name} har skrivit till dig via kontaktformuläret på salmanyahya.com.</p>
<p><strong>Ämne:</strong> {$subject}<br>
<strong>E-post:</strong> {$email}<br>
<strong>Datum:</strong> {$date}</p>
<div style="border-left:4px solid #ff5b14;padding-left:16px;">{$text}</div>
<p>Svara på det här mejlet så går svaret direkt till {$name}.</p>
HTML);
}

/**
 * Auto-reply subject based on language
 */
function getAutoReplySubject($language) {
    return $language === 'sv' ? 'Jag har fått ditt meddelande' : 'I have received your message';
}

/**
 * Auto-reply. The name is left out if it looks like a link, so that the form
 * cannot be used to send advertising to other people.
 */
function getAutoReplyTemplate($name, $language) {
    $plain = mb_strlen($name) <= 60 && !preg_match('#[/@]|www|\.\w{2,}#i', $name);
    if ($language === 'sv') {
        $hello = $plain ? "Hej {$name}," : 'Hej,';
        return emailLayout('sv', <<<HTML
<p>{$hello}</p>
<p>Tack för att du hörde av dig. Jag har fått ditt meddelande och svarar oftast inom 24 timmar på vardagar.</p>
<p>Vill du lägga till något? Svara på det här mejlet så når det mig direkt.</p>
<p>Vänliga hälsningar,<br><strong>Salman Yahya</strong><br>Automation och molnsystem, Göteborg<br><a href="https://salmanyahya.com/" style="color:#0b2530;">salmanyahya.com</a></p>
HTML);
    }
    $hello = $plain ? "Hello {$name}," : 'Hello,';
    return emailLayout('en', <<<HTML
<p>{$hello}</p>
<p>Thank you for getting in touch. I have received your message and usually reply within 24 hours on weekdays.</p>
<p>Want to add something? Reply to this email and it will reach me directly.</p>
<p>Best regards,<br><strong>Salman Yahya</strong><br>Automation and cloud systems, Gothenburg<br><a href="https://salmanyahya.com/en/" style="color:#0b2530;">salmanyahya.com</a></p>
HTML);
}
